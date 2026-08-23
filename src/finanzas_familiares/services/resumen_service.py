# src/finanzas_familiares/services/resumen_service.py
from finanzas_familiares.core.contracts import ResumenFinancieroServiceProtocol

class ResumenFinancieroService(ResumenFinancieroServiceProtocol):
    def __init__(self, movimiento_service=None):
        self.movimiento_service = movimiento_service

    def movimientos_periodo(self):
        # datos de ejemplo
        return [{"fecha":"2026-01-01","cuenta":"Caja","importe":100}]

    def resumen_mensual(self):
        return {"enero": {"ingresos":1000, "gastos":800}}
