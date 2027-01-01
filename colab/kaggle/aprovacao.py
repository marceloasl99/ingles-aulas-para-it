#!/usr/bin/env python3
"""Gera amostras de aprovacao (~30 s por narrador + conversa completa) no Kaggle (GPU T4).

Dora (pt-BR) usa Kokoro v1.0 (pf_dora, Apache 2.0).
Emma (en-US, Austin), Mark (en-US, Midwest) e Oliver (en-GB, Londres) usam
Qwen3-TTS-12Hz-1.7B-VoiceDesign para criar as referencias limpas e
Qwen3-TTS-12Hz-1.7B-Base (float32 na T4) para sintetizar as amostras com as
mesmas referencias que serao usadas na producao das 100 aulas.
"""
import gc
import glob
import os
import subprocess
import sys
import urllib.request
from pathlib import Path

SAIDA = Path("/kaggle/working/aprovacao")
REF_DIR = SAIDA / "referencias"
TRABALHO = Path("/kaggle/tmp")
KOKORO_DIR = TRABALHO / "kokoro"
SAIDA.mkdir(parents=True, exist_ok=True)
REF_DIR.mkdir(parents=True, exist_ok=True)
TRABALHO.mkdir(parents=True, exist_ok=True)

# 1) Instala dependencias
print("Instalando pacotes...", flush=True)
subprocess.run([sys.executable, "-m", "pip", "install", "-q", "qwen-tts==0.1.1", "soundfile"], check=True)
subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--target", str(KOKORO_DIR), "kokoro-onnx==0.4.9"], check=True)

import numpy
import soundfile
import torch
from qwen_tts import Qwen3TTSModel
from transformers import pipeline

entrada = Path(glob.glob("/kaggle/input/**/audio.py", recursive=True)[0]).parent
sys.path.insert(0, str(entrada))
import audio  # noqa: E402

# Configuracao das 3 vozes em ingles (VoiceDesign -> referencia limpa -> Base)
VOZES_EN = {
    "EMMA": (
        "emma",
        "Female voice, about thirty-five years old, native American English speaker from Austin, Texas, "
        "with a subtle, warm, polished General American accent. Senior network and security architect: "
        "confident, articulate, calm, natural conversational pace, crisp studio recording with no background noise.",
        "Hello, I am Emma, calling from our Austin office. Today we are going to unpack "
        "advanced phrasing for engineering reviews, incident calls, and executive briefings.",
    ),
    "MARK": (
        "mark",
        "Male voice, about thirty-seven years old, native American English speaker from the Midwest United States. "
        "Senior industrial automation engineer: grounded, warm, baritone, steady and pragmatic, clear diction, "
        "natural conversational pace, clean studio recording with no background noise.",
        "Hey everyone, I am Mark from the Midwest plant. We just finished inspecting "
        "the control network, and everything looks solid ahead of tonight's maintenance window.",
    ),
    "OLIVER": (
        "oliver",
        "Male voice, about forty years old, native British English speaker from London, United Kingdom. "
        "Clear, educated Southern British RP accent, principal security consultant: measured, articulate, "
        "calm, with subtle dry wit, clean studio recording with no background noise.",
        "Hello, I am Oliver, joining from our London office. Whilst the overall architecture "
        "looks sound, there are a couple of details worth tightening up before we sign off.",
    ),
}

