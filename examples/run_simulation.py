import sys; sys.path.insert(0, "src")
from predmaint.simulation import simulate
from predmaint.detection import detect
from predmaint.economics import Economics, annual_saving

df = detect(simulate(days=90, fault="bearing_wear"))
first_alert = df.loc[df["alert"], "timestamp"].min()
print(f"Primeiro alerta CUSUM: {first_alert}")
print(f"Score de saúde final: {df['health_score'].iloc[-1]:.0f}/100")
print(annual_saving(Economics(downtime_cost_per_hour=4500, failures_per_year=6,
                              mean_repair_hours=14, planned_repair_hours=4)))
