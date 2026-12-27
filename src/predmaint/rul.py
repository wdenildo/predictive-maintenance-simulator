"""Vida útil restante (RUL): Weibull + extrapolação da degradação."""
from __future__ import annotations

import numpy as np
from scipy import stats


def weibull_rul(age_days: float, beta: float = 2.5, eta_days: float = 720.0,
                confidence: float = 0.5) -> float:
    """RUL mediano (dias) dado que o ativo sobreviveu até ``age_days``.

    beta > 1 indica desgaste (taxa de falha crescente); eta é a vida
    característica (63,2% das unidades falham até eta).
    """
    # Quantil condicional: P(T <= t | T > age) = confidence
    p_age = stats.weibull_min.cdf(age_days, beta, scale=eta_days)
    p_target = p_age + confidence * (1 - p_age)
    t_target = stats.weibull_min.ppf(p_target, beta, scale=eta_days)
    return float(max(t_target - age_days, 0.0))


def degradation_rul(signal: np.ndarray, threshold: float,
                    hours_per_sample: float = 1.0) -> float | None:
    """Extrapola a tendência exponencial do sinal até o limiar de falha.

    Retorna dias estimados até o limiar, ou None se não há tendência clara.
    """
    y = np.asarray(signal, dtype=float)
    y = y[y > 0]
    if len(y) < 48:
        return None
    x = np.arange(len(y)) * hours_per_sample / 24.0  # dias
    slope, intercept = np.polyfit(x, np.log(y), 1)
    if slope <= 1e-4:
        return None
    days_to_threshold = (np.log(threshold) - intercept) / slope
    return float(max(days_to_threshold - x[-1], 0.0))
