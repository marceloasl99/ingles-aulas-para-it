"""Gera só as falas de um grupo de vozes das aulas pedidas, sem montar os MP3.

    python tools/falas_en.py 1 2 3              gera as falas em inglês que faltam
    python tools/falas_en.py todas --narradora  gera as falas da narradora (só processador)
    python tools/falas_en.py 1-30 --contar      só conta, sem usar a placa

As falas ficam em audios/_cache/, com o mesmo nome que o audio.py usa. Dentro do
Kaggle, este arquivo é copiado para tools/.
"""
import argparse
import sys
from pathlib import Path

AQUI = Path(__file__).resolve()
for pasta in (AQUI.parent, AQUI.parents[2] / "tools"):       # em tools/ (Kaggle) ou em colab/kaggle/
    if (pasta / "audio.py").exists():
        sys.path.insert(0, str(pasta))
        break
import audio                                                                              # noqa: E402


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("aulas", nargs="+")
    p.add_argument("--lote", type=int, default=4)
    p.add_argument("--precisao", default="float32")
    p.add_argument("--contar", action="store_true")
    p.add_argument("--narradora", action="store_true", help="a narradora, em vez das vozes em inglês")
    args = p.parse_args()
    raiz = audio.RAIZ_PADRAO
    receita = argparse.Namespace(motor="qwen", agrupar="pausa", modelo="1.7B", sem_lexico=False)
    todas, faltam, pasta = {}, {}, None
    for n in audio.ler_numeros(args.aulas):
        _, _, pasta, unicos, _ = audio.preparar(raiz, n, receita)
        for chave, pedido in unicos.items():
            if (pedido.turnos[0][0] == "NARRADOR") != args.narradora:
                continue
            todas[chave] = pedido
            if not (pasta / f"{chave}.wav").exists():
                faltam[chave] = pedido
    caracteres = sum(x.caracteres for x in todas.values())
    print(f"falas {'da narradora' if args.narradora else 'em inglês'}: {len(todas)} ({caracteres} caracteres); faltam {len(faltam)}", flush=True)
    if args.contar or not faltam:
        return 0
    motor = audio.MotorQwen(raiz, audio.QWEN_BASE["1.7B"], "auto", args.precisao)
    motivo = audio.gerar_trechos_qwen(motor, list(faltam.values()), pasta, args.lote, None)
    if motivo:
        print(f"Error: parou: {motivo}", flush=True)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
