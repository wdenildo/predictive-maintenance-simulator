import sys; sys.path.insert(0, "src")
from predmaint.simulation import simulate
from predmaint.detection import detect
from predmaint.rul import weibull_rul
from predmaint.economics import Economics, annual_saving

def test_fault_raises_vibration():
    df = simulate(days=90, fault="bearing_wear")
    assert df["vibration_mm_s"].iloc[-24:].mean() > df["vibration_mm_s"].iloc[:24].mean() * 1.5

def test_detection_alerts_before_end():
    df = detect(simulate(days=90, fault="bearing_wear"))
    assert df["alert"].any()
    assert df["health_score"].iloc[-1] < 75

def test_weibull_rul_decreases_with_age():
    assert weibull_rul(600) < weibull_rul(100)

def test_economics_positive():
    r = annual_saving(Economics(4500, 6, 14, 4))
    assert r["economia_liquida_ano"] > 0 and r["payback_meses"] < 12
