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

## 6. Como gerar no Kaggle (2× T4 + Kokoro CPU)

O pipeline distribuído fica em `colab/kaggle/` e permite gerar todas as 100
aulas sem GPU local paga:

1. **Autenticação Kaggle:** a CLI `kaggle` lê as credenciais em
   `~/.kaggle/credentials.json` (OAuth). No Windows, se rodar em um perfil
   isolado, defina `USERPROFILE`, `HOME` e `KAGGLE_CONFIG_DIR` apontando para a
   pasta que contém `.kaggle` (já tratado automaticamente em `env_kaggle()` no
   `colab/kaggle/enviar.py`).
2. **Enviar código e vozes aprovadas (dataset privado):**
   ```bash
   python colab/kaggle/enviar.py preparar
   ```
   Envia `tools/audio.py`, `tools/curso.py`, `docs/AUDIO.md`,
   `colab/kaggle/falas_en.py` e `vozes/qwen/*.{wav,txt}` para o dataset privado
   `marceloasl99/curso-ingles-entrada`.
3. **Gerar a narradora (CPU, Kokoro `pf_dora`, sem gastar cota de GPU):**
   ```bash
   python -u colab/kaggle/enviar.py narradora --aulas todas --bloco 100 --juntos 1
   ```
4. **Gerar as falas em inglês (2× T4 GPU, Qwen3-TTS `1.7B-Base` em `float32`):**
   ```bash
   python -u colab/kaggle/enviar.py ingles --aulas todas --bloco 25 --juntos 2
   ```
   - Cada kernel divide as aulas entre as **2 GPUs T4** (`CUDA_VISIBLE_DEVICES=0` e `1`).
   - Usa **`float32`** (em `float16`, a T4 entra em loops de repetição em falas longas) e `lote=4`.
   - Roda conferência automática com `whisper-large-v3-turbo` (`conferir --descartar`), regera o que ficar abaixo de 80% de semelhança e baixa os ZIPs para `audios/_cache/`.
   - Para criar novas vozes do zero, veja `colab/kaggle/aprovacao.py` (`Qwen3-TTS-12Hz-1.7B-VoiceDesign` → referência `.wav`/`.txt` → `1.7B-Base`).
5. **Montar os MP3s localmente e publicar:**
   ```bash
   python -u tools/audio.py gerar todas
   python -u tools/curso.py envio
   python -u colab/publicar.py
   python tools/curso.py indice
   python tools/curso.py online
   ```

## 7. Hospedagem dos áudios

Os áudios são publicados no **GitHub Releases (`audios-v1`)** com espelho
automático no **Internet Archive (`ingles-audio-it-ot`)**. O player web em
`assets/app.js` lê `audioBases` em `config.json` e troca de servidor
automaticamente se o primeiro falhar:

```json
{
  "audioBase": "https://github.com/marceloasl99/ingles-aulas-para-it/releases/download/audios-v1/",
  "audioBases": [
    "https://github.com/marceloasl99/ingles-aulas-para-it/releases/download/audios-v1/",
    "https://archive.org/download/ingles-audio-it-ot/"
  ],
  "audioPastas": false
}
```

Rode `python tools/curso.py online` para comparar arquivos locais e publicados,
e `python tools/curso.py indice` para atualizar os flags `temAudio`.
