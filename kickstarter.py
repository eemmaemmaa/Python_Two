import pandas as pd
from datetime import timedelta

def get_alert(days_since_started, percent_funded_threshold):
    ks_data = pd.read_csv("ks_data.csv")
    ks_data_columns_needed = ["id", "name", "state", "launched_at", "deadline", "goal", "usd_pledged", "state"]
    ks_data = ks_data[ks_data_columns_needed]
    ks_data = ks_data.copy()

    ks_data["launched_at"] = pd.to_datetime(ks_data["launched_at"], errors="coerce")
    ks_data["deadline"] = pd.to_datetime(ks_data["deadline"], errors="coerce")
    ks_data = ks_data.dropna(subset=["launched_at", "deadline"])

    now = ks_data["launched_at"].max()
    recent_cutoff = now - timedelta(days=days_since_started)
    ks_data = ks_data[ks_data["launched_at"] >= recent_cutoff]
    
    ks_data["days_since_launch"] = (now - ks_data["launched_at"]).dt.days
    ks_data["percent_funded"] = (ks_data["usd_pledged"] / ks_data["goal"]) * 100


    alert_projects = ks_data[(ks_data["percent_funded"] >= percent_funded_threshold) &
    (ks_data["percent_funded"] < 100)].copy()

    alert_projects = alert_projects.sort_values(by="percent_funded", ascending=False)

    return alert_projects[:5]