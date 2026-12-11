#!/usr/bin/env python3
"""Ejecuta en orden los notebooks reproducibles con datos/limpios y regenera sus HTML.

Uso:
  python scripts/ejecutar_notebooks_entrega.py --solo-rapidos   # 4.4.C y 05 (~10s, sin TensorFlow)
  python scripts/ejecutar_notebooks_entrega.py                  # Etapas 3, 4 (4.1-4.4.C) y 5 completas
"""
import argparse
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]

FAST_NOTEBOOKS = [
    "04_Redes_Neuronales/04_redes_neuronales_paso4_4_C.ipynb",
    "05_Storytelling/05_informe_final.ipynb",
]

FULL_NOTEBOOKS = [
    "03_Modelado_ML/03_modelado_ml.ipynb",
    "04_Redes_Neuronales/04_redes_neuronales_paso4_1.ipynb",
    "04_Redes_Neuronales/04_redes_neuronales_paso4_2.ipynb",
    "04_Redes_Neuronales/04_redes_neuronales_paso4_3.ipynb",
    "04_Redes_Neuronales/04_redes_neuronales_paso4_4_A.ipynb",
    "04_Redes_Neuronales/04_redes_neuronales_paso4_4_B.ipynb",
    "04_Redes_Neuronales/04_redes_neuronales_paso4_4_C.ipynb",
    "05_Storytelling/05_informe_final.ipynb",
]


def run_notebook(nb_rel: str, export_html: bool, env: dict) -> None:
    nb_path = ROOT / nb_rel
    print(f"\n==> Ejecutando {nb_rel} ...")
    subprocess.run(
        [
            sys.executable, "-m", "jupyter", "nbconvert",
            "--to", "notebook",
            "--execute",
            "--inplace",
            "--ExecutePreprocessor.timeout=900",
            str(nb_path),
        ],
        cwd=str(nb_path.parent),
        env=env,
        check=True,
    )
    if export_html:
        print(f"    Exportando HTML para {nb_rel} ...")
        subprocess.run(
            [
                sys.executable, "-m", "jupyter", "nbconvert",
                "--to", "html",
                str(nb_path),
            ],
            cwd=str(nb_path.parent),
            env=env,
            check=True,
        )


def main() -> int:
    parser = argparse.ArgumentParser(description="Ejecuta notebooks de entrega y regenera HTML.")
    parser.add_argument(
        "--solo-rapidos",
        action="store_true",
        help="Ejecuta solo 4.4.C y 05_informe_final (sin entrenamiento ni TensorFlow).",
    )
    parser.add_argument(
        "--sin-html",
        action="store_true",
        help="No regenera archivos .html junto a los notebooks.",
    )
    args = parser.parse_args()

    notebooks = FAST_NOTEBOOKS if args.solo_rapidos else FULL_NOTEBOOKS
    env = os.environ.copy()
    env["CLIMATE_PROJECT_ROOT"] = str(ROOT)
    env.setdefault("MPLBACKEND", "Agg")

    for nb in notebooks:
        run_notebook(nb, export_html=not args.sin_html, env=env)

    print("\nListo: todos los notebooks seleccionados se ejecutaron sin errores.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