# Monologos (~30 s cada)
MONOLOGOS = [
    (
        "1-dora",
        "NARRADOR",
        "Oi! Eu sou a Dora, a narradora do curso, e entro com notas rápidas em português do Brasil. "
        "Meu papel é simples: apontar armadilhas de portunglês, falsos cognatos e diferenças culturais "
        "entre os Estados Unidos e o Reino Unido que costumam pegar até quem já fala inglês muito bem. "
        "Quando chegar a hora de treinar em voz alta, eu dou o sinal, você repete nas pausas "
        "e segue com os outros três colegas. Vamos ouvi-los agora?",
    ),
    (
        "2-emma",
        "EMMA",
        "Hey everyone, I'm Emma, dialing in from our Austin office in Texas. "
        "As a senior network and security architect, I lead the lessons right here in English, "
        "so we skip the textbook basics and go straight into the phrases you actually hear on live engineering calls. "
        "We'll cover connected speech, executive pushback, firewall reviews, cloud security, and AI governance. "
        "Listen closely to how word borders melt together, shadow the key lines out loud, and make them yours.",
    ),
    (
        "3-mark",
        "MARK",
        "Hey there, I'm Mark, joining from our Midwest manufacturing plant. "
        "I spend most of my week around production lines, programmable controllers, historians, and maintenance windows, "
        "so my job in the course is keeping every dialogue grounded in real shop floor reality. "
        "When an upgrade trips a watchdog or latency spikes right before shift handover, "
        "you need calm, direct American English that gets teams aligned fast. "
        "Glad to have you on the call with us.",
    ),
    (
        "4-oliver",
        "OLIVER",
        "Good morning, everyone. I'm Oliver, a principal security consultant based in our London office. "
        "Throughout the course, I bring the British perspective on vocabulary, pronunciation, and boardroom diplomacy. "
        "You'll hear how we handle collective nouns, why we ask for a fortnight instead of two weeks, "
        "and what a British director truly means when they call a tight deadline rather ambitious. "
        "Whilst Emma and Mark anchor the American side, I'm keen to sharpen your ear for global calls.",
    ),
]

# Conversa realista entre os 4 (~55-65 s)
CONVERSA = [
    ("NARRADOR", "Agora os quatro juntos em uma chamada rápida de alinhamento sobre uma atualização na planta."),
    ("EMMA", "Morning, everyone. Mark, I just saw an alert spike on the packaging line gateway after last night's patch. What are you seeing on the floor?"),
    ("MARK", "Hey Emma. Yeah, telemetry dropped for about ninety seconds right before shift handover. Latency is back to normal now, and production kept running, so we avoided an outage."),
    ("OLIVER", "Good morning, both. Our London mirror spotted the same blip at the exact same minute. Whilst it looks isolated for now, I'm slightly reluctant to roll out site three until we verify the root cause."),
    ("EMMA", "Fair point, Oliver. Let's pull the packet capture before we commit to another change window. Mark, can your team freeze further updates on that subnet until we confirm?"),
    ("MARK", "Already on it. I'll keep an eye on the line and drop the logs in our shared thread right away."),
    ("OLIVER", "Brilliant. Send those across and I'll review them with European engineering within the hour. If it turns out to be a vendor bug, we'll hold the rollout for a fortnight."),
    ("EMMA", "Sounds like a plan. Thanks, everyone, let's check back in after the trace review."),
    ("NARRADOR", "Repare no ritmo natural entre o inglês americano de Austin e do Midwest e o sotaque britânico de Londres. Se essas vozes ficaram claras e confortáveis, é só aprovar para começarmos as cem aulas."),
]

# 2) Gera falas da Dora via Kokoro em processo isolado
kokoro_base = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0"
for arquivo in ("kokoro-v1.0.onnx", "voices-v1.0.bin"):
    destino = TRABALHO / arquivo
    if not destino.exists():
        print(f"Baixando {arquivo}...", flush=True)
        urllib.request.urlretrieve(f"{kokoro_base}/{arquivo}", destino)


def gerar_kokoro(texto, nome_tmp):
    txt = TRABALHO / f"{nome_tmp}.txt"
    wav = TRABALHO / f"{nome_tmp}.wav"
    txt.write_text(texto, encoding="utf-8")
    codigo = (
        "import sys, soundfile; from kokoro_onnx import Kokoro; "
        "m, v, t, o = sys.argv[1:5]; "
        "w, sr = Kokoro(m, v).create(open(t, encoding='utf-8').read(), voice='pf_dora', speed=1.0, lang='pt-br'); "
        "soundfile.write(o, w, sr)"
    )
    subprocess.run(
        [sys.executable, "-c", codigo, str(TRABALHO / "kokoro-v1.0.onnx"),
         str(TRABALHO / "voices-v1.0.bin"), str(txt), str(wav)],
        env={**os.environ, "PYTHONPATH": str(KOKORO_DIR)},
        check=True,
    )
    onda, taxa = soundfile.read(str(wav), dtype="float32")
    return onda, taxa


