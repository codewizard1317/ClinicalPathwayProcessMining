import random
import pandas as pd
from datetime import datetime, timedelta

# Define hospital activities
activities = ["Registration", "Triage", "X-Ray", "Consultation", "Discharge"]

def simulate_patient(patient_id, start_time):
    events = []
    current_time = start_time
    
    # Registration
    events.append((patient_id, "Registration", current_time))
    current_time += timedelta(minutes=random.randint(5, 10))
    
    # Triage
    events.append((patient_id, "Triage", current_time))
    current_time += timedelta(minutes=random.randint(10, 20))
    
    # X-Ray
    events.append((patient_id, "X-Ray", current_time))
    current_time += timedelta(minutes=random.randint(15, 30))
    
    # ⚠️ Bottleneck: 40% chance of loop back to Triage
    if random.random() < 0.4:
        current_time += timedelta(minutes=10)  # paperwork delay
        events.append((patient_id, "Triage", current_time))
    
    # Consultation
    events.append((patient_id, "Consultation", current_time))
    current_time += timedelta(minutes=random.randint(10, 20))
    
    # Discharge
    events.append((patient_id, "Discharge", current_time))
    
    return events

# ✅ Use today's date at 8:00 AM as the start
today = datetime.now().date()
start = datetime.combine(today, datetime.min.time()) + timedelta(hours=8)

# Generate logs for 100 patients
logs = []
for pid in range(1, 101):
    logs.extend(simulate_patient(f"Patient_{pid}", start + timedelta(minutes=pid*2)))

# Convert to DataFrame
df = pd.DataFrame(logs, columns=["PatientID", "Activity", "Timestamp"])
print(df.head(20))

# ✅ Save to CSV with today's date in filename
filename = f"ehr_event_logs_{today}.csv"
df.to_csv(filename, index=False)
print(f"Logs saved to {filename}")
