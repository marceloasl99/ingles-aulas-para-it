# Vozes, idiomas e modelos usados

Ficha para gerar áudios **iguais** aos aprovados pelo ouvido em 01/01/2027.

## Os personagens

| Personagem | Idioma / origem | Motor e modelo | De onde vem a voz |
| :--- | :--- | :--- | :--- |
| **Dora**, a narradora | Português do Brasil | Kokoro 1.0 (`kokoro-onnx` 0.4.9, `kokoro-v1.0.onnx`) | Voz pronta `pf_dora`, idioma `pt-br`, velocidade 1,0 |
| **Emma** | Inglês americano (Austin, Texas) | `Qwen/Qwen3-TTS-12Hz-1.7B-Base` (`qwen-tts` 0.1.1) | `vozes/qwen/emma.wav` e `.txt` (9,8 s, Whisper 100%) |
| **Mark** | Inglês americano (Midwest) | idem | `vozes/qwen/mark.wav` e `.txt` (8,2 s, Whisper 100%) |
| **Oliver** | Inglês britânico (Londres, Reino Unido) | idem | `vozes/qwen/oliver.wav` e `.txt` (11,5 s, Whisper 100%) |

**A regra principal:** as vozes em inglês são as gravações aprovadas em
`vozes/qwen/`. Não rode `vozes-qwen --refazer`: o modelo sorteia e cria uma voz
diferente.

## De onde saíram as gravações em inglês

Geradas em GPU Tesla T4 no Kaggle com `Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign`
(`colab/kaggle/aprovacao.py`), verificadas com `whisper-large-v3-turbo` (100% de
semelhança na primeira tentativa), com 0,5 s de silêncio no fim, em WAV 24 kHz,
mono, 16 bits.

## Ajustes da geração

| Ajuste | Valor |
| :--- | :--- |
| Precisão na T4 | `float32` (em `float16` o modelo entra em repetição nas falas longas) |
| Precisão em placa RTX recente | `bfloat16` |
| Lote | 4 falas |
| Fala marcada `[LENTO]` | esticada para 0,85 da velocidade |
| Formato do MP3 | 128 kbps, mono, 44,1 kHz, cerca de -19 LUFS |