def salvar_wav_ref(caminho, onda, taxa):
    # Adiciona 0,5 s de silencio no fim e grava em 24 kHz mono s16
    silencio = numpy.zeros(int(taxa * 0.5), dtype="float32")
    tmp_in = TRABALHO / "ref_tmp.wav"
    soundfile.write(str(tmp_in), numpy.concatenate([onda, silencio]), taxa)
    subprocess.run(
        ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", str(tmp_in),
         "-ac", "1", "-ar", "24000", "-sample_fmt", "s16", str(caminho)],
        check=True,
    )


def gravar_mp3(nome, onda, taxa):
    tmp_wav = TRABALHO / f"{nome}_out.wav"
    soundfile.write(str(tmp_wav), onda, taxa)
    subprocess.run(
        ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", str(tmp_wav),
         "-af", "loudnorm=I=-19:TP=-1.5:LRA=11", "-ac", "1", "-ar", "44100", "-b:a", "128k",
         str(SAIDA / f"{nome}.mp3")],
        check=True,
    )


def normalizar_rms(onda, alvo=0.089):
    nivel = float(numpy.sqrt(numpy.mean(onda ** 2))) or 1.0
    return numpy.clip(onda * (alvo / nivel), -0.98, 0.98)


# 3) Carrega Whisper para conferencia automatica
print("Carregando Whisper large-v3-turbo...", flush=True)
ouvir = pipeline(
    "automatic-speech-recognition",
    model=audio.OUVINTES["turbo"],
    device="cuda:0",
    dtype=torch.float16,
)


def nota_whisper(onda, taxa, texto, idioma):
    ouvido = ouvir(
        {"raw": onda.copy(), "sampling_rate": taxa},
        return_timestamps=True,
        generate_kwargs={"language": idioma, "task": "transcribe"},
    )["text"].strip()
    return audio.semelhanca(texto, ouvido), ouvido


relatorio = []

# 4) Cria as 3 vozes de referencia com Qwen3-TTS-VoiceDesign
print("Carregando Qwen3-TTS-12Hz-1.7B-VoiceDesign...", flush=True)
vd = Qwen3TTSModel.from_pretrained(audio.QWEN_DESENHO, device_map="cuda:0", dtype=torch.float32)

for voz, (nome, descricao, frase) in VOZES_EN.items():
    melhor = None
    for tentativa in range(1, 5):
        ondas, taxa = vd.generate_voice_design(
            text=frase,
            language="english",
            instruct=descricao,
            max_new_tokens=int(12.5 * 40),
        )
        onda = ondas[0].astype("float32")
        dur = len(onda) / taxa
        nota, ouvido = nota_whisper(onda, taxa, frase, "english")
        ok = 4.0 <= dur <= 22.0 and nota >= 0.90
        print(f"REF {voz} tentativa {tentativa}: {dur:.1f}s | {nota:.0%} | ouvido: {ouvido[:80]}", flush=True)
        if melhor is None or (ok, nota) > (melhor[0], melhor[1]):
            melhor = (ok, nota, onda, taxa, dur, ouvido, tentativa)
        if ok and nota >= 0.95:
            break
    ok, nota, onda, taxa, dur, ouvido, tentativa = melhor
    salvar_wav_ref(REF_DIR / f"{nome}.wav", onda, taxa)
    (REF_DIR / f"{nome}.txt").write_text(frase + "\n", encoding="utf-8", newline="\n")
    linha = f"REF {voz} ({nome}.wav): {dur:.1f}s, Whisper {nota:.0%}, tentativa {tentativa}"
    print(linha, flush=True)
    relatorio.append(linha)

del vd
gc.collect()
torch.cuda.empty_cache()

