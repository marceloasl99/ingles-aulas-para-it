#!/usr/bin/env python3
"""Gera o áudio das aulas a partir dos roteiros.

Há dois motores de voz:
  qwen    Qwen3-TTS, que roda no próprio computador, com placa NVIDIA (padrão)
  gemini  serviço do Google, com cota gratuita de 10 pedidos por dia

Uso:
  python tools/audio.py ambiente         confere se o computador está pronto
  python tools/audio.py vozes-qwen       cria as 4 vozes de referência
  python tools/audio.py gerar 1          gera (ou continua) a Aula 001
  python tools/audio.py gerar 1-10       gera as aulas 001 a 010
  python tools/audio.py gerar todas      gera as 100 aulas
  python tools/audio.py situacao         mostra o que já foi gerado
  python tools/audio.py plano 1          mostra quantos pedidos de voz faltam
  python tools/audio.py conferir 1       ouve cada fala gerada e compara com o roteiro
  python tools/audio.py descartar 1 "parte do texto"   tira uma fala, para gerar outra

Cada trecho de voz fica guardado em audios/_cache/. Se a geração parar no meio,
rode o mesmo comando de novo: ele continua de onde parou. O passo a passo
completo está em docs/AUDIO.md.
"""

import argparse
import array
import base64
import datetime
import difflib
import hashlib
import io
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unicodedata
import urllib.request
import wave
from pathlib import Path

from curso import (RAIZ_PADRAO, RE_BLOCO, RE_FALA, RE_PAUSA, RE_TITULO, TOTAL_AULAS,
                   caminho_audio, caminho_roteiro, ler_linhas)

# ------------------------------------------------------------ configuração

PERSONAGENS = ["NARRADOR", "EMMA", "MARK", "OLIVER"]

# --- motor gemini
MODELO = "gemini-3.8-flash-tts"
MODELO_OUVINTE = "gemini-3.8-flash"   # transcreve o MP3 pronto, para a conferência

# Vozes aprovadas em 01/01/2027 (ver docs/AUDIO.md, seção 6).
VOZES = {
    "NARRADOR": "pt-br-tutor-7",
    "EMMA": "en-us-tutor-10",
    "MARK": "en-us-techagent-10",
    "OLIVER": "en-gb-training-11",
}

# O jeito de falar é pedido em inglês, como a documentação do Gemini recomenda.
ESTILO_NARRADOR = "natural, friendly and clear, like a colleague explaining something; moderate pace"
ESTILO_INGLES = "natural, friendly and clear, at a relaxed conversational pace"
ESTILO_LENTO = "clear and calm, slightly slow, articulating word boundaries cleanly for advanced shadowing"

JUNCAO = " <short pause> "  # entre duas falas seguidas da mesma voz, no mesmo pedido
LIMITE_VOZ = 900            # caracteres por pedido, quando o pedido tem uma voz só
LIMITE_PAUSA = 2400         # caracteres por pedido, quando leva um trecho inteiro

# --- motor qwen
# O modelo "Base" imita a voz de uma gravação de referência. O de 1.7B é o padrão;
# o de 0.6B pede menos memória da placa de vídeo (opção --modelo 0.6B).
QWEN_BASE = {"1.7B": "Qwen/Qwen3-TTS-12Hz-1.7B-Base", "0.6B": "Qwen/Qwen3-TTS-12Hz-0.6B-Base"}
QWEN_DESENHO = "Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign"  # cria uma voz a partir de uma descrição
RITMO_LENTO = 0.85          # o Qwen não recebe pedido de ritmo: a fala [LENTO] é esticada
QUADROS_POR_SEGUNDO = 12.5  # o modelo gera 12,5 quadros de áudio por segundo de fala
TENTATIVAS_QWEN = 3         # quantas vezes refaz um trecho que sai curto ou longo demais

# --- conferência local: um modelo de transcrição ouve cada fala gerada
OUVINTES = {"turbo": "openai/whisper-large-v3-turbo", "small": "openai/whisper-small",
            "base": "openai/whisper-base"}
NOTA_MINIMA = 0.80          # semelhança entre o roteiro e o que o modelo ouviu; abaixo disso, a fala é apontada
NOTA_MINIMA_CURTA = 0.50    # o mesmo, para falas de até 12 letras, que o modelo transcreve pior
REPROVACOES_MAXIMAS = 2     # depois disso a fala não é mais descartada sozinha: é para ouvir

# Descrição e frase de referência de cada voz, para o comando vozes-qwen.
VOZES_QWEN = {
    "NARRADOR": ("narrador", "portuguese",
                 "Female voice, about 35 years old, native speaker of Brazilian Portuguese from São Paulo. "
                 "Warm, clear, articulate colleague voice, medium pitch, natural and calm, moderate pace.",
                 "Olá! Eu sou a Dora, a narradora do curso. Entro rapidamente em português "
                 "quando houver uma armadilha de portunglês ou uma nuance cultural que valha destacar."),
    "EMMA": ("emma", "english",
             "Female voice, about 35 years old, native American English speaker. "
             "Senior network and security architect, crisp, warm, confident, relaxed professional pace.",
             "Hello, I am Emma, calling from our Austin office. Today we are going to unpack "
             "advanced phrasing for engineering reviews and executive briefings."),
    "MARK": ("mark", "english",
             "Male voice, about 36 years old, native American English speaker. "
             "Industrial automation engineer, grounded, calm, clear diction, conversational pace.",
             "Hey everyone, I am Mark from the Midwest plant. We just finished inspecting "
             "the control network and everything looks solid for the maintenance window."),
    "OLIVER": ("oliver", "english",
               "Male voice, about 38 years old, native British English speaker from London. "
               "Principal security consultant, articulate, measured, subtle wit, clear RP accent.",
               "Hello, I am Oliver, joining from our London office. Whilst the overall architecture "
               "looks sound, there are a couple of details worth tightening up before sign-off."),
}

# A narradora não usa o Qwen: usa o Kokoro (licença Apache 2.0), voz brasileira pf_dora,
# escolhida em 01/01/2027. Ele roda bem só com o processador.
KOKORO_VERSAO, KOKORO_VOZ, KOKORO_IDIOMA = "kokoro-v1.0", "pf_dora", "pt-br"
KOKORO_ARQUIVOS = ("kokoro-v1.0.onnx", "voices-v1.0.bin")          # baixados em vozes/kokoro/
KOKORO_URL = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
COM_REFERENCIA = [v for v in PERSONAGENS if v != "NARRADOR"]        # vozes que copiam uma gravação

# --- montagem
RESPIRO = 0.45            # segundos de silêncio entre duas vozes
RESPIRO_MESMA_VOZ = 0.35  # entre duas falas da mesma voz, quando vêm de pedidos separados
ENTRE_BLOCOS = 1.2        # segundos de silêncio na troca de bloco
TAXA = 24000              # todo trecho fica guardado em 24 kHz, mono, 16 bits
ALVO_DB = -21.0           # nível médio de cada voz antes do ajuste final
MONTAGEM = "montagem-1"   # muda quando a forma de montar o MP3 muda (refaz os MP3 prontos)


def estilo_de(voz, lento):
    if voz == "NARRADOR":
        return ESTILO_NARRADOR
    return ESTILO_LENTO if lento else ESTILO_INGLES


_RESUMOS = {}


def resumo_de_arquivo(caminho):
    """Identifica o conteúdo de um arquivo. O resultado fica guardado enquanto o arquivo não muda."""
    try:
        s = caminho.stat()
    except OSError:
        return "sem-arquivo"
    marca = (str(caminho), s.st_size, s.st_mtime_ns)
    if marca not in _RESUMOS:
        dados = caminho.read_bytes()
        if caminho.suffix == ".txt":
            dados = dados.replace(b"\r\n", b"\n")     # o Git troca as quebras de linha no Windows
        _RESUMOS[marca] = hashlib.sha1(dados).hexdigest()[:12]
    return _RESUMOS[marca]


