#!/usr/bin/env python3
"""Ferramentas do curso de inglês avançado em áudio (somente biblioteca padrão).

    python tools/curso.py validar [N ...]   confere os roteiros e os apoios
    python tools/curso.py indice            gera o aulas.json, que o site lê
    python tools/curso.py envio             junta os MP3 prontos em audios/_envio/
    python tools/curso.py online            confere os áudios já publicados

--raiz <pasta> usa outra raiz de projeto (usado nos testes). Sem ele, a raiz é
a pasta pai da pasta onde está este script.
"""
import argparse
import json
import re
import shutil
import sys
import unicodedata
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

RAIZ_PADRAO = Path(__file__).resolve().parent.parent
TOTAL_AULAS = 100
TOTAL_MODULOS = 10
INTERVALOS_FASE = {1: (1, 30), 2: (31, 70), 3: (71, 100)}

PALAVRA = re.compile(r"[0-9A-Za-zÀ-ÖØ-öø-ÿ]+(?:[-'][0-9A-Za-zÀ-ÖØ-öø-ÿ]+)*")
SEPARADOR = re.compile(r"\|?\s*:?-{3,}:?\s*(?:\|\s*:?-{3,}:?\s*)*\|?")

RE_TITULO = re.compile(r"^# Aula (\d{3}) — (.+)$")
RE_BLOCO = re.compile(r"^## Bloco (\d+) — (.+)$")
RE_PAUSA = re.compile(r"^\[PAUSA (\d+)s\]$")
RE_FALA = re.compile(
    r"^\[(NARRADOR\|pt-BR|EMMA\|en-US|MARK\|en-US|OLIVER\|en-GB)\] (\[LENTO\] )?(.*)$"
)
RE_ITEM = re.compile(r"^(\d+)\.\s")

RE_FASE = re.compile(r"^# .*?FASE (\d+): .*?\((.+?)\).*?\(Aulas (\d+)–(\d+)\)")
RE_MODULO = re.compile(r"^### Módulo (\d+): (.+) \(Aulas (\d+)–(\d+)\)$")
RE_AULA = re.compile(r"^\d+\.\s+\*\*Aula (\d+):\*\*\s*(.*)$")

FASES_NOME = {
    1: "Precisão & Fluência",
    2: "Engenharia IT/OT & Cibersegurança",
    3: "IA, Liderança & Boardroom",
}
BLOCOS = ["Conceito do dia", "Exemplos e contraste", "Diálogo", "Treino ativo", "Desafio rápido"]
CABECALHOS_ROTEIRO = [f"## Bloco {i} — {nome}" for i, nome in enumerate(BLOCOS, 1)]
CABECALHOS_APOIO = [
    "## 📌 Resumo da regra",
    "## 🇺🇸 vs. 🇬🇧 Tabela rápida",
    "## 💬 5 frases de ouro",
    "## ⚠️ Alerta de portunglês",
    "## ✍️ Mini-treino",
]
CARACTERES_PROIBIDOS = set("*_`#|[]()")


# ---------------------------------------------------------------- caminhos

def fase_de(n):
    return 1 if n <= 30 else (2 if n <= 70 else 3)


def modulo_de(n):
    return (n - 1) // 10 + 1


def caminho_roteiro(raiz, n):
    return raiz / "roteiros" / f"modulo-{modulo_de(n):02d}" / f"aula-{n:03d}-roteiro.md"


def caminho_apoio(raiz, n):
    return raiz / "apoio" / f"modulo-{modulo_de(n):02d}" / f"aula-{n:03d}-apoio.md"


def caminho_audio(raiz, n):
    return raiz / "audios" / f"modulo-{modulo_de(n):02d}" / f"aula-{n:03d}.mp3"


def ler_linhas(caminho):
    with open(caminho, encoding="utf-8") as f:
        texto = f.read()
    if texto.startswith("\ufeff"):
        texto = texto[1:]
    return [unicodedata.normalize("NFC", linha) for linha in texto.split("\n")]


def erro(probs, origem, linha, msg):
    probs.append(("ERRO", origem, linha, msg))


def aviso(probs, origem, linha, msg):
    probs.append(("AVISO", origem, linha, msg))