# 5) Carrega Qwen3-TTS-1.7B-Base (float32 na T4 — mesmo modo de producao!)
print("Carregando Qwen3-TTS-12Hz-1.7B-Base...", flush=True)
base_model = Qwen3TTSModel.from_pretrained(audio.QWEN_BASE["1.7B"], device_map="cuda:0", dtype=torch.float32)
prompts = {}
for voz, (nome, _, _) in VOZES_EN.items():
    prompts[voz] = base_model.create_voice_clone_prompt(
        ref_audio=str(REF_DIR / f"{nome}.wav"),
        ref_text=(REF_DIR / f"{nome}.txt").read_text(encoding="utf-8").strip(),
    )


def falar_en(voz, texto):
    melhor = None
    teto = int(12.5 * (len(texto) / 5 + 14))
    for tentativa in range(1, 5):
        ondas, taxa = base_model.generate_voice_clone(
            text=[texto],
            language=["english"],
            voice_clone_prompt=prompts[voz],
            max_new_tokens=teto,
        )
        onda = ondas[0].astype("float32")
        dur = len(onda) / taxa
        normal = audio.duracao_normal(len(texto), dur)
        nota, ouvido = nota_whisper(onda, taxa, texto, "english")
        if melhor is None or (normal, nota) > (melhor[0], melhor[1]):
            melhor = (normal, nota, onda, taxa, dur, ouvido, tentativa)
        if normal and nota >= 0.92:
            break
    normal, nota, onda, taxa, dur, ouvido, tentativa = melhor
    tag = "" if normal and nota >= 0.90 else " REVISAR"
    print(f"FALA {voz}: {dur:.1f}s | {nota:.0%} | t{tentativa}{tag} | {texto[:55]}...", flush=True)
    relatorio.append(f"FALA {voz}: {dur:.1f}s, Whisper {nota:.0%}, tentativa {tentativa}{tag}")
    return normalizar_rms(onda), taxa


# 6) Gera os 4 monologos de ~30 s
print("\n=== MONOLOGOS ===", flush=True)
for arquivo, voz, texto in MONOLOGOS:
    if voz == "NARRADOR":
        onda, taxa = gerar_kokoro(texto, arquivo)
        nota, _ = nota_whisper(onda, taxa, texto, "portuguese")
        dur = len(onda) / taxa
        msg = f"FALA NARRADOR ({arquivo}): {dur:.1f}s, Whisper {nota:.0%}"
        print(msg, flush=True)
        relatorio.append(msg)
        onda = normalizar_rms(onda)
    else:
        onda, taxa = falar_en(voz, texto)
        dur = len(onda) / taxa
    gravar_mp3(arquivo, onda, taxa)
    print(f"PRONTA {arquivo}.mp3 ({dur:.1f}s)", flush=True)

# 7) Gera a conversa completa com os 4 juntos
print("\n=== CONVERSA ===", flush=True)
partes = []
sr_final = 24000
for idx, (voz, texto) in enumerate(CONVERSA, 1):
    if voz == "NARRADOR":
        onda, taxa = gerar_kokoro(texto, f"conv_{idx}")
        nota, _ = nota_whisper(onda, taxa, texto, "portuguese")
        print(f"CONV {idx} NARRADOR: {len(onda) / taxa:.1f}s | {nota:.0%}", flush=True)
        relatorio.append(f"CONV {idx} NARRADOR: {len(onda) / taxa:.1f}s, Whisper {nota:.0%}")
        onda = normalizar_rms(onda)
    else:
        onda, taxa = falar_en(voz, texto)
    sr_final = taxa
    pausa = 0.65 if voz == "NARRADOR" else 0.45
    partes.append(onda)
    partes.append(numpy.zeros(int(taxa * pausa), dtype="float32"))

junto = numpy.concatenate(partes[:-1])
gravar_mp3("5-conversa", junto, sr_final)
msg_conv = f"PRONTA 5-conversa.mp3 ({len(junto) / sr_final:.1f}s)"
print(msg_conv, flush=True)
relatorio.append(msg_conv)

(SAIDA / "relatorio.txt").write_text("\n".join(relatorio) + "\n", encoding="utf-8")
print("\nFIM! Arquivos em", SAIDA, flush=True)
