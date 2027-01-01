<a name="top"></a>

<p align="center">
  <b>Português</b> · <a href="#english-version">English</a>
</p>

<p align="center">
  <strong>🇺🇸🇬🇧 Inglês Avançado em Áudio para IT/OT</strong><br/>
  Curso aberto e gratuito de inglês exclusivamente avançado (<b>B2+ / C1–C2</b>) para brasileiros, em <b>100 aulas (~29 horas de áudio)</b>.<br/>
  Foco no <b>inglês americano (80%)</b> com contrastes do <b>inglês britânico (20%)</b>, aplicado a TI, automação industrial (OT), redes, cibersegurança, IA e liderança.
</p>

<p align="center">
  <a href="https://marceloasl99.github.io/-ingles-aulas-para-it/"><img src="https://img.shields.io/badge/▶️%20Abrir%20o%20Curso-GitHub%20Pages-0f223d?style=for-the-badge" alt="Abrir o curso" /></a>
  &nbsp;
  <img src="https://img.shields.io/badge/🎧%20Áudios-Em%20preparação%20(100%20roteiros%20prontos)-e39b00?style=for-the-badge" alt="Áudios em preparação" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Aulas-100%20(~29h)-1f9d6e" alt="100 aulas" />
  <img src="https://img.shields.io/badge/Nível-B2%2B%20%2F%20C1–C2-0f223d" alt="B2+ / C1-C2" />
  <img src="https://img.shields.io/badge/Narradora-Kokoro%20(pf__dora)-2563eb" alt="Kokoro" />
  <img src="https://img.shields.io/badge/Inglês-Qwen3--TTS%201.7B-6d28d9" alt="Qwen3-TTS" />
  <img src="https://img.shields.io/badge/Conferência-Whisper%20large--v3--turbo-0d9488" alt="Whisper" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/Licença-MIT-181717" alt="Licença MIT" /></a>
</p>

> ⚠️ **Sobre as vozes e revisão.** As 4 vozes serão geradas por computador (Kokoro e Qwen3-TTS) e conferidas automaticamente com Whisper. Os 100 roteiros já passaram por 2 rodadas de revisão editorial e validação automática, mas nenhum falante nativo (`en-US` / `en-GB`) revisou ainda o curso inteiro: correções são muito bem-vindas via *issue* ou *pull request*.

---

## 📑 Sumário