def tem_emoji(texto):
    return any(ord(c) >= 0x1F000 or 0x2600 <= ord(c) <= 0x27BF for c in texto)


# ---------------------------------------------------------------- roteiro

def analisar_roteiro(n, linhas, probs):
    """Lê um roteiro, acrescenta erros/avisos em probs e devolve as estatísticas."""
    falas, pausas, cabecalhos, titulos = [], [], [], []
    primeira = None
    bloco = 0

    for i, bruta in enumerate(linhas, 1):
        l = bruta.strip()
        if not l:
            continue
        if primeira is None:
            primeira = i
        if l.startswith("# "):
            titulos.append((i, l))
            continue
        if l.startswith("## "):
            cabecalhos.append((i, l))
            m = RE_BLOCO.match(l)
            if m:
                bloco = int(m.group(1))
            continue
        m = RE_PAUSA.match(l)
        if m:
            pausas.append({"linha": i, "bloco": bloco, "seg": int(m.group(1))})
            continue
        m = RE_FALA.match(l)
        texto = (m.group(3) or "").strip() if m else ""
        if not m or not texto:
            erro(probs, "roteiro", i, f'linha inválida (não é título, bloco, pausa nem fala): "{l[:60]}"')
            continue

        voz, _, lang = m.group(1).partition("|")
        lento = m.group(2) is not None
        palavras = len(PALAVRA.findall(texto))
        falas.append({"linha": i, "voz": voz, "lang": lang, "lento": lento, "palavras": palavras})

        sujos = sorted({c for c in texto if c in CARACTERES_PROIBIDOS})
        if sujos:
            erro(probs, "roteiro", i, f"caractere não permitido na fala: {' '.join(sujos)}")
        if tem_emoji(texto):
            erro(probs, "roteiro", i, "emoji na fala")
        if palavras > 45:
            aviso(probs, "roteiro", i, f"fala com {palavras} palavras (máximo 45)")
        if re.search(r"[0-9]", texto):
            aviso(probs, "roteiro", i, "número em algarismo; escreva por extenso")

    # Regra 1: título
    if not titulos:
        erro(probs, "roteiro", None, "falta o título `# Aula NNN — título`")
    else:
        for i, _ in titulos[1:]:
            erro(probs, "roteiro", i, "título repetido (só pode haver um)")
        i, l = titulos[0]
        m = RE_TITULO.match(l)
        if not m:
            erro(probs, "roteiro", i, "título fora do formato `# Aula NNN — título`")
        elif int(m.group(1)) != n:
            erro(probs, "roteiro", i, f"título diz Aula {m.group(1)}, mas o arquivo é a Aula {n:03d}")
        if i != primeira:
            erro(probs, "roteiro", i, "o título precisa ser a primeira linha não vazia")

    # Regra 2: cabeçalhos de bloco
    for i, l in cabecalhos:
        if l not in CABECALHOS_ROTEIRO:
            erro(probs, "roteiro", i, f'cabeçalho de bloco não permitido: "{l[:60]}"')
    ordem = [l for _, l in cabecalhos if l in CABECALHOS_ROTEIRO]
    if ordem != CABECALHOS_ROTEIRO:
        erro(probs, "roteiro", None, "os 5 blocos devem aparecer uma vez cada, nesta ordem")

    # Estatísticas
    narrador = sum(f["palavras"] for f in falas if f["voz"] == "NARRADOR")
    en_normal = sum(f["palavras"] for f in falas if f["lang"].startswith("en") and not f["lento"])
    en_lento = sum(f["palavras"] for f in falas if f["lang"].startswith("en") and f["lento"])
    ingles = en_normal + en_lento
    total = sum(f["palavras"] for f in falas)
    seg_pausas = sum(p["seg"] for p in pausas)
    seg = narrador / 145 * 60 + en_normal / 150 * 60 + en_lento / 100 * 60 + seg_pausas + 0.5 * len(falas)
    minutos = seg / 60

    # Regra 5: duração
    if not 15 <= minutos <= 25:
        erro(probs, "roteiro", None, f"duração estimada {minutos:.2f} min; deve ficar entre 15 e 25")

    # Regra 6: pausas por bloco
    for bloco_n, minimo in ((4, 6), (5, 3)):
        qtd = sum(1 for p in pausas if p["bloco"] == bloco_n)
        if qtd < minimo:
            erro(probs, "roteiro", None, f"Bloco {bloco_n} tem {qtd} pausas; mínimo {minimo}")

    # Aviso 7: total de palavras (todo o curso é avançado: 2000–3000)
    lo, hi = 2000, 3000
    if not lo <= total <= hi:
        aviso(probs, "roteiro", None, f"{total} palavras no roteiro; o curso pede {lo}–{hi}")

    # Aviso 10: narrador até 10%
    if total and narrador > 0.10 * total:
        aviso(probs, "roteiro", None,
              f"narrador fala {narrador} de {total} palavras ({narrador / total:.0%}); o curso pede até 10%")

    # Aviso 11: Oliver (en-GB)
    if not any(f["voz"] == "OLIVER" for f in falas):
        aviso(probs, "roteiro", None, "a voz OLIVER|en-GB não aparece nesta aula")

    return {
        "total": total,
        "narrador": narrador,
        "ingles": ingles,
        "pausas": len(pausas),
        "seg": seg,
        "minutos": minutos,
        "minutos_arred": round(minutos),
    }


