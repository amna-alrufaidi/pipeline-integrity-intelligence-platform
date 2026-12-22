
import pandas as pd
import matplotlib.pyplot as plt

# Load project data
df = pd.read_csv("export.csv")
df["READING_MONTH"] = pd.to_datetime(df["READING_MONTH"])

df = df.sort_values(["PIPELINE_CODE", "READING_MONTH"])

results = []

for pipeline, group in df.groupby("PIPELINE_CODE"):
    group = group.copy()

    first_thickness = group["AVG_WALL_THICKNESS"].iloc[0]
    last_thickness = group["AVG_WALL_THICKNESS"].iloc[-1]

    first_corrosion = group["AVG_CORROSION_RATE"].iloc[0]
    last_corrosion = group["AVG_CORROSION_RATE"].iloc[-1]

    results.append({
        "PIPELINE_CODE": pipeline,
        "INITIAL_WALL_THICKNESS": first_thickness,
        "FINAL_WALL_THICKNESS": last_thickness,
        "WALL_THICKNESS_LOSS": first_thickness - last_thickness,
        "INITIAL_CORROSION_RATE": first_corrosion,
        "FINAL_CORROSION_RATE": last_corrosion,
        "CORROSION_RATE_INCREASE": last_corrosion - first_corrosion
    })

summary = pd.DataFrame(results)

summary.to_csv("corrosion_wall_thickness_summary.csv", index=False)

print("\nCORROSION AND WALL THICKNESS ANALYSIS")
print(summary.round(4).to_string(index=False))

# Visualization
fig, axes = plt.subplots(1, 2, figsize=(13, 5))

axes[0].bar(
    summary["PIPELINE_CODE"],
    summary["WALL_THICKNESS_LOSS"]
)
axes[0].set_title("Wall Thickness Loss")
axes[0].set_ylabel("Thickness Loss")

axes[1].bar(
    summary["PIPELINE_CODE"],
    summary["CORROSION_RATE_INCREASE"]
)
axes[1].set_title("Corrosion Rate Increase")
axes[1].set_ylabel("Rate Increase")

plt.tight_layout()
plt.savefig("corrosion_wall_thickness_comparison.png")
plt.show()

print("\nAnalysis completed successfully!")
