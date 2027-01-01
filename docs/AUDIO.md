# Guia de áudio

Este guia descreve como gerar os áudios das 100 aulas a partir dos roteiros em
`roteiros/`, conferir a qualidade e publicar os arquivos MP3.

## 1. Formato final

| Item | Valor |
| :--- | :--- |
| Formato | MP3 |
| Taxa | 128 kbps, constante |
| Canais | Mono |
| Amostragem | 44,1 kHz |
| Volume | Normalizado em cerca de -19 LUFS, pico máximo de -1,5 dB |
| Nome | `modulo-MM/aula-NNN.mp3` (exemplo: `modulo-01/aula-001.mp3`) |

Os MP3s não são versionados no Git (estão no `.gitignore`). O endereço público
é configurado em `config.json` (`audioBase`).

## 2. Arquitetura de vozes

| Personagem | Tag | Papel | Kokoro (CPU, rápido) | Qwen3-TTS (GPU, clonagem) |
| :--- | :--- | :--- | :--- | :--- |
| **Dora** | `[NARRADOR\|pt-BR]` | Notas curtas em português | `pf_dora` (`pt-br`) | — (Kokoro é o padrão) |
| **Emma** | `[EMMA\|en-US]` | Inglesa americana principal | `af_heart` (`en-us`) | `vozes/qwen/emma.wav` + `.txt` |
| **Mark** | `[MARK\|en-US]` | Engenheiro OT americano | `am_michael` (`en-us`) | `vozes/qwen/mark.wav` + `.txt` |
| **Oliver** | `[OLIVER\|en-GB]` | Consultor britânico | `bm_george` (`en-gb`) | `vozes/qwen/oliver.wav` + `.txt` |

> **Dica prática para inglês:** diferentemente do espanhol rioplatense, o
> **Kokoro v1.0** tem excelente qualidade nativa em inglês americano e britânico
> (`af_heart`, `am_michael`, `bm_george`) e roda só em CPU. O **Qwen3-TTS**
> permanece como opção padrão para clonagem customizada via GPU (RTX 4060 ou
> Kaggle T4).

## 3. Comandos principais

```bash
# Validar roteiros e apoios
python tools/curso.py validar
python tools/curso.py validar 1 31 71

# Atualizar o índice aulas.json para o player web
python tools/curso.py indice

# Conferir ambiente de áudio (Python, ffmpeg, GPU, Kokoro, Qwen3-TTS)
python tools/audio.py ambiente

# Gerar áudio de uma aula ou intervalo (usando Qwen3-TTS ou Gemini)
python tools/audio.py gerar 1
python tools/audio.py gerar 1-10
python tools/audio.py gerar todas

# Conferir as falas geradas com Whisper
python tools/audio.py conferir 1

# Juntar MP3s prontos em audios/_envio/ para upload
python tools/curso.py envio
```

## 4. Instalação de dependências

Instale Python 3.12+, `ffmpeg` e os pacotes listados em
`tools/requirements-audio.txt` (em ambiente virtual `.venv-audio`). Para usar
GPU NVIDIA no Windows, instale antes o PyTorch com CUDA:

```powershell
py -3.12 -m venv .venv-audio
.venv-audio\Scripts\Activate.ps1
python -m pip install torch torchaudio --index-url https://download.pytorch.org/whl/cu128
python -m pip install -r tools/requirements-audio.txt
```

## 5. Cuidados com siglas e termos técnicos

Os roteiros já trazem todos os números por extenso e sem símbolos. Siglas
técnicas permanecem escritas normalmente (`IP`, `VLAN`, `BGP`, `OSPF`, `PLC`,
`SCADA`, `HMI`, `OPC UA`, `PROFINET`, `ISA`, `IEC`, `SRA`, `PAM`, `IAM`, `SSO`,
`MFA`, `SAML`, `OIDC`, `IIoT`, `SIEM`, `SOC`, `MITRE`, `TTPs`, `IoCs`, `DRP`,
`RCA`, `SLA`, `SLO`, `MTTR`, `MTTD`, `RFC`, `ADR`, `BLUF`, `RFP`, `SOW`, `LLM`,
`RAG`, `KPI`, `KRI`, `ROI`, `CapEx`, `OpEx`, `CFO`, `CISO`, `OT`, `IT`).

Caso alguma sigla seja lida de modo estranho pelo TTS escolhido, adicione a
entrada correspondente no léxico de pronúncia antes de regerar apenas as falas
afetadas (o cache em `audios/_cache/` invalida só os trechos alterados).

## 6. Hospedagem dos áudios

Os áudios podem ser publicados em Internet Archive, Cloudflare R2, S3 ou GitHub
Releases. Atualize `config.json`:

```json
{ "audioBase": "https://seu-endereco-publico/ingles-itot/" }
```

Rode `python tools/curso.py online` para comparar arquivos locais e publicados,
e `python tools/curso.py indice` para atualizar os flags `temAudio`.