# ---------------------------------------------------------------- apoio

def analisar_apoio(n, linhas, probs):
    """Lê um apoio (cheat sheet), acrescenta erros em probs e devolve o total de palavras."""
    total = 0
    cabecalhos = []
    secoes = {}
    linha_cab = {}
    atual = None
    primeira = None

    for i, bruta in enumerate(linhas, 1):
        l = bruta.strip()
        if l and primeira is None:
            primeira = (i, l)
        if not SEPARADOR.fullmatch(l):
            total += len(PALAVRA.findall(l))
        if l.startswith("## "):
            cabecalhos.append((i, l))
            linha_cab.setdefault(l, i)
            secoes.setdefault(l, [])
            atual = l
            continue
        if atual is not None:
            secoes[atual].append((i, l))

    # Regra A: primeira linha
    if primeira is None:
        erro(probs, "apoio", None, "arquivo vazio")
    else:
        i, l = primeira
        m = RE_TITULO.match(l)
        if not m or int(m.group(1)) != n:
            erro(probs, "apoio", i, "a primeira linha deve ser `# Aula NNN — título` com o número desta aula")

    # Regra C: limite de palavras
    if total > 350:
        erro(probs, "apoio", None, f"{total} palavras no apoio (máximo 350)")

    # Regra B: cinco seções, nesta ordem
    for i, l in cabecalhos:
        if l not in CABECALHOS_APOIO:
            erro(probs, "apoio", i, f'seção não permitida: "{l[:60]}"')
    if [l for _, l in cabecalhos if l in CABECALHOS_APOIO] != CABECALHOS_APOIO:
        erro(probs, "apoio", None, "as 5 seções devem aparecer uma vez cada, nesta ordem")

    def secao(titulo):
        if titulo not in secoes:
            erro(probs, "apoio", None, f'seção "{titulo[3:]}" ausente')
            return None
        return secoes[titulo]

    # Regra D: tabela rápida
    s = secao(CABECALHOS_APOIO[1])
    if s is not None:
        tabela = []
        for i, l in s:
            if l.startswith("|"):
                if tabela and i != tabela[-1][0] + 1:
                    break
                tabela.append((i, l))
            elif tabela:
                break
        cab_linha = linha_cab.get(CABECALHOS_APOIO[1])
        if not tabela:
            erro(probs, "apoio", cab_linha, "a seção Tabela rápida não tem tabela em pipe (linhas com |)")
        else:
            i0, cabecalho = tabela[0]
            if not ("EUA" in cabecalho and "Reino Unido" in cabecalho):
                erro(probs, "apoio", i0, "o cabeçalho da tabela precisa citar EUA e Reino Unido")
            if len(tabela) < 2 or not SEPARADOR.fullmatch(tabela[1][1]):
                erro(probs, "apoio", tabela[1][0] if len(tabela) > 1 else i0,
                     "tabela sem linha separadora (| :--- | :--- |)")
            dados = [r for r in tabela[1:] if not SEPARADOR.fullmatch(r[1])]
            if len(dados) > 7:
                erro(probs, "apoio", i0, f"tabela com {len(dados)} linhas de dados (máximo 7)")

    # Regra E: 5 frases de ouro
    s = secao(CABECALHOS_APOIO[2])
    if s is not None:
        nums = []
        for _, l in s:
            m = RE_ITEM.match(l)
            if m:
                nums.append(int(m.group(1)))
        if nums != [1, 2, 3, 4, 5]:
            erro(probs, "apoio", linha_cab.get(CABECALHOS_APOIO[2]),
                 f"'5 frases de ouro' precisa de 5 itens numerados de 1 a 5 (encontrados: {len(nums)})")

    # Regra E: mini-treino
    s = secao(CABECALHOS_APOIO[4])
    if s is not None:
        nums = []
        for _, l in s:
            m = RE_ITEM.match(l)
            if m:
                nums.append(int(m.group(1)))
        if nums != [1, 2, 3]:
            erro(probs, "apoio", linha_cab.get(CABECALHOS_APOIO[4]),
                 f"'Mini-treino' precisa de 3 itens numerados de 1 a 3 (encontrados: {len(nums)})")
        if not any(l.startswith("**Gabarito:**") for _, l in s):
            erro(probs, "apoio", linha_cab.get(CABECALHOS_APOIO[4]), "falta a linha **Gabarito:** no mini-treino")

    # Regra F: alerta de portunglês
    s = secao(CABECALHOS_APOIO[3])
    if s is not None:
        itens = [l for _, l in s if l.startswith("- ")]
        if not 1 <= len(itens) <= 2:
            erro(probs, "apoio", linha_cab.get(CABECALHOS_APOIO[3]),
                 f"alerta de portunglês com {len(itens)} itens (esperado 1 ou 2)")

    return total