class Pedido:
    """Um pedido de voz: um ou mais turnos seguidos, cada um com [voz, lento, texto]."""

    def __init__(self, motor, raiz, modelo=None):
        self.motor, self.raiz, self.modelo, self.turnos = motor, raiz, modelo, []

    @property
    def vozes(self):
        return list(dict.fromkeys(t[0] for t in self.turnos))

    @property
    def caracteres(self):
        return sum(len(t[2]) for t in self.turnos)

    @property
    def rotulo(self):
        lento = " lento" if len(self.turnos) == 1 and self.turnos[0][1] else ""
        return "+".join(self.vozes) + lento

    @property
    def chave(self):
        if self.motor == "qwen" and self.turnos[0][0] == "NARRADOR":
            _, lento, texto = self.turnos[0]
            partes = [KOKORO_VERSAO, KOKORO_VOZ, str(RITMO_LENTO) if lento else "1", texto]
        elif self.motor == "qwen":
            voz, lento, texto = self.turnos[0]
            nome = VOZES_QWEN[voz][0]
            pasta = self.raiz / "vozes" / "qwen"
            partes = ["qwen", self.modelo, resumo_de_arquivo(pasta / f"{nome}.wav"),
                      resumo_de_arquivo(pasta / f"{nome}.txt"),
                      str(RITMO_LENTO) if lento else "1", texto]
        elif len(self.turnos) == 1:
            voz, lento, texto = self.turnos[0]
            partes = [MODELO, VOZES[voz], estilo_de(voz, lento), texto]
        else:
            partes = ["lote", MODELO]
            for voz, lento, texto in self.turnos:
                partes += [VOZES[voz], estilo_de(voz, lento), texto]
        return hashlib.sha1("|".join(partes).encode("utf-8")).hexdigest()[:16]


# ------------------------------------------------------------ roteiro

def ler_lexico(raiz):
    """Lê a tabela da seção 5 de docs/AUDIO.md: escrito, falado e, se houver, falado no Reino Unido."""
    lexico, dentro = [], False
    for linha in ler_linhas(raiz / "docs" / "AUDIO.md"):
        if linha.startswith("## "):
            dentro = linha.startswith("## 5.")
            continue
        if not dentro or not linha.startswith("|"):
            continue
        celulas = [c.strip() for c in linha.strip().strip("|").split("|")]
        if len(celulas) < 2 or celulas[0] in ("Escrito", "") or set(celulas[0]) <= set(":- "):
            continue
        britanico = celulas[2] if len(celulas) > 2 and celulas[2] else None
        lexico.append((celulas[0], celulas[1], britanico))
    # As entradas mais compridas vêm antes: "OPC UA" tem de ser trocado antes de "UA".
    return sorted(lexico, key=lambda e: -len(e[0]))


def aplicar_lexico(texto, lexico, voz="EMMA"):
    """Troca siglas e estrangeirismos pela forma falada (só nas vozes em inglês).

    Sigla (toda em maiúsculas) só casa escrita igual. As outras entradas casam
    com maiúscula ou minúscula e aceitam um "s" de plural. Plural com "es"
    (switches) precisa de linha própria na tabela.
    """
    letra = "A-Za-zÀ-ÖØ-öø-ÿ"
    for escrito, falado, britanico in lexico:
        if voz == "OLIVER" and britanico:
            falado = britanico
        if escrito.isupper():
            padrao = rf"(?<![{letra}]){re.escape(escrito)}(?![{letra}])"
            texto = re.sub(padrao, lambda m: falado, texto)
        else:
            padrao = rf"(?<![{letra}]){re.escape(escrito)}(s?)(?![{letra}])"
            texto = re.sub(padrao, lambda m: falado + m.group(1), texto, flags=re.IGNORECASE)
    return texto


def ler_roteiro(caminho):
    titulo, itens = None, []
    for n, linha in enumerate(ler_linhas(caminho), 1):
        linha = linha.strip()
        if not linha:
            continue
        m = RE_TITULO.match(linha)
        if m:
            titulo = m.group(2)
        elif RE_BLOCO.match(linha):
            itens.append(("bloco",))
        elif RE_PAUSA.match(linha):
            itens.append(("pausa", int(RE_PAUSA.match(linha).group(1))))
        elif RE_FALA.match(linha):
            m = RE_FALA.match(linha)
            itens.append(("fala", m.group(1).split("|")[0], bool(m.group(2)), m.group(3).strip()))
        else:
            raise SystemExit(f"{caminho.name}, linha {n}: fora do formato. "
                             f"Rode antes: python tools/curso.py validar")
    return titulo, itens


def linha_do_tempo(itens, lexico, motor, agrupar, raiz, modelo=None):
    """Transforma o roteiro em uma sequência de ("voz", Pedido) e ("silencio", segundos).

    agrupar="pausa": um pedido leva tudo o que está entre duas pausas, com até
    2 vozes (menos pedidos). agrupar="voz": cada pedido tem uma voz só. O motor
    qwen não tem cota: cada fala do roteiro é um pedido.
    """
    juntar = motor == "gemini"
    max_vozes = 2 if juntar and agrupar == "pausa" else 1
    limite = LIMITE_PAUSA if max_vozes == 2 else LIMITE_VOZ
    tempo = [("silencio", 0.3)]
    for item in itens:
        ultimo = tempo[-1]
        if item[0] == "pausa":
            tempo.append(("silencio", float(item[1])))
            continue
        if item[0] == "bloco":
            if len(tempo) > 1:
                tempo.append(("silencio", ENTRE_BLOCOS))
            continue
        _, voz, lento, texto = item
        if voz != "NARRADOR":
            texto = aplicar_lexico(texto, lexico, voz)
        if ultimo[0] == "voz":
            p = ultimo[1]
            anterior = p.turnos[-1]
            if juntar and p.caracteres + len(texto) <= limite:
                if anterior[0] == voz and anterior[1] == lento:
                    anterior[2] += JUNCAO + texto
                    continue
                if max_vozes == 2 and len(set(p.vozes) | {voz}) <= 2:
                    p.turnos.append([voz, lento, texto])
                    continue
            tempo.append(("silencio", RESPIRO_MESMA_VOZ if anterior[0] == voz else RESPIRO))
        novo = Pedido(motor, raiz, modelo)
        novo.turnos.append([voz, lento, texto])
        tempo.append(("voz", novo))
    tempo.append(("silencio", 0.8))
    return tempo


# ------------------------------------------------------------ motor gemini

def ler_chave(raiz):
    chave = os.environ.get("GEMINI_API_KEY", "").strip()
    arquivo = raiz / ".env"
    if not chave and arquivo.exists():
        for linha in io.open(arquivo, encoding="utf-8-sig"):
            m = re.match(r"\s*GEMINI_API_KEY\s*=\s*(.*)\s*$", linha)
            if m:
                chave = m.group(1).strip().strip('"').strip("'")
    if not chave or chave == "COLE_SUA_CHAVE_AQUI":
        raise SystemExit("Falta a chave GEMINI_API_KEY no arquivo .env (ver docs/AUDIO.md).")
    return chave


def criar_cliente(raiz, espera=900):
    try:
        from google import genai
    except ImportError:
        raise SystemExit('Falta a biblioteca do Google. Rode: python -m pip install "google-genai>=2.25.0"')
    # attempts=1: sem isso, a biblioteca esconde o erro de cota esgotada (429) e
    # fica esperando calada pelo tempo que o servidor pedir, que pode ser de horas.
    return genai.Client(api_key=ler_chave(raiz),
                        http_options={"api_version": "v1beta", "timeout": espera * 1000,
                                      "retry_options": {"attempts": 1}})


def com_prazo(funcao, prazo):
    """Roda a função e desiste se ela não responder no prazo (em segundos).

    A biblioteca do Google às vezes fica parada sem resposta e sem erro. Por
    isso o pedido roda em uma linha de execução à parte, que é abandonada.
    """
    caixa = {}

    def alvo():
        try:
            caixa["valor"] = funcao()
        except Exception as e:
            caixa["erro"] = e

    linha = threading.Thread(target=alvo, daemon=True)
    linha.start()
    linha.join(prazo)
    if linha.is_alive():
        raise TimeoutError(f"sem resposta em {prazo:.0f} s")
    if "erro" in caixa:
        raise caixa["erro"]
    return caixa["valor"]


class MotorGemini:
    nome = "gemini"

    def __init__(self, raiz):
        self.cliente = criar_cliente(raiz)

    def gerar(self, p):
        """Faz um pedido de voz e devolve os bytes de um WAV."""
        vozes = p.vozes
        conteudo = []
        for voz, lento, texto in p.turnos:
            nota = {"type": "speech_metadata", "style": estilo_de(voz, lento)}
            if len(vozes) > 1:
                nota["speaker"] = voz
            conteudo.append({"type": "text", "text": texto, "annotations": [nota]})
        if len(vozes) > 1:
            config = {"speakers": [{"speaker": v, "voice": VOZES[v]} for v in vozes]}
        else:
            config = [{"voice": VOZES[vozes[0]]}]

        def pedir():
            resposta = self.cliente.interactions.create(
                model=MODELO,
                input=[{"type": "user_input", "content": conteudo}],
                response_format={"type": "audio"},
                generation_config={"speech_config": config},
            )
            return base64.b64decode(resposta.output_audio.data)

        return com_prazo(pedir, 60 + p.caracteres / 6)


# ------------------------------------------------------------ motor qwen

