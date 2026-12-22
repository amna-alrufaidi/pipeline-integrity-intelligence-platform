
import pandas as pd

# Load Oracle analytics data
df = pd.read_csv("export.csv")

# Convert numeric columns
df["AVG_CORROSION_RATE"] = pd.to_numeric(
    df["AVG_CORROSION_RATE"], errors="coerce"
)

df["AVG_WALL_THICKNESS"] = pd.to_numeric(
    df["AVG_WALL_THICKNESS"], errors="coerce"
)

# Calculate anomaly scores within each pipeline
grouped = df.groupby("PIPELINE_CODE")["AVG_CORROSION_RATE"]

mean_rate = grouped.transform("mean")
std_rate = grouped.transform("std").fillna(0)

df["CORROSION_Z_SCORE"] = (
    (df["AVG_CORROSION_RATE"] - mean_rate) /
    std_rate.replace(0, float("nan"))
).fillna(0)

# Flag unusual readings for review
df["ANOMALY_FLAG"] = df["CORROSION_Z_SCORE"].abs() > 2

# Display results
print("\nANOMALY DETECTION RESULTS")
print(
    df[[
        "PIPELINE_CODE",
        "READING_MONTH",
        "AVG_CORROSION_RATE",
        "CORROSION_Z_SCORE",
        "ANOMALY_FLAG"
    ]].to_string(index=False)
)

# Save results
df.to_csv("anomaly_results.csv", index=False)

print("\nResults saved to anomaly_results.csv")