# ---------------------------------------------------------------- comandos

def validar_aula(raiz, n):
    cr, ca = caminho_roteiro(raiz, n), caminho_apoio(raiz, n)
    tem_r, tem_a = cr.is_file(), ca.is_file()
    probs = []
    est = None
    palavras_apoio = None
    if not tem_r and not tem_a:
        erro(probs, "geral", None, "nenhum arquivo (nem roteiro, nem apoio)")
    if tem_r:
        try:
            est = analisar_roteiro(n, ler_linhas(cr), probs)
        except (OSError, UnicodeDecodeError) as e:
            erro(probs, "roteiro", None, f"não consegui ler o arquivo: {e}")
    if tem_a:
        try:
            palavras_apoio = analisar_apoio(n, ler_linhas(ca), probs)
        except (OSError, UnicodeDecodeError) as e:
            erro(probs, "apoio", None, f"não consegui ler o arquivo: {e}")
    if tem_r and not tem_a:
        erro(probs, "apoio", None, "arquivo ausente (existe roteiro)")
    if tem_a and not tem_r:
        erro(probs, "roteiro", None, "arquivo ausente (existe apoio)")
    return tem_r, est, tem_a, palavras_apoio, probs


def cmd_validar(raiz, numeros):
    if numeros:
        try:
            alvo = sorted({int(x) for x in numeros})
        except ValueError:
            print(f"Número de aula inválido: {' '.join(numeros)}")
            return 1
        for n in alvo:
            if not 1 <= n <= TOTAL_AULAS:
                print(f"Aula fora de 1 a {TOTAL_AULAS}: {n}")
                return 1
    else:
        alvo = [n for n in range(1, TOTAL_AULAS + 1)
                if caminho_roteiro(raiz, n).is_file() or caminho_apoio(raiz, n).is_file()]
        if not alvo:
            print("Nenhuma aula encontrada (não há roteiros nem apoios).")
            return 0

    total_erros = total_avisos = 0
    for n in alvo:
        tem_r, est, tem_a, pap, probs = validar_aula(raiz, n)
        if est:
            resumo = (f"Aula {n:03d} | {est['total']} palavras | narrador {est['narrador']} | "
                      f"inglês {est['ingles']} | pausas {est['pausas']} | ~{est['minutos_arred']} min")
        elif tem_r:
            resumo = f"Aula {n:03d} | roteiro ilegível"
        else:
            resumo = f"Aula {n:03d} | sem roteiro"
        if pap is not None:
            resumo += f" | apoio {pap} palavras"
        print(resumo)
        if not probs:
            print("  sem erros nem avisos")
        for nivel, origem, linha, msg in probs:
            lugar = f" linha {linha}:" if linha else ""
            print(f"  {nivel:<5} [{origem}]{lugar} {msg}")
        total_erros += sum(1 for p in probs if p[0] == "ERRO")
        total_avisos += sum(1 for p in probs if p[0] == "AVISO")

    print(f"\n{len(alvo)} aula(s) validada(s): {total_erros} erro(s), {total_avisos} aviso(s).")
    return 1 if total_erros else 0


