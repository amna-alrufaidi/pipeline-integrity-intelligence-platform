
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Load data
df = pd.read_csv("export.csv")
df["READING_MONTH"] = pd.to_datetime(df["READING_MONTH"])

df = df.sort_values(
    ["PIPELINE_CODE", "READING_MONTH"]
).copy()

# 2. Detect deviations from each pipeline's corrosion trend
results = []

for pipeline, group in df.groupby("PIPELINE_CODE"):

    group = group.copy().reset_index(drop=True)

    x = np.arange(len(group))
    y = pd.to_numeric(
        group["AVG_CORROSION_RATE"],
        errors="coerce"
    ).to_numpy()

    # Fit a linear trend
    slope, intercept = np.polyfit(x, y, 1)
    predicted = slope * x + intercept

    # Calculate deviations from the trend
    residuals = y - predicted

    median_residual = np.median(residuals)
    mad = np.median(
        np.abs(residuals - median_residual)
    )

    # Robust threshold
    threshold = 3 * 1.4826 * mad

    if threshold == 0:
        threshold = 1e-10

    group["EXPECTED_CORROSION_RATE"] = predicted
    group["TREND_DEVIATION"] = residuals
    group["DEVIATION_THRESHOLD"] = threshold

    group["TREND_STATUS"] = np.where(
        np.abs(residuals - median_residual) > threshold,
        "POTENTIAL_ANOMALY",
        "NORMAL"
    )

    results.append(group)

# 3. Combine results
final_df = pd.concat(results, ignore_index=True)

# 4. Create summary
summary = final_df.groupby("PIPELINE_CODE").agg(
    TOTAL_READINGS=("TREND_STATUS", "count"),
    POTENTIAL_ANOMALIES=(
        "TREND_STATUS",
        lambda x: (x == "POTENTIAL_ANOMALY").sum()
    ),
    NORMAL_READINGS=(
        "TREND_STATUS",
        lambda x: (x == "NORMAL").sum()
    )
).reset_index()

# 5. Save reports
final_df.to_csv(
    "trend_anomaly_results.csv",
    index=False
)

summary.to_csv(
    "trend_anomaly_summary.csv",
    index=False
)

# 6. Plot corrosion trends and detected deviations
plt.figure(figsize=(12, 6))

for pipeline, group in final_df.groupby("PIPELINE_CODE"):
    plt.plot(
        group["READING_MONTH"],
        group["AVG_CORROSION_RATE"],
        marker="o",
        label=pipeline
    )

plt.title("Corrosion Rate Trends by Pipeline")
plt.xlabel("Reading Month")
plt.ylabel("Average Corrosion Rate")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("corrosion_trend_analysis.png")
plt.show()

print("\nTrend-based anomaly analysis completed!")
print(summary.to_string(index=False))
print("\nSaved: trend_anomaly_results.csv")
print("Saved: trend_anomaly_summary.csv")
print("Saved: corrosion_trend_analysis.png")
