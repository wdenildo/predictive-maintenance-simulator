"""Geração de séries temporais de máquinas rotativas com falhas injetadas."""
from __future__ import annotations

import numpy as np
import pandas as pd

FAULTS = ("bearing_wear", "imbalance", "misalignment", "lubrication", "overload")


def simulate(days: int = 90, freq_hours: float = 1.0, fault: str = "bearing_wear",
             fault_start_day: float = 55.0, seed: int = 42) -> pd.DataFrame:
    """Simula vibração (mm/s RMS), temperatura (°C) e corrente (A).

    A falha progride de forma exponencial a partir de ``fault_start_day``;
    cada tipo de falha tem assinatura própria nas três variáveis.
    """
    if fault not in FAULTS:
        raise ValueError(f"fault deve ser uma de {FAULTS}")
    rng = np.random.default_rng(seed)
    n = int(days * 24 / freq_hours)
    t_days = np.arange(n) * freq_hours / 24.0

    # Regime normal com ciclo diário de carga
    load = 0.85 + 0.15 * np.sin(2 * np.pi * (t_days % 1) - np.pi / 2)
    vibration = 2.4 * load + rng.normal(0, 0.15, n)
    temperature = 52 + 8 * load + rng.normal(0, 0.8, n)
    current = 16 + 3 * load + rng.normal(0, 0.25, n)

    # Progressão da falha: 0 antes do início, exponencial depois
    progress = np.where(t_days < fault_start_day, 0.0,
                        np.exp((t_days - fault_start_day) / 12.0) - 1.0)
    progress = np.clip(progress, 0, 6)

    if fault == "bearing_wear":
        vibration += 1.5 * progress
        temperature += 6.0 * progress
        current += 0.7 * progress
    elif fault == "imbalance":
        vibration += 2.2 * progress
        temperature += 1.0 * progress
        current += 0.3 * progress
    elif fault == "misalignment":
        vibration += 1.8 * progress
        temperature += 3.5 * progress
        current += 0.5 * progress
    elif fault == "lubrication":
        vibration += 0.6 * progress
        temperature += 11.0 * progress
        current += 0.9 * progress
    elif fault == "overload":
        vibration += 0.8 * progress
        temperature += 5.0 * progress
        current += 2.4 * progress

    df = pd.DataFrame({
        "timestamp": pd.date_range("2026-01-01", periods=n, freq=pd.Timedelta(hours=freq_hours)),
        "vibration_mm_s": np.clip(vibration, 0.1, None),
        "temperature_c": temperature,
        "current_a": np.clip(current, 0.1, None),
        "fault": fault,
        "fault_progress": progress,
    })
    return df
