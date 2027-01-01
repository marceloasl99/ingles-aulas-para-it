#!/usr/bin/env python3
"""Publica os 100 MP3s prontos em GitHub Releases (audios-v1) e Internet Archive.

Uso:
    python colab/publicar.py            # sobe em ambos e atualiza config.json / aulas.json
    python colab/publicar.py --apenas github
    python colab/publicar.py --apenas ia
"""
import argparse
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import requests

RAIZ = Path(__file__).resolve().parents[1]
ENVIO = RAIZ / "audios" / "_envio"
REPO = "marceloasl99/ingles-aulas-para-it"
TAG = "audios-v1"
IA_ITEM = "ingles-audio-it-ot"
GH_BASE = f"https://github.com/{REPO}/releases/download/{TAG}/"
IA_BASE = f"https://archive.org/download/{IA_ITEM}/"


def gh_token():
    cred = subprocess.check_output(
        ["git", "credential", "fill"],
        input=b"protocol=https\nhost=github.com\n\n",
    ).decode()
    for line in cred.splitlines():
        if line.startswith("password="):
            return line.split("=", 1)[1].strip()
    raise SystemExit("Não consegui obter o token do GitHub via git credential.")


def garantir_release(session):
    r = session.get(f"https://api.github.com/repos/{REPO}/releases/tags/{TAG}", timeout=30)
    if r.status_code == 200:
        return r.json()
    if r.status_code != 404:
        raise SystemExit(f"Erro ao consultar release: {r.status_code} {r.text[:300]}")
    r = session.post(
        f"https://api.github.com/repos/{REPO}/releases",
        json={
            "tag_name": TAG,
            "target_commitish": "main",
            "name": "Áudios das 100 aulas (MP3, 128 kbps mono)",
            "body": (
                "Os 100 episódios do curso **Inglês Avançado em Áudio para IT/OT** "
                "(128 kbps, mono, 44,1 kHz, -19 LUFS). Espelho automático no "
                f"[Internet Archive](https://archive.org/details/{IA_ITEM})."
            ),
            "draft": False,
            "prerelease": False,
        },
        timeout=30,
    )
    if r.status_code not in (200, 201):
        raise SystemExit(f"Erro ao criar release: {r.status_code} {r.text[:300]}")
    return r.json()


def subir_github(arquivos):
    token = gh_token()
    session = requests.Session()
    session.headers.update({"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"})
    rel = garantir_release(session)
    upload_base = rel["upload_url"].split("{", 1)[0]
    existentes = {a["name"]: (a["id"], a["size"]) for a in rel.get("assets", [])}
    pendentes = []
    for arq in arquivos:
        info = existentes.get(arq.name)
        if info and info[1] == arq.stat().st_size:
            continue
        if info:
            session.delete(f"https://api.github.com/repos/{REPO}/releases/assets/{info[0]}", timeout=30)
        pendentes.append(arq)
    print(f"GitHub Release {TAG}: {len(arquivos) - len(pendentes)} já ok, {len(pendentes)} para subir", flush=True)

    def enviar_um(arq):
        for tent in range(1, 4):
            try:
                with open(arq, "rb") as f:
                    r = requests.post(
                        f"{upload_base}?name={arq.name}",
                        headers={
                            "Authorization": f"Bearer {token}",
                            "Accept": "application/vnd.github+json",
                            "Content-Type": "audio/mpeg",
                        },
                        data=f,
                        timeout=300,
                    )
                if r.status_code in (200, 201):
                    return arq.name, None
                err = f"HTTP {r.status_code}: {r.text[:160]}"
            except Exception as e:
                err = str(e)
            if tent == 3:
                return arq.name, err
        return arq.name, "falha desconhecida"

    erros = []
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = [ex.submit(enviar_um, a) for a in pendentes]
        for idx, fut in enumerate(as_completed(futs), 1):
            nome, err = fut.result()
            if err:
                erros.append((nome, err))
                print(f"  [{idx}/{len(pendentes)}] ERRO {nome}: {err}", flush=True)
            elif idx % 10 == 0 or idx == len(pendentes):
                print(f"  [{idx}/{len(pendentes)}] GitHub ok ({nome})", flush=True)
    if erros:
        raise SystemExit(f"Falha ao subir {len(erros)} arquivo(s) para o GitHub: {erros[:5]}")
    print("GitHub Releases: 100% enviado!", flush=True)


def subir_ia(arquivos):
    import os
    import internetarchive as ia

    cfg_path = r"C:\Users\ma038\.config\internetarchive\ia.ini"
    cfg_file = cfg_path if Path(cfg_path).exists() else None
    if cfg_file:
        os.environ.setdefault("IA_CONFIG_FILE", cfg_file)
    item = ia.get_item(IA_ITEM, config_file=cfg_file)
    existentes = {f["name"]: int(f.get("size") or 0) for f in (item.files or [])}
    pendentes = [a for a in arquivos if existentes.get(a.name) != a.stat().st_size]
    print(f"Internet Archive {IA_ITEM}: {len(arquivos) - len(pendentes)} já ok, {len(pendentes)} para subir", flush=True)
    if not pendentes:
        return
    metadata = {
        "title": "Inglês Avançado em Áudio para IT/OT (100 aulas)",
        "description": (
            "Curso aberto de inglês exclusivamente avançado (B2+ / C1-C2) em áudio "
            "para brasileiros de TI, automação industrial (OT), cibersegurança, IA e liderança. "
            "100 aulas (80% en-US / 20% en-GB). Site: https://marceloasl99.github.io/ingles-aulas-para-it/"
        ),
        "mediatype": "audio",
        "language": ["eng", "por"],
        "subject": ["english course", "advanced english", "IT", "OT", "cybersecurity", "AI governance", "audio course"],
        "licenseurl": "https://opensource.org/licenses/MIT",
        "creator": "marceloasl99",
    }
    for i in range(0, len(pendentes), 10):
        lote = pendentes[i:i + 10]
        print(f"  IA lote {i + 1}-{i + len(lote)}/{len(pendentes)}...", flush=True)
        resps = ia.upload(
            IA_ITEM,
            files={a.name: str(a) for a in lote},
            metadata=metadata if i == 0 else None,
            retries=5,
            retries_sleep=10,
            checksum=True,
            verbose=False,
            config_file=cfg_file,
        )
        for r in resps:
            if r.status_code not in (200, 201):
                raise SystemExit(f"IA upload erro: {r.status_code} {r.text[:200]}")
    print("Internet Archive: 100% enviado!", flush=True)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--apenas", choices=["github", "ia"])
    p.add_argument("--atualizar-config", action="store_true")
    args = p.parse_args()
    arquivos = sorted(ENVIO.glob("aula-*.mp3"))
    if len(arquivos) != 100:
        raise SystemExit(f"Esperava 100 MP3s em {ENVIO}, achei {len(arquivos)}. Rode `python tools/curso.py envio` antes.")
    if args.apenas in (None, "github"):
        subir_github(arquivos)
    if args.apenas in (None, "ia"):
        subir_ia(arquivos)
    if args.atualizar_config or args.apenas is None:
        cfg = {
            "audioBase": GH_BASE,
            "audioBases": [GH_BASE, IA_BASE],
            "audioPastas": False,
        }
        (RAIZ / "config.json").write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8", newline="\n")
        print("config.json atualizado com GitHub Releases + Internet Archive fallback.", flush=True)


if __name__ == "__main__":
    sys.exit(main())