def carregar_qwen(modelo, dispositivo="auto", precisao="auto"):
    """Carrega um modelo do Qwen3-TTS. Na primeira vez, ele é baixado (4,5 GB o de 1.7B)."""
    try:
        import torch
        from qwen_tts import Qwen3TTSModel
    except ImportError as e:
        raise SystemExit(f"Falta o Qwen3-TTS ({e}). Rode: python -m pip install -r tools/requirements-audio.txt "
                         "(ver docs/AUDIO.md, seção 2).")
    if dispositivo == "auto":
        if not torch.cuda.is_available():
            raise SystemExit(
                "O PyTorch não achou a placa NVIDIA (CUDA). Rode `python tools/audio.py ambiente` para ver o que "
                "falta. Para um teste curto sem placa, muito lento, use --dispositivo cpu.")
        dispositivo = "cuda"
    print(f"  carregando {modelo} em {dispositivo} (na primeira vez, o modelo é baixado)...", flush=True)
    if dispositivo == "cpu":
        return Qwen3TTSModel.from_pretrained(modelo, device_map="cpu", dtype=torch.float32)
    if precisao == "auto":
        # Placas anteriores à série 30 (a T4 do Colab e do Kaggle) não têm bfloat16 próprio. Nelas, float16 faz o
        # modelo travar em repetições nas falas compridas: usa float32, que pede mais memória.
        precisao = "bfloat16" if torch.cuda.get_device_capability(0)[0] >= 8 else "float32"
    print(f"  precisão: {precisao}", flush=True)
    return Qwen3TTSModel.from_pretrained(modelo, device_map="cuda:0", dtype=getattr(torch, precisao))


def idioma_qwen(modelo, nome):
    """Confere, na lista do próprio modelo, se ele tem o idioma (english, portuguese)."""
    idiomas = modelo.get_supported_languages()
    if idiomas is None:
        return nome
    for idioma in idiomas:
        if str(idioma).lower() == nome:
            return idioma
    raise SystemExit(f"O modelo não lista o idioma '{nome}'. Ele aceita: {idiomas}")


