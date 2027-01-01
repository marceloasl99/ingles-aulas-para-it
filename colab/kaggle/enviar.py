#!/usr/bin/env python3
"""Gera as falas das 100 aulas no Kaggle (2x T4 GPU para inglês, CPU para narradora)
e baixa os ZIPs para audios/_cache/.

    python colab/kaggle/enviar.py preparar
    python colab/kaggle/enviar.py narradora --aulas todas --bloco 25 --juntos 4
    python colab/kaggle/enviar.py ingles --aulas todas --bloco 25 --juntos 2
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import zipfile
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "tools"))
from audio import ler_numeros  # noqa: E402

DADOS = "curso-ingles-entrada"


def env_kaggle():
    e = dict(os.environ)
    if Path(r"C:\Users\ma038\.kaggle\credentials.json").exists():
        e["USERPROFILE"] = r"C:\Users\ma038"
        e["HOME"] = r"C:\Users\ma038"
        e["KAGGLE_CONFIG_DIR"] = r"C:\Users\ma038\.kaggle"
    return e


def kaggle(*args, prazo=900):
    programa = shutil.which("kaggle")
    if not programa:
        raise SystemExit("Não achei o comando kaggle.")
    r = subprocess.run([programa, *args], capture_output=True, text=True, encoding="utf-8", errors="replace",
                       timeout=prazo, env=env_kaggle())
    return r.returncode, r.stdout + r.stderr


def usuario():
    m = re.search(r"username:\s*(\S+)", kaggle("config", "view")[1])
    if not m or m.group(1) == "None":
        raise SystemExit("O kaggle não está autenticado.")
    return m.group(1)


def preparar():
    dono = usuario()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        for origem in (RAIZ / "tools" / "audio.py", RAIZ / "tools" / "curso.py", RAIZ / "docs" / "AUDIO.md",
                       RAIZ / "colab" / "kaggle" / "falas_en.py",
                       *(RAIZ / "vozes" / "qwen").glob("*.wav"), *(RAIZ / "vozes" / "qwen").glob("*.txt")):
            shutil.copy(origem, tmp / origem.name)
        (tmp / "dataset-metadata.json").write_text(json.dumps(
            {"title": DADOS, "id": f"{dono}/{DADOS}", "licenses": [{"name": "other"}]}), encoding="utf-8")
        existe = kaggle("datasets", "status", f"{dono}/{DADOS}")[0] == 0
        if existe:
            codigo, texto = kaggle("datasets", "version", "-p", str(tmp), "-m", f"{datetime.now():%d/%m %H:%M}")
        else:
            codigo, texto = kaggle("datasets", "create", "-p", str(tmp))
        print(texto.strip()[-300:], flush=True)
        if codigo != 0:
            raise SystemExit("Não consegui enviar os arquivos ao Kaggle.")
    for _ in range(60):
        if "ready" in kaggle("datasets", "status", f"{dono}/{DADOS}")[1].lower():
            print("arquivos prontos no Kaggle", flush=True)
            return
        time.sleep(10)
    raise SystemExit("O Kaggle não terminou de processar os arquivos em 10 minutos.")


def subir(nome, config, placa=True):
    dono = usuario()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        codigo_fonte = (RAIZ / "colab" / "kaggle" / "aulas.py").read_text(encoding="utf-8")
        codigo_fonte = codigo_fonte.replace("CONFIG = {}  # __CONFIG__", f"CONFIG = {config!r}")
        (tmp / "aulas.py").write_text(codigo_fonte, encoding="utf-8", newline="\n")
        (tmp / "kernel-metadata.json").write_text(json.dumps({
            "id": f"{dono}/{nome}", "title": nome, "code_file": "aulas.py", "language": "python",
            "kernel_type": "script", "is_private": True, "enable_gpu": placa, "enable_internet": True,
            "dataset_sources": [f"{dono}/{DADOS}"], "competition_sources": [], "kernel_sources": []}),
            encoding="utf-8")
        codigo, texto = kaggle("kernels", "push", "-p", str(tmp), *(["--accelerator", "NvidiaTeslaT4"] if placa else []))
    print(f"{datetime.now():%H:%M}  {nome}: {texto.strip()[-220:]}", flush=True)
    if codigo != 0 or ("error" in texto.lower() and "successfully pushed" not in texto.lower()):
        return None
    return f"{dono}/{nome}"


def estado(ref):
    texto = kaggle("kernels", "status", ref)[1].lower()
    for palavra in ("complete", "error", "cancel", "running", "queued"):
        if palavra in texto:
            return palavra
    return "desconhecido"


def juntar_falas(ref):
    destino = RAIZ / "audios" / "_kaggle" / f"{ref.split('/')[-1]}-{datetime.now():%H%M%S}"
    destino.mkdir(parents=True, exist_ok=True)
    print(kaggle("kernels", "output", ref, "-p", str(destino), prazo=1800)[1].strip()[-260:], flush=True)
    cache = RAIZ / "audios" / "_cache"
    cache.mkdir(parents=True, exist_ok=True)
    chegaram = 0
    for pacote in destino.rglob("falas-*.zip"):
        with zipfile.ZipFile(pacote) as z:
            for nome in z.namelist():
                if nome.endswith("/"):
                    continue
                alvo = cache / Path(nome).name
                if alvo.suffix == ".jsonl":
                    with open(alvo, "ab") as f:
                        f.write(z.read(nome))
                    continue
                if alvo.suffix == ".txt":
                    continue
                alvo.write_bytes(z.read(nome))
                chegaram += alvo.suffix == ".wav" and ".reprovado-" not in alvo.name
    return chegaram


def caracteres_da_aula(n, narradora=False):
    r = subprocess.run([sys.executable, str(RAIZ / "colab" / "kaggle" / "falas_en.py"), str(n), "--contar",
                        *(["--narradora"] if narradora else [])], capture_output=True, text=True,
                       encoding="utf-8", check=True)
    return int(re.search(r"\((\d+) caracteres", r.stdout).group(1))


def faltam_falas(aulas, narradora=False):
    r = subprocess.run([sys.executable, str(RAIZ / "colab" / "kaggle" / "falas_en.py"), *map(str, aulas), "--contar",
                        *(["--narradora"] if narradora else [])],
                       capture_output=True, text=True, encoding="utf-8", check=True)
    return int(re.search(r"faltam (\d+)", r.stdout).group(1))


def gerar_falas(args, ajustes, narradora=False):
    nome = "narradora" if narradora else "ingles"
    juntos = args.juntos
    tamanho = args.bloco
    rodando, falhas = {}, {}
    for item in args.rodando or []:
        slug, faixa = item.split("=")
        rodando[f"{usuario()}/{slug}"] = ler_numeros([faixa])
    ocupadas = {n for aulas in rodando.values() for n in aulas}
    fila = [n for n in ler_numeros(args.aulas) if n not in ocupadas and faltam_falas([n], narradora)]
    if args.teto:
        blocos, soma = [], args.teto
        for n in fila:
            c = caracteres_da_aula(n, narradora)
            if soma + c > args.teto:
                blocos.append([])
                soma = 0
            blocos[-1].append(n)
            soma += c
    else:
        blocos = [fila[i:i + tamanho] for i in range(0, len(fila), tamanho)]
    print(f"{nome}: {len(fila)} aula(s) com falas por gerar, em {len(blocos)} bloco(s)", flush=True)
    while blocos or rodando:
        while blocos and len(rodando) < juntos:
            bloco = blocos[0]
            config = {"aulas": bloco, **({"narradora": True} if narradora else {"ingles": True}), **ajustes}
            ref = subir(f"curso-ingles-{nome}-{bloco[0]:03d}", config, placa=not narradora)
            if not ref:
                if not rodando:
                    return 1
                break
            rodando[ref] = blocos.pop(0)
        time.sleep(60)
        for ref in list(rodando):
            e = estado(ref)
            if e not in ("complete", "error", "cancel"):
                continue
            pedidas = rodando.pop(ref)
            chegaram = juntar_falas(ref)
            resta = faltam_falas(pedidas, narradora)
            print(f"{datetime.now():%H:%M}  {ref.split('/')[-1]} terminou ({e}): {chegaram} falas neste computador, "
                  f"{resta} por refazer", flush=True)
            if resta:
                k = falhas.get(tuple(pedidas), 0) + 1
                falhas[tuple(pedidas)] = k
                if k <= 3:
                    blocos.append(pedidas)
    return 0


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("comando", choices=["preparar", "ingles", "narradora"])
    p.add_argument("--aulas", nargs="+", default=["todas"])
    p.add_argument("--bloco", type=int, default=20)
    p.add_argument("--juntos", type=int, default=2)
    p.add_argument("--lote", type=int, default=4)
    p.add_argument("--teto", type=int, default=0)
    p.add_argument("--rodando", nargs="*")
    p.add_argument("--precisao", default="float32")
    args = p.parse_args()
    ajustes = {"lote": args.lote, "precisao": args.precisao}
    if args.comando == "preparar":
        preparar()
        return 0
    return gerar_falas(args, ajustes, args.comando == "narradora")


if __name__ == "__main__":
    sys.exit(main())
