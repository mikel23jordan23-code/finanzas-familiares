# run.py - lanzador simple para ejecutar la generación sin tocar PYTHONPATH manualmente
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.joinpath('src')))
from finanzas_familiares.scripts.generate import main

if __name__ == "__main__":
    main()