def salvar_wav_padrao(onda, taxa, ritmo=1.0):
    """Converte o áudio do Qwen para o padrão do cache (24 kHz, mono, 16 bits)."""
    import soundfile
    with tempfile.TemporaryDirectory() as tmp:
        entrada, saida = Path(tmp) / "entrada.wav", Path(tmp) / "saida.wav"
        soundfile.write(str(entrada), onda, taxa)
        comando = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", str(entrada)]
        if ritmo != 1.0:
            comando += ["-af", f"atempo={ritmo}"]
        comando += ["-ac", "1", "-ar", str(TAXA), "-sample_fmt", "s16", str(saida)]
        r = subprocess.run(comando, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode != 0:
            raise SystemExit(f"O ffmpeg falhou: {r.stderr[-400:]}")
        return saida.read_bytes()


def gravar_inteiro(destino, dados):
    """Grava em um arquivo provisório e só então troca o nome: uma queda no meio não deixa fala pela metade."""
    provisorio = destino.with_name(destino.name + ".parte")
    provisorio.write_bytes(dados)
    os.replace(provisorio, destino)


def segundos_do_wav(dados):
    with wave.open(io.BytesIO(dados)) as w:
        return w.getnframes() / w.getframerate()


def duracao_normal(caracteres, segundos, lento=False):
    """Diz se a duração combina com o tamanho do texto.

    Curto demais indica fala cortada; longo demais, fala travada, repetida ou
    inventada. A fala normal tem cerca de 15 caracteres por segundo.
    """
    folga = 1 / RITMO_LENTO if lento else 1.0
    return caracteres / 26 <= segundos <= (caracteres / 6 + 4) * folga


class MotorKokoro:
    """A narradora. Baixa o modelo na primeira vez (cerca de 340 MB)."""

    def __init__(self, raiz):
        try:
            from kokoro_onnx import Kokoro
        except ImportError:
            raise SystemExit("Falta o pacote kokoro-onnx. Rode: python -m pip install -r tools/requirements-audio.txt")
        pasta = raiz / "vozes" / "kokoro"
        pasta.mkdir(parents=True, exist_ok=True)
        for nome in KOKORO_ARQUIVOS:
            if not (pasta / nome).exists():
                print(f"Baixando {nome} (só na primeira vez)...", flush=True)
                urllib.request.urlretrieve(KOKORO_URL + nome, pasta / f"{nome}.parte")
                os.replace(pasta / f"{nome}.parte", pasta / nome)
        self.modelo = Kokoro(*(str(pasta / nome) for nome in KOKORO_ARQUIVOS))

    def gerar(self, p):
        _, lento, texto = p.turnos[0]
        onda, taxa = self.modelo.create(texto, voice=KOKORO_VOZ, speed=1.0, lang=KOKORO_IDIOMA)
        return salvar_wav_padrao(onda, taxa, RITMO_LENTO if lento else 1.0)


class MotorQwen:
    nome = "qwen"

    def __init__(self, raiz, modelo, dispositivo="auto", precisao="auto"):
        self.pasta = raiz / "vozes" / "qwen"
        faltam = [VOZES_QWEN[v][0] for v in COM_REFERENCIA
                  if not (self.pasta / f"{VOZES_QWEN[v][0]}.wav").exists()
                  or not (self.pasta / f"{VOZES_QWEN[v][0]}.txt").exists()]
        if faltam:
            raise SystemExit(f"Faltam as vozes de referência de: {', '.join(faltam)}. "
                             f"Rode antes: python tools/audio.py vozes-qwen")
        self.raiz, self.opcoes_do_modelo = raiz, (modelo, dispositivo, precisao)
        self.modelo, self.narradora = None, None     # cada um é carregado só quando fizer falta
        self.idiomas, self.referencias = {}, {}

    def preparar_voz(self, voz):
        if self.modelo is None:
            self.modelo = carregar_qwen(*self.opcoes_do_modelo)
        if voz not in self.referencias:
            nome, idioma = VOZES_QWEN[voz][0], VOZES_QWEN[voz][1]
            self.idiomas[voz] = idioma_qwen(self.modelo, idioma)
            self.referencias[voz] = self.modelo.create_voice_clone_prompt(
                ref_audio=str(self.pasta / f"{nome}.wav"),
                ref_text=(self.pasta / f"{nome}.txt").read_text(encoding="utf-8").strip())

    def gerar_lote(self, pedidos):
        """Gera de uma vez várias falas da mesma voz. Devolve os bytes de um WAV por fala."""
        voz = pedidos[0].turnos[0][0]
        if voz == "NARRADOR":
            if self.narradora is None:
                self.narradora = MotorKokoro(self.raiz)
            return [self.narradora.gerar(p) for p in pedidos]
        self.preparar_voz(voz)
        textos = [p.turnos[0][2] for p in pedidos]
        # Teto de duração: sem ele, uma fala que "trava" pode render minutos de áudio.
        teto = int(QUADROS_POR_SEGUNDO * (max(len(x) for x in textos) / 5 + 8))
        ondas, taxa = self.modelo.generate_voice_clone(
            text=textos, language=[self.idiomas[voz]] * len(textos),
            voice_clone_prompt=self.referencias[voz], max_new_tokens=teto)
        return [salvar_wav_padrao(onda, taxa, RITMO_LENTO if p.turnos[0][1] else 1.0)
                for onda, p in zip(ondas, pedidos)]

    def gerar(self, p):
        return self.gerar_lote([p])[0]


def falta_de_memoria(e):
    return "out of memory" in str(e).lower()


def gerar_trechos_qwen(motor, faltam, pasta, lote, maximo):
    """Gera com o Qwen os trechos que faltam, em lotes da mesma voz. Devolve o motivo da parada, ou None."""
    if maximo is not None:
        faltam = faltam[:maximo]
    por_voz = {}
    for p in faltam:
        por_voz.setdefault(p.turnos[0][0], []).append(p)
    feitos, total, fala, inicio_geral = 0, len(faltam), 0.0, time.time()
    for voz, pedidos in por_voz.items():
        # Falas de tamanho parecido no mesmo lote: o lote dura o tempo da fala mais longa.
        fila = sorted(pedidos, key=lambda p: p.caracteres)
        while fila:
            grupo, fila = fila[:lote], fila[lote:]
            try:
                audios = motor.gerar_lote(grupo)
            except Exception as e:
                if not falta_de_memoria(e):
                    raise
                try:
                    import torch
                    torch.cuda.empty_cache()
                except ImportError:
                    pass
                if lote == 1:
                    return ("faltou memória na placa de vídeo mesmo com uma fala por vez. "
                            "Feche outros programas ou use --modelo 0.6B")
                lote = max(1, lote // 2)
                print(f"      faltou memória na placa: o lote passa a ter {lote} fala(s)", flush=True)
                fila = grupo + fila
                continue
            for p, dados in zip(grupo, audios):
                lento = p.turnos[0][1]
                segundos, tentativa = segundos_do_wav(dados), 1
                while (voz != "NARRADOR" and not duracao_normal(p.caracteres, segundos, lento)     # o Kokoro repete igual
                       and tentativa < TENTATIVAS_QWEN):
                    tentativa += 1
                    outro = motor.gerar(p)
                    s = segundos_do_wav(outro)
                    # Fica com a tentativa mais próxima da duração esperada.
                    if abs(s - p.caracteres / 15) < abs(segundos - p.caracteres / 15):
                        dados, segundos = outro, s
                normal = duracao_normal(p.caracteres, segundos, lento)
                gravar_inteiro(pasta / f"{p.chave}.wav", dados)
                with io.open(pasta / "indice.jsonl", "a", encoding="utf-8") as f:
                    f.write(json.dumps({"chave": p.chave, "motor": motor.nome, "segundos": round(segundos, 2),
                                        "tentativas": tentativa, "conferir": not normal,
                                        "turnos": p.turnos}, ensure_ascii=False) + "\n")
                feitos += 1
                fala += segundos
                alerta = "" if normal else "  <-- duração fora do esperado, conferir"
                refeito = f", {tentativa} tentativas" if tentativa > 1 else ""
                print(f"  [{feitos}/{total}] {p.rotulo}: {p.caracteres} caracteres -> "
                      f"{segundos:.1f} s de áudio{refeito}{alerta}", flush=True)
            gasto = time.time() - inicio_geral
            if feitos and gasto > 0:
                resta = (total - feitos) * gasto / feitos
                print(f"      até aqui: {fala / 60:.1f} min de fala em {gasto / 60:.1f} min "
                      f"({fala / gasto:.1f}x o tempo real); faltam cerca de {resta / 60:.0f} min nesta aula",
                      flush=True)
    return None


def cmd_vozes_qwen(raiz, args):
    """Cria, com o modelo de desenho de voz, a gravação de referência de cada personagem."""
    import soundfile
    pasta = raiz / "vozes" / "qwen"
    opcoes = pasta / "opcoes"
    pasta.mkdir(parents=True, exist_ok=True)
    quais = [v for v in COM_REFERENCIA if not args.voz or VOZES_QWEN[v][0] == args.voz]
    if args.opcoes <= 1:
        quais = [v for v in quais if args.refazer or not (pasta / f"{VOZES_QWEN[v][0]}.wav").exists()]
        if not quais:
            print("As vozes já existem em vozes/qwen/. Use --refazer para criar outras, "
                  "ou --opcoes 3 para criar 3 opções de cada e escolher.")
            return 0
    modelo = carregar_qwen(QWEN_DESENHO, args.dispositivo)
    for voz in quais:
        nome, idioma, descricao, frase = VOZES_QWEN[voz]
        for k in range(1, max(1, args.opcoes) + 1):
            destino = pasta / f"{nome}.wav" if args.opcoes <= 1 else opcoes / f"{nome}-{k}.wav"
            destino.parent.mkdir(parents=True, exist_ok=True)
            ondas, taxa = modelo.generate_voice_design(
                text=frase, language=idioma_qwen(modelo, idioma), instruct=descricao,
                max_new_tokens=int(QUADROS_POR_SEGUNDO * 40))
            soundfile.write(str(destino), ondas[0], taxa)
            destino.with_suffix(".txt").write_text(frase + "\n", encoding="utf-8")
            print(f"  {voz}: {destino} ({len(ondas[0]) / taxa:.1f} s)", flush=True)
    if args.opcoes > 1:
        print("Ouça as opções em vozes/qwen/opcoes/ e escolha uma de cada personagem com, por exemplo:\n"
              "  python tools/audio.py escolher-voz emma 2")
    else:
        print("Ouça os arquivos de vozes/qwen/. Para trocar uma voz: python tools/audio.py vozes-qwen "
              "--voz emma --refazer. Para escolher entre várias: --opcoes 3.")
    return 0


def cmd_escolher_voz(raiz, args):
    """Copia uma das opções criadas por `vozes-qwen --opcoes N` para o lugar da voz oficial."""
    nomes = [v[0] for v in VOZES_QWEN.values()]
    if len(args.aulas) != 2 or args.aulas[0] not in nomes or not args.aulas[1].isdigit():
        raise SystemExit(f"Uso: python tools/audio.py escolher-voz <{'|'.join(nomes)}> <número da opção>")
    nome, k = args.aulas
    pasta = raiz / "vozes" / "qwen"
    origem = pasta / "opcoes" / f"{nome}-{k}.wav"
    if not origem.exists() or not origem.with_suffix(".txt").exists():
        raise SystemExit(f"Não achei a opção: {origem}")
    shutil.copyfile(origem, pasta / f"{nome}.wav")
    shutil.copyfile(origem.with_suffix(".txt"), pasta / f"{nome}.txt")
    print(f"A voz de {nome} agora é a opção {k}. As falas já geradas com a voz antiga serão refeitas.")
    return 0


# ------------------------------------------------------------ geração

def codigo_do_erro(e):
    for nome in ("status_code", "code"):
        valor = getattr(e, nome, None)
        if isinstance(valor, int):
            return valor
    m = re.search(r"\b(4\d\d|5\d\d)\b", str(e))
    return int(m.group(1)) if m else None


def gerar_trechos_gemini(motor, faltam, pasta, intervalo, maximo):
    """Gera os trechos que faltam. Devolve o motivo da parada, ou None se terminou."""
    feitos = 0
    for p in faltam:
        if maximo is not None and feitos >= maximo:
            return f"limite de {maximo} pedidos desta rodada"
        tentativas = 0
        while True:
            inicio = time.time()
            try:
                dados = motor.gerar(p)
                with wave.open(io.BytesIO(dados)) as w:
                    formato = (w.getframerate(), w.getnchannels(), w.getsampwidth())
                    segundos = w.getnframes() / w.getframerate()
                if formato != (TAXA, 1, 2):
                    return f"formato de áudio inesperado: {formato}"
                break
            except Exception as e:  # as bibliotecas têm várias classes de erro
                codigo = codigo_do_erro(e)
                texto = " ".join(str(e).split())[:600]
                tentativas += 1
                if codigo == 429:
                    diario = re.search(r"per ?day|daily|PerDay", texto, re.IGNORECASE)
                    if diario or tentativas >= 3:
                        return f"cota esgotada (erro 429): {texto}"
                    print(f"      limite por minuto (erro 429), esperando 65 s: {texto[:200]}", flush=True)
                    time.sleep(65)
                elif codigo in (500, 502, 503, 504) or codigo is None:
                    if tentativas >= 4:
                        return f"serviço sem resposta (erro {codigo}): {texto}"
                    print(f"      erro {codigo}, nova tentativa em 30 s: {texto[:200]}", flush=True)
                    time.sleep(30)
                else:
                    return f"erro {codigo}: {texto}"
        gravar_inteiro(pasta / f"{p.chave}.wav", dados)
        with io.open(pasta / "indice.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps({"chave": p.chave, "motor": motor.nome, "segundos": round(segundos, 2),
                                "turnos": p.turnos}, ensure_ascii=False) + "\n")
        feitos += 1
        # Curto demais indica fala cortada; longo demais, fala travada ou repetida.
        normal = p.caracteres / 26 <= segundos <= p.caracteres / 2 + 8
        alerta = "" if normal else "  <-- duração fora do esperado, conferir"
        print(f"  [{feitos}/{len(faltam)}] {p.rotulo}: {p.caracteres} caracteres -> "
              f"{segundos:.1f} s de áudio (levou {time.time() - inicio:.0f} s){alerta}", flush=True)
        time.sleep(max(0.0, intervalo - (time.time() - inicio)))
    return None


# ------------------------------------------------------------ montagem

def ler_wav(caminho):
    with wave.open(str(caminho)) as w:
        a = array.array("h")
        a.frombytes(w.readframes(w.getnframes()))
    return a


def aparar(a, limiar=250, antes=int(0.04 * TAXA), depois=int(0.08 * TAXA)):
    """Tira o silêncio do começo e do fim, deixando uma folga pequena."""
    n, i = len(a), 0
    while i < n and -limiar < a[i] < limiar:
        i += 1
    j = n - 1
    while j > i and -limiar < a[j] < limiar:
        j -= 1
    return a[max(0, i - antes):min(n, j + 1 + depois)]


