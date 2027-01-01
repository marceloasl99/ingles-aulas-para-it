"""Roda dentro do Kaggle, em 2 placas T4 (ou só CPU para a narradora).

O enviar.py preenche a linha CONFIG antes de subir. Cada placa trabalha em uma
cópia própria do projeto, com metade das aulas. Tudo o que precisa voltar vai
para /kaggle/working.
"""
import glob
import os
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

CONFIG = {}  # __CONFIG__

REPO = "https://github.com/marceloasl99/ingles-aulas-para-it.git"
TRABALHO = Path("/kaggle/tmp")
SAIDA = Path("/kaggle/working")
IGNORAR = ("flash", "SoX", "sox ", "sourceforge", "path variables", "TensorFlow", "absl", "cpu_feature",
           "AVX", "pad_token", "*****")

entrada = Path(glob.glob("/kaggle/input/**/audio.py", recursive=True)[0]).parent
print("entrada:", entrada, flush=True)
pacotes = ["kokoro-onnx==0.4.9", "soundfile"] if CONFIG.get("narradora") else ["qwen-tts==0.1.1", "soundfile"]
subprocess.run([sys.executable, "-m", "pip", "install", "-q", *pacotes], check=True)

TRABALHO.mkdir(parents=True, exist_ok=True)
base = TRABALHO / "base"
subprocess.run(["git", "clone", "-q", "--depth", "1", REPO, str(base)], check=True)
# O código, o guia de áudio e as vozes deste envio valem mais que os do GitHub.
for nome, destino in (("audio.py", "tools"), ("curso.py", "tools"), ("AUDIO.md", "docs"), ("falas_en.py", "tools")):
    shutil.copy(entrada / nome, base / destino / nome)
for arquivo in [*entrada.glob("*.wav"), *entrada.glob("*.txt")]:
    shutil.copy(arquivo, base / "vozes" / "qwen" / arquivo.name)
subprocess.run("nvidia-smi --query-gpu=index,name,memory.total,driver_version --format=csv; lscpu | grep 'Model name'; "
               "free -h | head -2; python --version; pip list 2>/dev/null | grep -iE '^(torch|transformers|qwen-tts) '",
               shell=True)
placas = 0 if CONFIG.get("narradora") else subprocess.run(["nvidia-smi", "-L"], capture_output=True,
                                                         text=True).stdout.count("GPU ")
aulas = CONFIG["aulas"]
opcoes = ["--lote", str(CONFIG["lote"]), "--precisao", CONFIG["precisao"]]


def trabalhar(placa, minhas):
    projeto = TRABALHO / f"p{placa}"
    shutil.copytree(base, projeto)
    numeros = [str(n) for n in minhas]
    ambiente = {**os.environ, "CUDA_VISIBLE_DEVICES": str(placa), "PYTHONUNBUFFERED": "1", "PYTHONIOENCODING": "utf-8"}

    def roda(*args, programa="audio.py"):
        inicio = time.time()
        with open(SAIDA / f"placa-{placa}.log", "a", encoding="utf-8") as registro:
            p = subprocess.Popen([sys.executable, f"tools/{programa}", *args, *opcoes], cwd=projeto, env=ambiente,
                                 stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace")
            for linha in p.stdout:
                if linha.strip() and not any(x in linha for x in IGNORAR):
                    registro.write(linha)
                    registro.flush()
                    if any(x in linha for x in ("pronto:", "para conferir", "Error", "descartada", "até aqui", "falas em inglês", "falas da narradora")):
                        print(f"[placa {placa}] {linha.rstrip()[:150]}", flush=True)
            p.wait()
        print(f"[placa {placa}] {' '.join(args)[:60]}: saída {p.returncode} em {(time.time() - inicio) / 60:.1f} min",
              flush=True)
        guardar(projeto)

    if CONFIG.get("ingles"):
        roda(*numeros, programa="falas_en.py")
        roda("conferir", *numeros, "--descartar")
        roda(*numeros, programa="falas_en.py")
        roda("conferir", *numeros)
        return
    roda("gerar", *numeros)
    roda("conferir", *numeros, "--descartar")
    roda("gerar", *numeros)
    roda("conferir", *numeros)


def guardar(projeto):
    if CONFIG.get("ingles"):
        shutil.make_archive(str(SAIDA / f"falas-{projeto.name}"), "zip", projeto / "audios" / "_cache")


if CONFIG.get("narradora"):
    projeto = TRABALHO / "narradora"
    shutil.copytree(base, projeto)
    numeros = [str(n) for n in aulas]
    p = subprocess.run([sys.executable, "tools/falas_en.py", *numeros, "--narradora"], cwd=projeto)
    shutil.make_archive(str(SAIDA / f"falas-narradora-{aulas[0]:03d}"), "zip", projeto / "audios" / "_cache")
    sys.exit(p.returncode)

fios = [threading.Thread(target=trabalhar, args=(g, aulas[g::placas])) for g in range(placas) if aulas[g::placas]]
inicio = time.time()
for f in fios:
    f.start()
for f in fios:
    f.join()
print(f"FIM em {(time.time() - inicio) / 60:.1f} min", flush=True)
