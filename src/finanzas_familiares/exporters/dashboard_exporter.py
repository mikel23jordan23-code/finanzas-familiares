# src/finanzas_familiares/exporters/dashboard_exporter.py
from pathlib import Path
import pandas as pd

class DashboardExcelExporter:
    def export(self, data: dict, path: str):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        resumen = data.get("resumen_mensual", {})
        # Si resumen es dict de meses -> convertir a DataFrame
        if isinstance(resumen, dict):
            df = pd.DataFrame.from_dict(resumen, orient="index")
        else:
            df = pd.DataFrame(resumen)
        df.to_excel(path, index=True)