def nivel_db(trechos):
    """Nível médio da fala, em dB, ignorando os silêncios."""
    quadro = TAXA // 20
    soma = cont = 0
    for a in trechos:
        for k in range(0, len(a) - quadro + 1, quadro):
            energia = sum(x * x for x in a[k:k + quadro])
            if energia > quadro * 150 * 150:
                soma += energia
                cont += quadro
    return 10 * math.log10(soma / cont / 32768 ** 2) if cont else None


def montar(tempo, pasta, destino, titulo, numero):
    """Junta os trechos, iguala o volume das vozes e exporta o MP3 final."""
    audios = {}
    for tipo, valor in tempo:
        if tipo == "voz" and valor.chave not in audios:
            audios[valor.chave] = aparar(ler_wav(pasta / f"{valor.chave}.wav"))

    # O volume é igualado por grupo de vozes: cada voz sozinha e cada dupla.
    grupos = {}
    for tipo, valor in tempo:
        if tipo == "voz":
            grupos.setdefault(tuple(sorted(valor.vozes)), {})[valor.chave] = audios[valor.chave]
    ganhos = {}
    for grupo, trechos in sorted(grupos.items()):
        trechos = [a for a in trechos.values() if len(a)]
        nivel = nivel_db(trechos)
        if nivel is None:
            ganhos[grupo] = 1.0
            continue
        pico = max(max(abs(min(a)), abs(max(a))) for a in trechos) or 1
        ganho = 10 ** (max(-9.0, min(9.0, ALVO_DB - nivel)) / 20)
        ganhos[grupo] = min(ganho, 30000 / pico)
        print(f"  volume {'+'.join(grupo)}: {nivel:.1f} dB, ajuste de {20 * math.log10(ganhos[grupo]):+.1f} dB")

    prontos, partes = {}, []
    for tipo, valor in tempo:
        if tipo == "silencio":
            partes.append(bytes(2 * int(valor * TAXA)))
            continue
        if valor.chave not in prontos:
            g = ganhos[tuple(sorted(valor.vozes))]
            prontos[valor.chave] = array.array("h", [int(x * g) for x in audios[valor.chave]]).tobytes()
        partes.append(prontos[valor.chave])

    destino.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        bruto = Path(tmp) / "aula.wav"
        with wave.open(str(bruto), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(TAXA)
            w.writeframes(b"".join(partes))
        filtro = "loudnorm=I=-19:TP=-1.5:LRA=11"
        medida = subprocess.run(
            ["ffmpeg", "-hide_banner", "-nostats", "-i", str(bruto),
             "-af", filtro + ":print_format=json", "-f", "null", "-"],
            capture_output=True, text=True, encoding="utf-8", errors="replace")
        m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", medida.stderr)
        if m:
            v = json.loads(m.group(0))
            filtro += (f":measured_I={v['input_i']}:measured_TP={v['input_tp']}"
                       f":measured_LRA={v['input_lra']}:measured_thresh={v['input_thresh']}"
                       f":offset={v['target_offset']}:linear=true")
        saida = subprocess.run(
            ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", str(bruto),
             "-af", filtro, "-ac", "1", "-ar", "44100", "-codec:a", "libmp3lame", "-b:a", "128k",
             "-metadata", f"title=Aula {numero:03d} — {titulo}",
             "-metadata", "album=Inglês Avançado para IT/OT",
             "-metadata", f"track={numero}", str(destino)],
            capture_output=True, text=True, encoding="utf-8", errors="replace")
        if saida.returncode != 0:
            raise SystemExit(f"O ffmpeg falhou: {saida.stderr[-600:]}")
    segundos = sum(len(p) for p in partes) / 2 / TAXA
    print(f"  pronto: {destino} ({segundos / 60:.1f} min, {destino.stat().st_size / 1e6:.1f} MB)")
    return segundos


# ------------------------------------------------------------ comandos

def modelo_de(args):
    return QWEN_BASE[args.modelo] if args.motor == "qwen" else None


def ler_numeros(itens):
    """Entende "3", "1-10" e "todas". Devolve a lista de aulas, em ordem e sem repetição."""
    numeros = set()
    for item in itens:
        item = item.lower()
        m = re.fullmatch(r"(\d+)-(\d+)", item)
        if item in ("todas", "tudo"):
            numeros |= set(range(1, TOTAL_AULAS + 1))
        elif m:
            numeros |= set(range(int(m.group(1)), int(m.group(2)) + 1))
        elif item.isdigit():
            numeros.add(int(item))
        else:
            raise SystemExit(f"Não entendi '{item}'. Use um número (3), um intervalo (1-10) ou a palavra todas.")
    fora = [n for n in numeros if not 1 <= n <= TOTAL_AULAS]
    if fora:
        raise SystemExit(f"Aula fora do curso: {sorted(fora)}. As aulas vão de 1 a {TOTAL_AULAS}.")
    return sorted(numeros)


def preparar(raiz, numero, args, usar_lexico=None):
    roteiro = caminho_roteiro(raiz, numero)
    if not roteiro.exists():
        raise SystemExit(f"Não achei o roteiro: {roteiro}")
    titulo, itens = ler_roteiro(roteiro)
    if usar_lexico is None:
        usar_lexico = not args.sem_lexico
    tempo = linha_do_tempo(itens, ler_lexico(raiz) if usar_lexico else [], args.motor, args.agrupar,
                           raiz, modelo_de(args))
    pasta = raiz / "audios" / "_cache"
    pasta.mkdir(parents=True, exist_ok=True)
    unicos = {}
    for tipo, valor in tempo:
        if tipo == "voz":
            unicos.setdefault(valor.chave, valor)
    faltam = [p for p in unicos.values() if not (pasta / f"{p.chave}.wav").exists()]
    return titulo, tempo, pasta, unicos, faltam


def receita_de(tempo):
    """Resumo de tudo o que define o MP3: as falas, as vozes, os silêncios e a montagem."""
    partes = [MONTAGEM, str(ALVO_DB)]
    partes += [v.chave if tipo == "voz" else f"{v:.2f}" for tipo, v in tempo]
    return hashlib.sha1("|".join(partes).encode("utf-8")).hexdigest()[:16]


def caminho_receita(raiz, numero):
    return raiz / "audios" / "_receitas" / f"aula-{numero:03d}.json"


def marca_do_trecho(arquivo):
    """Tamanho e data do arquivo: mudam quando a fala é gerada de novo."""
    s = arquivo.stat()
    return [s.st_size, s.st_mtime_ns]


_REPROVADAS = {}


def reprovadas(pasta):
    """Quantas vezes cada fala já foi reprovada na conferência (arquivos chave.reprovado-N.wav)."""
    if pasta not in _REPROVADAS:
        contagem = {}
        for nome in os.listdir(pasta) if pasta.exists() else []:
            if ".reprovado-" in nome:
                chave = nome.split(".")[0]
                contagem[chave] = contagem.get(chave, 0) + 1
        _REPROVADAS[pasta] = contagem
    return _REPROVADAS[pasta]


def mp3_em_dia(raiz, numero, tempo):
    """O MP3 existe e foi montado com este roteiro, estas vozes, este léxico e estas gravações?"""
    arquivo = caminho_receita(raiz, numero)
    if not caminho_audio(raiz, numero).exists() or not arquivo.exists():
        return False
    try:
        dados = json.loads(arquivo.read_text(encoding="utf-8"))
    except (ValueError, OSError):
        return False
    if dados.get("receita") != receita_de(tempo):
        return False
    pasta = raiz / "audios" / "_cache"
    for chave, marca in dados.get("trechos", {}).items():
        wav = pasta / f"{chave}.wav"
        if wav.exists():
            if marca_do_trecho(wav) != marca:
                return False        # a fala foi gerada de novo depois da montagem
        elif chave in reprovadas(pasta):
            return False            # a fala foi reprovada na conferência e ainda não foi refeita
    return True


def resumo(numero, titulo, tempo, unicos, faltam, args):
    silencio = sum(v for t, v in tempo if t == "silencio")
    caracteres = sum(p.caracteres for p in unicos.values())
    modo = f"modelo {args.modelo}, uma fala por pedido" if args.motor == "qwen" else f"agrupado por {args.agrupar}"
    print(f"Aula {numero:03d} — {titulo} (motor {args.motor}, {modo})")
    print(f"  pedidos de voz: {len(unicos)}, com {caracteres} caracteres; silêncios: {silencio:.0f} s")
    print(f"  pedidos que faltam: {len(faltam)} de {len(unicos)}")


def cmd_plano(raiz, args):
    for numero in ler_numeros(args.aulas):
        titulo, tempo, _, unicos, faltam = preparar(raiz, numero, args)
        resumo(numero, titulo, tempo, unicos, faltam, args)
    return 0


