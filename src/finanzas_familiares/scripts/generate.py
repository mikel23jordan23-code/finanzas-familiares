# src/finanzas_familiares/scripts/generate.py
from pathlib import Path
from finanzas_familiares.services.resumen_service import ResumenFinancieroService
from finanzas_familiares.exporters.dashboard_exporter import DashboardExcelExporter

def main():
    Path("outputs").mkdir(exist_ok=True)
    resumen_service = ResumenFinancieroService()
    data = {
        "resumen_mensual": resumen_service.resumen_mensual(),
        "movimientos_periodo": resumen_service.movimientos_periodo()
    }
    exporter = DashboardExcelExporter()
    exporter.export(data, str(Path("outputs").joinpath("dashboard.xlsx").resolve()))
    print("Dashboard exportado a outputs/dashboard.xlsx")

if __name__ == "__main__":
    main()