# ---------------------------------------------------------------- hospedagem dos áudios

def ler_config(raiz):
    try:
        return json.loads((raiz / "config.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def audio_remoto(config):
    return str(config.get("audioBase", "")).startswith(("http://", "https://"))


def endereco_audio(config, n):
    nome = f"aula-{n:03d}.mp3"
    if config.get("audioPastas") is not False:
        nome = f"modulo-{modulo_de(n):02d}/{nome}"
    return str(config.get("audioBase", "audios/")) + nome


def tamanho_online(endereco, prazo=30):
    pedido = urllib.request.Request(endereco, headers={"Range": "bytes=0-0", "User-Agent": "curso-audio/1.0"})
    try:
        with urllib.request.urlopen(pedido, timeout=prazo) as r:
            m = re.search(r"/(\d+)$", r.headers.get("Content-Range", ""))
            return int(m.group(1)) if m else (int(r.headers.get("Content-Length") or 0) or None)
    except urllib.error.HTTPError as e:
        if e.code in (401, 403, 404, 410):
            return None
        raise


def consultar_online(config, numeros):
    numeros = list(numeros)
    with ThreadPoolExecutor(max_workers=6) as grupo:
        tamanhos = list(grupo.map(lambda n: tamanho_online(endereco_audio(config, n)), numeros))
    return dict(zip(numeros, tamanhos))


def cmd_envio(raiz):
    destino = raiz / "audios" / "_envio"
    destino.mkdir(parents=True, exist_ok=True)
    copiados = iguais = 0
    total = 0
    for n in range(1, TOTAL_AULAS + 1):
        origem = caminho_audio(raiz, n)
        if not origem.is_file():
            continue
        copia = destino / origem.name
        total += origem.stat().st_size
        if copia.exists() and copia.stat().st_size == origem.stat().st_size \
                and copia.stat().st_mtime >= origem.stat().st_mtime:
            iguais += 1
            continue
        shutil.copy2(origem, copia)
        copiados += 1
    sobras = sorted(p.name for p in destino.glob("*.mp3")
                    if not caminho_audio(raiz, int(p.stem[-3:])).is_file()) if destino.exists() else []
    print(f"Pasta de envio: {destino}")
    print(f"  {copiados + iguais} aula(s), {total / 1e9:.2f} GB ({copiados} copiada(s) agora, {iguais} já estavam lá)")
    if sobras:
        print(f"  atenção: há arquivo(s) na pasta de envio sem MP3 de origem: {', '.join(sobras)}")
    print("Suba os arquivos desta pasta para a hospedagem (docs/AUDIO.md).")
    return 0


def cmd_online(raiz):
    config = ler_config(raiz)
    if not audio_remoto(config):
        print("O config.json aponta para a pasta audios/ do próprio site. "
              "Não há hospedagem de fora para conferir (docs/AUDIO.md).")
        return 0
    print(f"Hospedagem: {config['audioBase']}")
    try:
        remotos = consultar_online(config, range(1, TOTAL_AULAS + 1))
    except (urllib.error.URLError, OSError) as e:
        print(f"Não consegui falar com a hospedagem: {e}")
        return 1
    certos = falta_subir = diferentes = so_online = 0
    for n in range(1, TOTAL_AULAS + 1):
        local = caminho_audio(raiz, n)
        aqui = local.stat().st_size if local.is_file() else None
        la = remotos[n]
        if aqui and la == aqui:
            certos += 1
        elif aqui and la is None:
            falta_subir += 1
            print(f"  aula {n:03d}: falta subir")
        elif aqui and la:
            diferentes += 1
            print(f"  aula {n:03d}: o arquivo online tem {la} bytes e o daqui tem {aqui}. Suba de novo.")
        elif la:
            so_online += 1
    print(f"{certos} aula(s) online e iguais às daqui, {falta_subir} por subir, {diferentes} diferente(s), "
          f"{so_online} só online (sem MP3 neste computador).")
    return 0 if not (falta_subir or diferentes) else 2


def limpar_titulo(texto):
    t = texto.replace("**", "").replace("*", "").replace("`", "").strip()
    if t.endswith("."):
        t = t[:-1].rstrip()
    return t


def cmd_indice(raiz, sem_rede=False):
    try:
        linhas = ler_linhas(raiz / "PLANO_CURSO.md")
    except OSError as e:
        print(f"Não consegui ler PLANO_CURSO.md: {e}")
        return 1

    fases, modulos, lidas = [], [], []
    fase_atual = None
    for i, bruta in enumerate(linhas, 1):
        l = bruta.strip()
        m = RE_FASE.match(l)
        if m:
            fase_atual = int(m.group(1))
            fases.append({"id": fase_atual, "nome": FASES_NOME.get(fase_atual, "?"),
                          "nivel": m.group(2), "de": int(m.group(3)), "ate": int(m.group(4))})
            continue
        m = RE_MODULO.match(l)
        if m:
            modulos.append({"id": int(m.group(1)), "fase": fase_atual, "titulo": m.group(2).strip(),
                            "de": int(m.group(3)), "ate": int(m.group(4))})
            continue
        m = RE_AULA.match(l)
        if m:
            lidas.append((i, int(m.group(1)), limpar_titulo(m.group(2))))

    problemas = []
    if [f["id"] for f in fases] != [1, 2, 3]:
        problemas.append(f"esperava 3 fases, achei {len(fases)}")
    if [m["id"] for m in modulos] != list(range(1, TOTAL_MODULOS + 1)):
        problemas.append(f"esperava {TOTAL_MODULOS} módulos, achei {len(modulos)}")
    ns = [n for _, n, _ in lidas]
    if len(ns) != TOTAL_AULAS or sorted(ns) != list(range(1, TOTAL_AULAS + 1)):
        faltam = sorted(set(range(1, TOTAL_AULAS + 1)) - set(ns))
        repetidas = sorted({n for n in ns if ns.count(n) > 1})
        problemas.append(f"esperava {TOTAL_AULAS} aulas numeradas 1 a {TOTAL_AULAS}; achei {len(ns)}"
                         f" (faltam: {faltam or 'nenhuma'}; repetidas: {repetidas or 'nenhuma'})")
    for f in fases:
        if (f["de"], f["ate"]) != INTERVALOS_FASE.get(f["id"], (0, 0)):
            problemas.append(f"fase {f['id']} com intervalo inesperado {f['de']}–{f['ate']}")
    if problemas:
        for p in problemas:
            print(f"ERRO: {p}")
        return 1

    config = ler_config(raiz)
    remotos, anteriores, origem_audio = None, {}, "a pasta audios/"
    if audio_remoto(config):
        try:
            velho = json.loads((raiz / "aulas.json").read_text(encoding="utf-8"))
            anteriores = {a["n"]: bool(a.get("temAudio")) for a in velho.get("aulas", [])}
        except (OSError, ValueError, KeyError):
            pass
        origem_audio = "o aulas.json anterior (a hospedagem não foi consultada)"
        if not sem_rede:
            try:
                remotos = consultar_online(config, range(1, TOTAL_AULAS + 1))
                origem_audio = f"a hospedagem {config['audioBase']}"
            except (urllib.error.URLError, OSError) as e:
                print(f"AVISO: não consegui falar com a hospedagem ({e}). Mantive o que o aulas.json já dizia.")

    aulas = []
    for i, n, titulo in sorted(lidas, key=lambda x: x[1]):
        mod = next((m for m in modulos if m["de"] <= n <= m["ate"]), None)
        fase = next((f for f in fases if f["de"] <= n <= f["ate"]), None)
        if mod is None or fase is None or mod["fase"] != fase["id"]:
            problemas.append(f"aula {n} (linha {i}) não bate com módulo/fase do cabeçalho")
            continue
        cr, ca, cau = caminho_roteiro(raiz, n), caminho_apoio(raiz, n), caminho_audio(raiz, n)
        minutos = None
        if cr.is_file():
            minutos = analisar_roteiro(n, ler_linhas(cr), [])["minutos_arred"]
        aulas.append({
            "n": n,
            "modulo": mod["id"],
            "fase": fase["id"],
            "titulo": titulo,
            "apoio": ca.relative_to(raiz).as_posix(),
            "temApoio": ca.is_file(),
            "roteiro": cr.relative_to(raiz).as_posix(),
            "temRoteiro": cr.is_file(),
            "audio": f"modulo-{modulo_de(n):02d}/aula-{n:03d}.mp3",
            "temAudio": ((remotos[n] or 0) > 1_000_000 if remotos is not None else anteriores.get(n, False))
                        if audio_remoto(config) else cau.is_file(),
            "minutos": minutos,
        })
    if problemas:
        for p in problemas:
            print(f"ERRO: {p}")
        return 1

    indice = {
        "fases": [{"id": f["id"], "nome": f["nome"], "nivel": f["nivel"], "de": f["de"], "ate": f["ate"]}
                  for f in fases],
        "modulos": [{"id": m["id"], "fase": m["fase"], "titulo": m["titulo"], "de": m["de"], "ate": m["ate"]}
                    for m in modulos],
        "aulas": aulas,
    }
    with open(raiz / "aulas.json", "w", encoding="utf-8", newline="\n") as f:
        json.dump(indice, f, ensure_ascii=False, indent=1)
        f.write("\n")

    com_apoio = sum(1 for a in aulas if a["temApoio"])
    com_roteiro = sum(1 for a in aulas if a["temRoteiro"])
    com_audio = sum(1 for a in aulas if a["temAudio"])
    print(f"OK: {len(fases)} fases, {len(modulos)} módulos, {len(aulas)} aulas. "
          f"Com apoio: {com_apoio}, com roteiro: {com_roteiro}, com áudio: {com_audio}. "
          f"Gravado em aulas.json")
    print(f"Fonte da coluna de áudio: {origem_audio}.")
    return 0


def main():
    ap = argparse.ArgumentParser(description="Ferramentas do curso de inglês avançado em áudio.")
    sub = ap.add_subparsers(dest="comando", required=True)
    p1 = sub.add_parser("indice", help="gera aulas.json a partir do PLANO_CURSO.md")
    p1.add_argument("--raiz", help="pasta raiz do projeto (padrão: pasta pai de tools/)")
    p1.add_argument("--sem-rede", action="store_true",
                    help="não consulta a hospedagem dos áudios: mantém o que o aulas.json já diz")
    for nome, ajuda in (("envio", "junta os MP3 prontos em audios/_envio/, para subir"),
                        ("online", "compara os MP3 daqui com os da hospedagem")):
        px = sub.add_parser(nome, help=ajuda)
        px.add_argument("--raiz", help="pasta raiz do projeto (padrão: pasta pai de tools/)")
    p2 = sub.add_parser("validar", help="valida roteiros e apoios")
    p2.add_argument("numeros", nargs="*", help="números das aulas (padrão: todas que têm arquivo)")
    p2.add_argument("--raiz", help="pasta raiz do projeto (padrão: pasta pai de tools/)")
    args = ap.parse_args()

    raiz = Path(args.raiz).resolve() if args.raiz else RAIZ_PADRAO
    if args.comando == "indice":
        return cmd_indice(raiz, args.sem_rede)
    if args.comando == "envio":
        return cmd_envio(raiz)
    if args.comando == "online":
        return cmd_online(raiz)
    return cmd_validar(raiz, args.numeros)


if __name__ == "__main__":
    sys.exit(main())