def cmd_gerar(raiz, args):
    numeros = ler_numeros(args.aulas)
    motor, prontas, paradas, puladas, inicio = None, [], [], [], time.time()
    for numero in numeros:
        if not caminho_roteiro(raiz, numero).exists():
            print(f"Aula {numero:03d}: sem roteiro, pulada.")
            puladas.append(numero)
            continue
        titulo, tempo, pasta, unicos, faltam = preparar(raiz, numero, args)
        if not args.refazer and not args.parcial and mp3_em_dia(raiz, numero, tempo):
            print(f"Aula {numero:03d} — {titulo}: o MP3 já está pronto e em dia.")
            prontas.append(numero)
            continue
        resumo(numero, titulo, tempo, unicos, faltam, args)
        motivo = None
        if faltam:
            if motor is None:
                motor = (MotorQwen(raiz, modelo_de(args), args.dispositivo, args.precisao) if args.motor == "qwen"
                         else MotorGemini(raiz))
            if args.motor == "qwen":
                motivo = gerar_trechos_qwen(motor, faltam, pasta, args.lote, args.max)
            else:
                motivo = gerar_trechos_gemini(motor, faltam, pasta, args.intervalo, args.max)
            faltam = [p for p in unicos.values() if not (pasta / f"{p.chave}.wav").exists()]
        destino = caminho_audio(raiz, numero)
        if not faltam:
            segundos = montar(tempo, pasta, destino, titulo, numero)
            arquivo = caminho_receita(raiz, numero)
            arquivo.parent.mkdir(parents=True, exist_ok=True)
            arquivo.write_text(json.dumps({
                "receita": receita_de(tempo), "motor": args.motor, "modelo": modelo_de(args) or MODELO,
                "pedidos": len(unicos), "segundos": round(segundos, 1),
                "gerado_em": datetime.datetime.now().isoformat(timespec="seconds"),
                "trechos": {k: marca_do_trecho(pasta / f"{k}.wav") for k in unicos}}, ensure_ascii=False),
                encoding="utf-8")
            prontas.append(numero)
            continue
        print(f"  parou: {motivo or 'limite de pedidos desta rodada'}")
        print(f"  faltam {len(faltam)} pedidos. Rode o mesmo comando de novo para continuar.")
        if args.parcial:
            corte = next(i for i, (t, v) in enumerate(tempo)
                         if t == "voz" and not (pasta / f"{v.chave}.wav").exists())
            if any(t == "voz" for t, _ in tempo[:corte]):
                montar(tempo[:corte], pasta, destino.with_name(destino.stem + "-parcial.mp3"), titulo, numero)
        paradas.append(numero)
        break   # cota esgotada, falta de memória ou limite pedido: não adianta seguir para a próxima aula
    if len(numeros) > 1:
        resto = [n for n in numeros if n not in prontas and n not in puladas]
        print(f"\nResumo: {len(prontas)} aula(s) com MP3 pronto, {len(resto)} por fazer"
              f"{', ' + str(len(puladas)) + ' sem roteiro' if puladas else ''}; "
              f"tempo desta rodada: {(time.time() - inicio) / 60:.0f} min.")
    if prontas:
        print("Depois de gerar, atualize a lista do site: python tools/curso.py indice")
    return 2 if paradas else 0


def cmd_situacao(raiz, args):
    """Mostra, aula por aula, o que já foi gerado."""
    numeros = ler_numeros(args.aulas or ["todas"])
    prontas = antigas = sem_roteiro = 0
    minutos = megas = 0.0
    linhas, por_gerar = [], set()
    for numero in numeros:
        if not caminho_roteiro(raiz, numero).exists():
            sem_roteiro += 1
            continue
        titulo, tempo, pasta, unicos, faltam = preparar(raiz, numero, args)
        mp3 = caminho_audio(raiz, numero)
        por_gerar.update(p.chave for p in faltam)
        if mp3_em_dia(raiz, numero, tempo):
            prontas += 1
            megas += mp3.stat().st_size / 1e6
            try:
                minutos += json.loads(caminho_receita(raiz, numero).read_text(encoding="utf-8")).get("segundos", 0) / 60
            except (ValueError, OSError):
                pass
            estado = "MP3 pronto"
        elif mp3.exists():
            antigas += 1
            estado = ("MP3 antigo: o roteiro, a voz, o léxico ou uma fala mudou depois "
                      f"({len(faltam)} fala(s) por gerar). Rode gerar de novo")
        elif faltam:
            estado = f"por gerar: faltam {len(faltam)} de {len(unicos)} falas"
        else:
            estado = "falas prontas, falta montar o MP3 (rode gerar)"
        linhas.append(f"  {numero:03d}  {estado}")
    if len(numeros) <= 20 or args.detalhe:
        print("\n".join(linhas))
    else:
        print("\n".join(l for l in linhas if "MP3 pronto" not in l and " de " not in l)
              or "  (use --detalhe para ver aula por aula)")
    total = len(numeros) - sem_roteiro
    print(f"Motor {args.motor}{', modelo ' + args.modelo if args.motor == 'qwen' else ''}: "
          f"{prontas} de {total} aulas com MP3 pronto ({minutos / 60:.1f} h de áudio, {megas / 1000:.2f} GB), "
          f"{antigas} com MP3 antigo, {total - prontas - antigas} por gerar. "
          f"Falas por gerar: {len(por_gerar)}.")
    return 0


