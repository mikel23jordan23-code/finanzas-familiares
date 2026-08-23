# tests/smoke.py
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1].joinpath("src")))

def try_inst(mod_name, cls_name):
    try:
        m = __import__(mod_name, fromlist=[cls_name])
        cls = getattr(m, cls_name)
        try:
            inst = cls()
            print(f"[OK] {mod_name}.{cls_name}() -> {type(inst)}")
        except TypeError as e:
            try:
                inst = cls(None)
                print(f"[OK] {mod_name}.{cls_name}(None) -> {type(inst)}")
            except Exception as e2:
                print(f"[FAIL] {mod_name}.{cls_name} -> no se pudo instanciar: {e2}")
    except Exception as e:
        print(f"[MISSING] {mod_name}.{cls_name} -> {e}")

if __name__ == "__main__":
    try_inst('finanzas_familiares.services.resumen_service', 'ResumenFinancieroService')
    print("Smoke test finalizado")
