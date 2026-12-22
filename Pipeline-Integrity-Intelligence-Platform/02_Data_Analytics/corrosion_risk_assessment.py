
import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("export.csv")
df["READING_MONTH"] = pd.to_datetime(df["READING_MONTH"])

df = df.sort_values(
    ["PIPELINE_CODE", "READING_MONTH"]
)

results = []

for pipeline, group in df.groupby("PIPELINE_CODE"):

    group = group.reset_index(drop=True)

    initial_thickness = group["AVG_WALL_THICKNESS"].iloc[0]
    final_thickness = group["AVG_WALL_THICKNESS"].iloc[-1]

    initial_corrosion = group["AVG_CORROSION_RATE"].iloc[0]
    final_corrosion = group["AVG_CORROSION_RATE"].iloc[-1]

    thickness_loss = initial_thickness - final_thickness
    corrosion_increase = final_corrosion - initial_corrosion

    results.append({
        "PIPELINE_CODE": pipeline,
        "FINAL_WALL_THICKNESS": final_thickness,
        "WALL_THICKNESS_LOSS": thickness_loss,
        "FINAL_CORROSION_RATE": final_corrosion,
        "CORROSION_RATE_INCREASE": corrosion_increase
    })

risk = pd.DataFrame(results)

# Normalize indicators so they can be compared
def normalize(series):
    minimum = series.min()
    maximum = series.max()

    if maximum == minimum:
        return pd.Series(0.5, index=series.index)

    return (series - minimum) / (maximum - minimum)

risk["CORROSION_SCORE"] = normalize(
    risk["FINAL_CORROSION_RATE"]
)

risk["THICKNESS_LOSS_SCORE"] = normalize(
    risk["WALL_THICKNESS_LOSS"]
)

# Exploratory screening priority index (0-100)
risk["SCREENING_PRIORITY_INDEX"] = (
    0.5 * risk["CORROSION_SCORE"] +
    0.5 * risk["THICKNESS_LOSS_SCORE"]
) * 100

# Rank pipelines for review
risk["REVIEW_PRIORITY"] = (
    risk["SCREENING_PRIORITY_INDEX"]
    .rank(method="dense", ascending=False)
    .astype(int)
)

risk = risk.sort_values("REVIEW_PRIORITY")

# Save results
risk.to_csv(
    "corrosion_risk_assessment.csv",
    index=False
)

print("\nPIPELINE CORROSION SCREENING RESULTS")
print(risk.round(3).to_string(index=False))

# Plot
plt.figure(figsize=(9, 5))

plt.bar(
    risk["PIPELINE_CODE"],
    risk["SCREENING_PRIORITY_INDEX"]
)

plt.title("Pipeline Corrosion Screening Priority")
plt.xlabel("Pipeline")
plt.ylabel("Screening Priority Index (0-100)")
plt.tight_layout()

plt.savefig("corrosion_risk_assessment.png")
plt.show()

print("\nRisk screening analysis completed!")
print("Saved: corrosion_risk_assessment.csv")
print("Saved: corrosion_risk_assessment.png")