def cmd_ambiente(raiz, args):
    """Confere se o computador tem tudo para gerar o áudio com o Qwen3-TTS."""
    falhas, avisos = [], []

    def linha(estado, texto):
        print(f"  [{estado}] {texto}")
        if estado == "falta":
            falhas.append(texto)
        elif estado == "aviso":
            avisos.append(texto)

    v = sys.version_info
    if (3, 10) <= (v.major, v.minor) <= (3, 13):
        linha("ok", f"Python {v.major}.{v.minor}.{v.micro}")
    else:
        linha("aviso", f"Python {v.major}.{v.minor}.{v.micro}: o Qwen3-TTS recomenda o 3.12 (use um ambiente à parte)")

    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        linha("falta", "ffmpeg não encontrado no PATH (instale com: winget install Gyan.FFmpeg)")
    else:
        r = subprocess.run([ffmpeg, "-hide_banner", "-encoders"], capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        if "libmp3lame" in r.stdout:
            linha("ok", f"ffmpeg com MP3 ({ffmpeg})")
        else:
            linha("falta", "este ffmpeg não tem o codificador de MP3 (libmp3lame); instale a versão completa")

    torch = None
    try:
        import torch
        if torch.cuda.is_available():
            livre, total = torch.cuda.mem_get_info()
            linha("ok", f"PyTorch {torch.__version__} com CUDA: {torch.cuda.get_device_name(0)}, "
                        f"{total / 2**30:.1f} GB de memória ({livre / 2**30:.1f} GB livres)")
            if total < 7.5 * 2**30:
                linha("aviso", "placa com menos de 8 GB: se faltar memória, use --modelo 0.6B e --lote 1")
        else:
            linha("falta", f"PyTorch {torch.__version__} sem CUDA: esta instalação não usa a placa NVIDIA. "
                           "Reinstale o PyTorch com CUDA (docs/AUDIO.md, seção 4)")
    except ImportError:
        linha("falta", "PyTorch não instalado (docs/AUDIO.md, seção 4)")

    for modulo, pacote in (("qwen_tts", "qwen-tts"), ("soundfile", "soundfile"), ("kokoro_onnx", "kokoro-onnx")):
        try:
            __import__(modulo)
            from importlib.metadata import version
            linha("ok", f"{pacote} {version(pacote)}")
        except ImportError as e:
            linha("falta", f"{pacote} não instalado ({e}). Rode: python -m pip install -r tools/requirements-audio.txt")
        except Exception as e:  # pacote instalado, mas quebrado
            linha("falta", f"{pacote} não carregou: {str(e)[:200]}")

    livre = shutil.disk_usage(raiz).free / 1e9
    linha("ok" if livre >= 25 else "aviso",
          f"{livre:.0f} GB livres no disco do projeto (os modelos, as falas e os MP3 do curso pedem cerca de 20 GB)")

    pasta = raiz / "vozes" / "qwen"
    for voz in COM_REFERENCIA:
        nome = VOZES_QWEN[voz][0]
        wav, txt = pasta / f"{nome}.wav", pasta / f"{nome}.txt"
        if wav.exists() and txt.exists() and txt.read_text(encoding="utf-8").strip():
            try:
                import soundfile
                info = soundfile.info(str(wav))
                linha("ok" if 3 <= info.duration <= 30 else "aviso",
                      f"voz de referência {nome}: {info.duration:.1f} s"
                      + ("" if 3 <= info.duration <= 30 else " (o ideal é de 5 a 15 segundos)"))
            except Exception:
                linha("ok", f"voz de referência {nome}: presente")
        else:
            linha("falta", f"voz de referência {nome}: falta vozes/qwen/{nome}.wav ou .txt "
                           "(rode: python tools/audio.py vozes-qwen)")

    roteiros = sum(1 for n in range(1, TOTAL_AULAS + 1) if caminho_roteiro(raiz, n).exists())
    linha("ok" if roteiros == TOTAL_AULAS else "aviso", f"{roteiros} de {TOTAL_AULAS} roteiros no projeto")
    lexico = ler_lexico(raiz)
    linha("ok" if lexico else "aviso", f"{len(lexico)} entradas no léxico de pronúncia (docs/AUDIO.md, seção 5)")

    so_vozes = falhas and all("voz de referência" in f for f in falhas)
    if not falhas:
        print("Tudo pronto. Comece por uma aula: python tools/audio.py gerar 1")
    elif so_vozes:
        print("Falta só criar as vozes: python tools/audio.py vozes-qwen")
    else:
        print(f"Faltam {len(falhas)} item(ns) marcados com [falta]. O passo a passo está em docs/AUDIO.md, seção 4.")
    return 0 if not falhas else 1


PEDIDO_TRANSCRICAO = (
    "Transcribe verbatim everything that is spoken in this recording, from the first second "
    "to the last, in the original languages (Brazilian Portuguese and English). Do not "
    "translate, do not correct, do not summarize and do not skip repeated parts. Write "
    "numbers and single letters as words, the way they are said. Output only the transcript, "
    "as plain text, with no speaker names, no timestamps and no comments."
)


def palavras(texto):
    texto = re.sub(r"<[^>]+>", " ", texto)
    return re.findall(r"[0-9a-zà-öø-ÿ]+", texto.lower())


NUMEROS_POR_EXTENSO = re.compile(
    r"\b(zero|nought|oh|point|and|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|"
    r"fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|"
    r"thousand|million|billion|cero|un[oa]?|um|uma|dos|dois|duas|tres|tr[eê]s|cuatro|quatro|cinco|seis|siete|sete|"
    r"ocho|oito|nueve|nove|diez|dez|once|onze|doce|doze|trece|treze|catorce|catorze|quatorze|quince|quinze|"
    r"diecis[eé]is|dezesseis|diecisiete|dezessete|dieciocho|dezoito|diecinueve|dezenove|veinte|vinte|veinti\w+|"
    r"treinta|trinta|cuarenta|quarenta|cincuenta|cinquenta|sesenta|sessenta|setenta|ochenta|oitenta|noventa|cien|"
    r"cem|cientos?|centos?|doscientos|duzentos|trescientos|trezentos|cuatrocientos|quatrocentos|quinientos|"
    r"quinhentos|seiscientos|seiscentos|setecientos|setecentos|ochocientos|oitocentos|novecientos|novecentos|mil|y|e)\b")


def so_letras(texto):
    """Tira acentos, pontuação e espaços, para comparar só os sons escritos."""
    texto = unicodedata.normalize("NFD", texto.lower())
    texto = "".join(ch for ch in texto if unicodedata.category(ch) != "Mn")
    return re.sub(r"[^a-z0-9]+", "", texto)


def semelhanca(esperado, ouvido):
    """De 0 a 1: quanto o que o modelo ouviu se parece com o texto da fala."""
    if re.search(r"\d", ouvido):
        # O modelo escreve "50" onde a fala diz "cincuenta": os números saem dos dois lados.
        ouvido = re.sub(r"\d+", " ", ouvido)
        esperado = NUMEROS_POR_EXTENSO.sub(" ", esperado.lower())
    a, b = so_letras(esperado), so_letras(ouvido)
    if not a or not b:
        return 1.0 if a == b else 0.0
    return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()


def carregar_ouvinte(nome, dispositivo):
    try:
        import torch
        from transformers import pipeline
    except ImportError as e:
        raise SystemExit(f"Falta o modelo de transcrição ({e}). Ele vem com o Qwen3-TTS: "
                         "python -m pip install -r tools/requirements-audio.txt")
    if dispositivo == "auto":
        dispositivo = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"  carregando {OUVINTES[nome]} em {dispositivo} (na primeira vez, o modelo é baixado)...", flush=True)
    return pipeline("automatic-speech-recognition", model=OUVINTES[nome],
                    device="cuda:0" if dispositivo == "cuda" else "cpu",
                    dtype=torch.float16 if dispositivo == "cuda" else torch.float32)


def ouvir(ouvinte, arquivos, idioma, lote):
    """Transcreve um grupo de falas do mesmo idioma."""
    import numpy
    entradas = []
    for arquivo in arquivos:
        with wave.open(str(arquivo)) as w:
            onda = numpy.frombuffer(w.readframes(w.getnframes()), dtype=numpy.int16).astype(numpy.float32) / 32768
            entradas.append({"raw": onda, "sampling_rate": w.getframerate()})
    saidas = ouvinte(entradas, batch_size=lote, return_timestamps=True,
                     generate_kwargs={"language": idioma, "task": "transcribe"})
    return [s["text"].strip() for s in saidas]


def cmd_conferir_local(raiz, args):
    """Um modelo de transcrição ouve cada fala gerada; as que não batem com o roteiro são apontadas."""
    ouvinte, total_apontadas, total_descartadas = None, 0, 0
    for numero in ler_numeros(args.aulas):
        if not caminho_roteiro(raiz, numero).exists():
            continue
        titulo, tempo, pasta, unicos, faltam = preparar(raiz, numero, args)
        escrito = textos_do_roteiro(raiz, numero, args, tempo)
        registro = pasta / "conferencia.jsonl"
        ja = {}
        if registro.exists():
            for linha in io.open(registro, encoding="utf-8"):
                try:
                    r = json.loads(linha)
                    ja[(r["chave"], tuple(r["marca"]), r["ouvinte"])] = r
                except (ValueError, KeyError):
                    continue
        prontos = [p for p in unicos.values() if (pasta / f"{p.chave}.wav").exists()]
        if not prontos:
            print(f"Aula {numero:03d} — {titulo}: nenhuma fala gerada ainda.")
            continue
        resultados, por_idioma = {}, {}
        for p in prontos:
            marca = marca_do_trecho(pasta / f"{p.chave}.wav")
            feito = ja.get((p.chave, tuple(marca), args.ouvinte))
            if feito:
                resultados[p.chave] = feito
            else:
                por_idioma.setdefault(VOZES_QWEN[p.turnos[0][0]][1], []).append((p, marca))
        for idioma, grupo in por_idioma.items():
            if ouvinte is None:
                ouvinte = carregar_ouvinte(args.ouvinte, args.dispositivo)
            for i in range(0, len(grupo), 32):
                parte = grupo[i:i + 32]
                textos = ouvir(ouvinte, [pasta / f"{p.chave}.wav" for p, _ in parte], idioma, args.lote)
                with io.open(registro, "a", encoding="utf-8") as f:
                    for (p, marca), ouvido in zip(parte, textos):
                        nota = max(semelhanca(escrito[p.chave], ouvido), semelhanca(p.turnos[0][2], ouvido))
                        r = {"chave": p.chave, "marca": marca, "ouvinte": args.ouvinte, "nota": round(nota, 3),
                             "voz": p.turnos[0][0], "roteiro": escrito[p.chave], "ouvido": ouvido}
                        resultados[p.chave] = r
                        f.write(json.dumps(r, ensure_ascii=False) + "\n")
        apontadas = []
        for p in prontos:
            r = resultados[p.chave]
            minima = NOTA_MINIMA_CURTA if len(so_letras(r["roteiro"])) <= 12 else NOTA_MINIMA
            if r["nota"] < minima:
                apontadas.append(r)
        apontadas.sort(key=lambda r: r["nota"])
        media = sum(resultados[p.chave]["nota"] for p in prontos) / len(prontos)
        print(f"Aula {numero:03d} — {titulo}: {len(prontos)} falas ouvidas"
              f"{' (faltam ' + str(len(faltam)) + ' por gerar)' if faltam else ''}, "
              f"semelhança média {media:.0%}, {len(apontadas)} para conferir")
        relatorio = []
        for r in apontadas:
            vezes = reprovadas(pasta).get(r["chave"], 0)
            relatorio.append(f"  {r['nota']:.0%}  {r['voz']}  {pasta.name}/{r['chave']}.wav"
                             f"{'  (já refeita ' + str(vezes) + ' vez(es))' if vezes else ''}\n"
                             f"        roteiro: {r['roteiro']}\n        ouvido:  {r['ouvido']}")
        if relatorio:
            print("\n".join(relatorio))
        (pasta / f"aula-{numero:03d}-conferencia.txt").write_text(
            f"Aula {numero:03d} — {titulo}\n{len(prontos)} falas ouvidas, semelhança média {media:.0%}, "
            f"{len(apontadas)} para conferir\n" + "\n".join(relatorio) + "\n", encoding="utf-8")
        total_apontadas += len(apontadas)
        if args.descartar:
            for r in apontadas:
                vezes = reprovadas(pasta).get(r["chave"], 0)
                if vezes >= REPROVACOES_MAXIMAS or r["voz"] == "NARRADOR":     # o Kokoro sairia igual
                    continue     # o modelo de transcrição pode estar errado: fica para o ouvido
                reprovar(pasta, r["chave"])
                total_descartadas += 1
    if args.descartar and total_descartadas:
        print(f"\n{total_descartadas} fala(s) descartada(s). Rode `gerar` de novo nas mesmas aulas para refazê-las "
              "e remontar o MP3, e depois `conferir` outra vez.")
    elif total_apontadas:
        print(f"\n{total_apontadas} fala(s) para conferir. Ouça os arquivos apontados, ou rode de novo com "
              "--descartar para que o próximo `gerar` refaça essas falas.")
    return 0


