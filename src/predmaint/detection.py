"""Baseline, detecção de anomalias (EWMA/CUSUM) e score de saúde."""
from __future__ import annotations

import numpy as np
import pandas as pd

SIGNALS = ["vibration_mm_s", "temperature_c", "current_a"]


def fit_baseline(df: pd.DataFrame, baseline_days: int = 30) -> dict:
    """Estatísticas do período inicial, assumido como operação normal."""
    hours = baseline_days * 24
    base = df.iloc[:hours]
    return {s: {"mean": float(base[s].mean()), "std": float(base[s].std() or 1.0)}
            for s in SIGNALS}


def health_score(df: pd.DataFrame, baseline: dict) -> pd.Series:
    """Score 0–100: 100 = igual ao baseline; cai com o desvio padronizado."""
    z = pd.DataFrame({s: (df[s] - baseline[s]["mean"]) / baseline[s]["std"]
                      for s in SIGNALS})
    combined = np.sqrt((z.clip(lower=0) ** 2).mean(axis=1))
    return (100 * np.exp(-0.18 * combined)).clip(0, 100)


def ewma(series: pd.Series, span: int = 48) -> pd.Series:
    return series.ewm(span=span, adjust=False).mean()


def cusum(series: pd.Series, baseline_mean: float, baseline_std: float,
          k: float = 1.0, h: float = 12.0) -> pd.Series:
    """CUSUM unilateral superior; retorna True onde o desvio acumulado dispara."""
    z = (series - baseline_mean) / baseline_std
    s, out = 0.0, []
    for value in z:
        s = max(0.0, s + value - k)
        out.append(s > h)
    return pd.Series(out, index=series.index)


def detect(df: pd.DataFrame, baseline_days: int = 30) -> pd.DataFrame:
    """Aplica baseline + score + alertas e devolve o DataFrame enriquecido."""
    baseline = fit_baseline(df, baseline_days)
    out = df.copy()
    out["health_score"] = health_score(df, baseline)
    out["vibration_ewma"] = ewma(df["vibration_mm_s"])
    out["alert"] = cusum(df["vibration_mm_s"], baseline["vibration_mm_s"]["mean"],
                         baseline["vibration_mm_s"]["std"])
    out["status"] = pd.cut(out["health_score"], bins=[-1, 50, 75, 100],
                           labels=["critico", "atencao", "normal"])
    return out