- [Situação atual](#-situação-atual)
- [Como o curso funciona](#-como-o-curso-funciona)
- [Como usar o site](#-como-usar-o-site)
- [Estrutura do repositório](#-estrutura-do-repositório)
- [Como rodar localmente](#-como-rodar-localmente)
- [Pipeline de áudio preparado](#-pipeline-de-áudio-preparado)
- [Scripts principais](#-scripts-principais)
- [Licença](#-licença)
- [English version (recolhido)](#-english-version)

Documentos: [Grade (100 aulas)](PLANO_CURSO.md) · [Guia de estilo](docs/GUIA_DE_ESTILO.md) · [Guia de áudio](docs/AUDIO.md) · [Decisões](docs/DECISOES.md) · [Registro de conteúdo](docs/REGISTRO_DE_CONTEUDO.md) · [Revisão](docs/REVISAO.md)

---

## ✅ Situação atual

| Parte | Situação |
| :--- | :--- |
| Grade das 100 aulas | Pronta ([`PLANO_CURSO.md`](PLANO_CURSO.md)) |
| Roteiro e teoria (1 pág.) das 100 aulas | **100 / 100 prontos, revisados (2 rodadas) e validados** (`0 erros, 0 avisos`, `500/500` frases de ouro sincronizadas) |
| Site com player e teoria | Pronto, responsivo para celular e modo escuro |
| Vozes (Dora, Emma, Mark, Oliver) | Próxima etapa — geração e aprovação pelo ouvido (Kokoro + Qwen3-TTS) |
| Áudios das 100 aulas | A gerar (~29 h previstas, 128 kbps mono; o site mostra "Áudio em breve" enquanto não publicados) |
| Revisão por falantes nativos | Em aberto ([`docs/REVISAO.md`](docs/REVISAO.md)) |

---

## 🎯 Como o curso funciona

Sem *verb to be* e sem revisão básica ou intermediária: todas as 100 aulas vão direto ao nível avançado, divididas em **3 trilhas**:

- **Fase 1 — Precisão & Fluência (aulas 001 a 030):** pronúncia real (*connected speech*, *schwa*, ritmo, entonação), gramática avançada de impacto, *phrasal verbs*, *collocations*, falsos cognatos, diplomacia e *understatement*.
- **Fase 2 — Engenharia IT/OT & Cibersegurança (aulas 031 a 070):** redes, firewalls, Purdue/OT, ISA/IEC 62443, *war room*, *post-mortems*, métricas de confiabilidade e escrita técnica assíncrona.
- **Fase 3 — IA, Liderança & Boardroom (aulas 071 a 100):** IA industrial, governança, risco de negócio, ROI/orçamento, negociação intercultural, objeções difíceis e apresentação executiva final.

Toda aula tem sempre os mesmos **5 blocos**: conceito do dia, exemplos e contraste EUA vs. Reino Unido, diálogo realista, treino ativo (*shadowing*) e desafio rápido. O áudio usa sempre as mesmas 4 vozes:

| Personagem | Papel | Origem / Motor |
| :--- | :--- | :--- |
| **Dora** | Narradora — notas curtas em português (até 10%) | [Kokoro](https://github.com/thewh1teagle/kokoro-onnx) `pf_dora` |
| **Emma** | Arquiteta sênior de redes e segurança — Austin (EUA) | [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) `1.7B-Base` |
| **Mark** | Engenheiro de automação OT — Midwest plant (EUA) | Qwen3-TTS `1.7B-Base` |
| **Oliver** | Consultor principal de segurança — Londres (Reino Unido) | Qwen3-TTS `1.7B-Base` |

---

## 📱 Como usar o site

1. Abra o site no celular ou computador: **<https://marceloasl99.github.io/-ingles-aulas-para-it/>**.
2. O botão no topo continua exatamente de onde você parou; o mapa das 3 trilhas leva direto a qualquer módulo.
3. Ouça com fone Bluetooth: botões do fone e tela bloqueada controlam o player (*Media Session API*) assim que os MP3s forem publicados.
4. Use saltos de `−15s` / `+15s` para repetir trechos e velocidade de `0,85×` a `1,5×`.
5. Abra **Resumo (1 pág.)** para revisar em 2 minutos ou imprimir/salvar em PDF (formato A4).
6. Progresso, posição de cada áudio e preferências ficam salvos no próprio aparelho (`localStorage`).

---

## 📁 Estrutura do repositório

```text
index.html, assets/          Site (HTML, CSS e JS puros, sem dependências)
aulas.json                   Índice das 100 aulas, gerado por tools/curso.py
config.json                  Endereço onde ficam os áudios
PLANO_CURSO.md               Grade completa das 100 aulas
roteiros/                    Roteiros completos (tudo o que é falado no áudio)
apoio/                       Teoria de cada aula (máximo 1 página A4)
docs/                        Guia de estilo, guia de áudio, decisões, registro e revisão
tools/curso.py               Validação, índice do site, preparo de envio e checagem online
tools/audio.py               Pipeline de áudio (Kokoro, Qwen3-TTS, léxico, Whisper, MP3)
tools/requirements-audio.txt Dependências Python para geração de áudio
LICENSE                      Licença MIT
```

---

## 💻 Como rodar localmente

Com Python 3 na pasta do projeto:

```bash
python -m http.server 8000
```

Abra <http://localhost:8000>. *(O site precisa de servidor HTTP porque carrega `aulas.json` e os arquivos `.md` por `fetch`.)*

---

## 🛠 Pipeline de áudio preparado

Toda a geração de áudio foi desenhada para rodar de forma reprodutível a partir dos roteiros em Markdown, nos mesmos moldes do projeto de espanhol:

1. **Dois motores de voz:** **Kokoro (`pf_dora`, Apache 2.0)** roda em CPU para as notas curtas em português do Brasil; **Qwen3-TTS `1.7B-Base`** clona gravações de referência limpas em `vozes/qwen/` para Emma (`en-US`), Mark (`en-US`) e Oliver (`en-GB`). Há também fallback opcional via Gemini TTS (`--motor gemini`).
2. **Aprovação de vozes pelo ouvido:** antes da produção das 100 aulas, as 4 vozes passam por seleção e validação com uma amostra combinada para garantir sotaque, naturalidade e distinção clara entre EUA e Reino Unido.
3. **Conferência automática com Whisper:** `tools/audio.py conferir` transcreve cada fala gerada (`whisper-large-v3-turbo`) e compara com o roteiro (já com suporte a números por extenso em inglês e português), apontando e descartando trechos abaixo de 80% de semelhança.
4. **Normalização e cache por hash:** cada fala única (incluindo repetições de *shadowing*) fica em cache em `audios/_cache/`. Na montagem, cada voz é igualada em volume e o MP3 final é exportado via `ffmpeg` (`-19 LUFS`, pico `-1,5 dB`, 128 kbps mono, 44,1 kHz).

---

## 📜 Scripts principais

| Arquivo | Função |
| :--- | :--- |
| [`tools/curso.py`](tools/curso.py) | Valida os 100 roteiros/apoios, gera `aulas.json`, prepara `audios/_envio/` e confere arquivos online |
| [`tools/audio.py`](tools/audio.py) | Pipeline completo de síntese (Kokoro + Qwen3-TTS + fallback Gemini), léxico, cache, Whisper e montagem MP3 |

Comandos úteis:

```bash
python tools/curso.py validar        # confere as 100 aulas (roteiros e apoios)
python tools/curso.py validar 1      # confere só a aula 001
python tools/curso.py indice         # atualiza aulas.json
python tools/audio.py ambiente       # confere Python, ffmpeg, GPU, Kokoro e Qwen3-TTS
```

---

## 📄 Licença

Este projeto é distribuído sob a [licença MIT](LICENSE) — uso, cópia, modificação e distribuição livres, inclusive para fins comerciais, mantendo o aviso de copyright.

*(Componentes de terceiros mantêm suas próprias licenças: fonte Barlow em OFL, Kokoro em Apache 2.0 e Qwen3-TTS conforme a licença do projeto original.)*

---

<a name="english-version"></a>

<details>
<summary><b>🇺🇸 English version (click to expand)</b></summary>

<br/>

<p align="center">
  <strong>🇺🇸🇬🇧 Advanced English in Audio for IT/OT</strong><br/>
  Open-source, free advanced-only (<b>B2+ / C1–C2</b>) English audio course for Brazilian Portuguese speakers — <b>100 lessons (~29 hours of audio)</b>.<br/>
  Focused on <b>American English (80%)</b> contrasted with <b>British English (20%)</b>, applied to IT, OT/industrial automation, networking, cybersecurity, AI governance, and leadership.
</p>

> ⚠️ **About voices & review.** All 4 voices will be AI-generated (Kokoro and Qwen3-TTS) and verified with Whisper. All 100 scripts completed 2 editorial review rounds and pass automated validation (0 errors, 0 warnings), though no native speaker (`en-US` / `en-GB`) has reviewed the entire course yet — corrections via issue or pull request are very welcome.

### Structure
- **Phase 1 — Precision & Fluency (lessons 001–030):** real speech mechanics (connected speech, schwa, stress, intonation), advanced grammar, phrasal verbs, collocations, diplomacy, and British understatement.
- **Phase 2 — IT/OT Engineering & Cybersecurity (lessons 031–070):** networking, firewalls, Purdue/OT, ISA/IEC 62443, war rooms, blameless post-mortems, reliability metrics, and async technical writing.
- **Phase 3 — AI, Leadership & Boardroom (lessons 071–100):** industrial AI, governance, business risk, ROI/budgeting, cross-cultural negotiation, tough objections, and executive capstone presentation.

Every lesson follows the same 5 blocks: concept of the day, examples & US/UK contrast, realistic dialogue, active shadowing drill, and quick closing challenge — paired with a 1-page printable A4 cheat sheet.

### Pipeline & status
- **Scripts & cheat sheets:** 100 / 100 ready, reviewed (2 rounds), validated (`0 errors, 0 warnings`), with `500/500` golden phrases matched verbatim.
- **Web player:** ready (`index.html` + `assets/`), responsive, dark mode, offline progress via `localStorage`.
- **Audio generation (next step):** **Kokoro (`pf_dora`, Apache 2.0)** on CPU for brief Brazilian Portuguese notes; **Qwen3-TTS `1.7B-Base`** for Emma (`en-US`), Mark (`en-US`), and Oliver (`en-GB`); Whisper (`whisper-large-v3-turbo`) automated QA; `ffmpeg` normalization (`-19 LUFS`, `-1.5 dB` peak, 128 kbps mono, 44.1 kHz).

### License
Released under the [MIT License](LICENSE). Third-party components keep their respective licenses (Barlow font: OFL; Kokoro: Apache 2.0; Qwen3-TTS: original project license).

<p align="right"><a href="#top">⬆️ Back to top</a></p>

</details>
