import pandas as pd
from pm4py.objects.log.util import dataframe_utils
from pm4py.objects.conversion.log import converter as log_converter
from pm4py.algo.discovery.heuristics import algorithm as heuristics_miner
from pm4py.visualization.heuristics_net import visualizer as hn_visualizer

# --- STEP 1: Load your data ---
# Example: if you already have a DataFrame from BigQuery or CSV
df = pd.read_csv("event_log.csv")

# --- STEP 2: Rename columns to XES standard ---
df = df.rename(columns={
    "case_id": "case:concept:name",
    "activity": "concept:name",
    "event_time": "time:timestamp"
})

# --- STEP 3: Ensure timestamps are parsed correctly ---
df = dataframe_utils.convert_timestamp_columns_in_df(df)

# --- STEP 4: Convert DataFrame to Event Log ---
event_log = log_converter.apply(df)

# --- STEP 5: Apply Heuristics Miner ---
heu_net = heuristics_miner.apply_heu(event_log)

# --- STEP 6: Visualize Heuristics Net ---
gviz = hn_visualizer.apply(heu_net)
hn_visualizer.save(gviz, "spaghetti_diagram.png")
print("Diagram saved as spaghetti_diagram.png")
