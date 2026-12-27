"""Análise econômica: custo de parada, custo evitado, ROI e payback."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Economics:
    downtime_cost_per_hour: float   # R$/hora de linha parada
    failures_per_year: float        # paradas não planejadas/ano (sem preditiva)
    mean_repair_hours: float        # horas médias por parada emergencial
    planned_repair_hours: float     # horas quando a intervenção é planejada
    detection_rate: float = 0.8     # fração das falhas detectadas a tempo
    monitoring_cost_year: float = 12000.0  # custo anual do monitoramento


def annual_saving(e: Economics) -> dict:
    """Compara o custo anual corretivo vs. preditivo."""
    corrective = e.failures_per_year * e.mean_repair_hours * e.downtime_cost_per_hour
    avoided = (e.failures_per_year * e.detection_rate *
               (e.mean_repair_hours - e.planned_repair_hours) *
               e.downtime_cost_per_hour)
    net = avoided - e.monitoring_cost_year
    roi = net / e.monitoring_cost_year if e.monitoring_cost_year else float("inf")
    payback_months = (12 * e.monitoring_cost_year / avoided) if avoided > 0 else float("inf")
    return {
        "custo_corretivo_ano": round(corrective, 2),
        "custo_evitado_ano": round(avoided, 2),
        "custo_monitoramento_ano": e.monitoring_cost_year,
        "economia_liquida_ano": round(net, 2),
        "roi": round(roi, 2),
        "payback_meses": round(payback_months, 1),
    }
