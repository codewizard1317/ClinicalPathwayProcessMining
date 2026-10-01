import pandas as pd

# Load normalized event log
df = pd.read_csv("event_log.csv")

# Sort by case and event order
df = df.sort_values(["case_id", "event_order"])

# Shift to get next activity per case
df["next_activity"] = df.groupby("case_id")["activity"].shift(-1)
df["next_time"] = df.groupby("case_id")["event_time"].shift(-1)

# Calculate transition times
df["transition_minutes"] = (
    pd.to_datetime(df["next_time"]) - pd.to_datetime(df["event_time"])
).dt.total_seconds() / 60

# Drop nulls (last activity has no next step)
transitions = df.dropna(subset=["next_activity", "transition_minutes"])

# Aggregate
result = transitions.groupby(["activity", "next_activity"])["transition_minutes"].mean().reset_index()
result = result.rename(columns={
    "activity": "from_activity",
    "next_activity": "to_activity",
    "transition_minutes": "avg_transition_time_minutes"
})

print(result.sort_values("avg_transition_time_minutes", ascending=False))