def textos_do_roteiro(raiz, numero, args, tempo):
    """Para cada fala da aula, o texto como está no roteiro, antes do léxico."""
    _, original, _, _, _ = preparar(raiz, numero, args, usar_lexico=False)
    escrito = {}
    for (tipo, p), (_, o) in zip(tempo, original):
        if tipo == "voz":
            escrito.setdefault(p.chave, o.turnos[0][2])
    return escrito


def reprovar(pasta, chave):
    """Tira uma fala da fila: o próximo `gerar` faz outra. A gravação antiga fica guardada."""
    vezes = reprovadas(pasta).get(chave, 0)
    (pasta / f"{chave}.wav").rename(pasta / f"{chave}.reprovado-{vezes + 1}.wav")
    reprovadas(pasta)[chave] = vezes + 1


def cmd_descartar(raiz, args):
    """Descarta, por decisão de quem ouviu, as falas de uma aula que contêm um trecho de texto."""
    if len(args.aulas) < 2 or not args.aulas[0].isdigit():
        raise SystemExit('Uso: python tools/audio.py descartar <aula> "<parte do texto da fala>"')
    numero, trecho = int(args.aulas[0]), " ".join(args.aulas[1:]).strip().lower()
    titulo, tempo, pasta, unicos, _ = preparar(raiz, numero, args)
    escrito = textos_do_roteiro(raiz, numero, args, tempo)
    achadas = [p for p in unicos.values()
               if trecho in escrito[p.chave].lower() and (pasta / f"{p.chave}.wav").exists()]
    if not achadas:
        print(f"Nenhuma fala gerada da Aula {numero:03d} contém: {trecho}")
        return 1
    for p in achadas:
        reprovar(pasta, p.chave)
        voz, lento = p.turnos[0][0], p.turnos[0][1]
        print(f"  descartada: {voz}{' (lenta)' if lento else ''}: {escrito[p.chave]}")
    print(f"{len(achadas)} fala(s) descartada(s). Para refazer: python tools/audio.py gerar {numero}")
    return 0


def cmd_conferir(raiz, args):
    """Confere o áudio. Com o motor qwen, fala por fala, no próprio computador; com o gemini, o MP3 inteiro."""
    if args.motor == "qwen":
        return cmd_conferir_local(raiz, args)
    numero = ler_numeros(args.aulas)[0]
    titulo, tempo, pasta, _, _ = preparar(raiz, numero, args, usar_lexico=False)
    mp3 = caminho_audio(raiz, numero)
    if not mp3.exists():
        raise SystemExit(f"Não achei o áudio: {mp3}")
    from google.genai import types
    cliente = criar_cliente(raiz)
    resposta = com_prazo(lambda: cliente.models.generate_content(
        model=MODELO_OUVINTE,
        contents=[types.Part.from_bytes(data=mp3.read_bytes(), mime_type="audio/mpeg"),
                  PEDIDO_TRANSCRICAO]), 900)
    transcricao = resposta.text or ""
    (pasta / f"aula-{numero:03d}-transcricao.txt").write_text(transcricao, encoding="utf-8")
    esperado = palavras(" ".join(t[2] for tipo, p in tempo if tipo == "voz" for t in p.turnos))
    ouvido = palavras(transcricao)
    comparador = difflib.SequenceMatcher(None, esperado, ouvido, autojunk=False)
    print(f"Aula {numero:03d} — {titulo}")
    print(f"  palavras no roteiro: {len(esperado)}, na transcrição: {len(ouvido)}, "
          f"semelhança: {comparador.ratio():.1%}")
    diferencas = 0
    for tipo, a1, a2, b1, b2 in comparador.get_opcodes():
        if tipo == "equal":
            continue
        diferencas += 1
        antes = " ".join(esperado[max(0, a1 - 4):a1])
        print(f"  ...{antes} | roteiro: [{' '.join(esperado[a1:a2])}] "
              f"| ouvido: [{' '.join(ouvido[b1:b2])}]")
    print(f"  trechos diferentes: {diferencas}")
    return 0


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Gera o áudio das aulas a partir dos roteiros.",
                                epilog="Passo a passo completo em docs/AUDIO.md.")
    p.add_argument("comando", choices=["ambiente", "vozes-qwen", "escolher-voz", "gerar", "situacao",
                                       "plano", "conferir", "descartar"])
    p.add_argument("aulas", nargs="*", help="aulas: um número (3), um intervalo (1-10) ou a palavra todas")
    p.add_argument("--raiz", type=Path, default=RAIZ_PADRAO)
    p.add_argument("--motor", choices=["qwen", "gemini"], default="qwen")
    p.add_argument("--modelo", choices=sorted(QWEN_BASE), default="1.7B",
                   help="qwen: tamanho do modelo; o 0.6B pede menos memória da placa")
    p.add_argument("--lote", type=int, default=4, help="qwen: quantas falas gerar de cada vez (padrão 4)")
    p.add_argument("--dispositivo", choices=["auto", "cuda", "cpu"], default="auto",
                   help="qwen: onde o modelo roda; cpu serve só para um teste curto")
    p.add_argument("--precisao", choices=["auto", "bfloat16", "float16", "float32"], default="auto",
                   help="qwen: números usados na placa; auto escolhe pela geração da placa")
    p.add_argument("--opcoes", type=int, default=1, help="vozes-qwen: cria N opções de cada voz para escolher")
    p.add_argument("--voz", choices=[v[0] for v in VOZES_QWEN.values()],
                   help="vozes-qwen: cria só a voz deste personagem")
    p.add_argument("--refazer", action="store_true",
                   help="gerar: monta o MP3 de novo; vozes-qwen: recria as vozes que já existem")
    p.add_argument("--detalhe", action="store_true", help="situacao: mostra todas as aulas")
    p.add_argument("--ouvinte", choices=sorted(OUVINTES), default="turbo",
                   help="conferir: modelo que transcreve as falas (small e base são menores e erram mais)")
    p.add_argument("--descartar", action="store_true",
                   help="conferir: descarta as falas apontadas, para o próximo gerar refazê-las")
    p.add_argument("--agrupar", choices=["pausa", "voz"], default="pausa",
                   help="gemini: um pedido por trecho entre pausas (padrão) ou um por voz")
    p.add_argument("--max", type=int, default=None, help="máximo de pedidos de voz por aula nesta rodada")
    p.add_argument("--intervalo", type=float, default=7.0, help="gemini: segundos entre dois pedidos")
    p.add_argument("--parcial", action="store_true", help="monta um MP3 com o que já existe")
    p.add_argument("--sem-lexico", action="store_true", help="não troca as siglas pela forma falada")
    args = p.parse_args()
    args.lote = max(1, args.lote)
    raiz = args.raiz.resolve()
    if args.comando == "ambiente":
        return cmd_ambiente(raiz, args)
    if args.comando == "vozes-qwen":
        return cmd_vozes_qwen(raiz, args)
    if args.comando == "escolher-voz":
        return cmd_escolher_voz(raiz, args)
    if args.comando == "situacao":
        return cmd_situacao(raiz, args)
    if args.comando == "descartar":
        return cmd_descartar(raiz, args)
    if not args.aulas:
        p.error("faltam as aulas: um número (3), um intervalo (1-10) ou a palavra todas")
    try:
        return {"plano": cmd_plano, "gerar": cmd_gerar, "conferir": cmd_conferir}[args.comando](raiz, args)
    except KeyboardInterrupt:
        print("\nInterrompido. O que já foi gerado está guardado: rode o mesmo comando para continuar.")
        return 130


if __name__ == "__main__":
    sys.exit(main())
