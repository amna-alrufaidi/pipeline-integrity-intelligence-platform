
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load data exported from Oracle
df = pd.read_csv("export.csv")

# 2. Prepare data
df["READING_MONTH"] = pd.to_datetime(df["READING_MONTH"])

numeric_columns = [
    "AVG_WALL_THICKNESS",
    "AVG_CORROSION_RATE",
    "AVG_TEMPERATURE",
    "AVG_PRESSURE"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# 3. Basic data analysis
print("DATASET OVERVIEW")
print(df.info())

print("\nFIRST 5 RECORDS")
print(df.head())

print("\nSTATISTICAL SUMMARY")
print(df[numeric_columns].describe())

# 4. Pipeline performance summary
summary = df.groupby("PIPELINE_CODE").agg(
    TOTAL_READINGS=("TOTAL_READINGS", "sum"),
    AVG_WALL_THICKNESS=("AVG_WALL_THICKNESS", "mean"),
    AVG_CORROSION_RATE=("AVG_CORROSION_RATE", "mean"),
    AVG_TEMPERATURE=("AVG_TEMPERATURE", "mean"),
    AVG_PRESSURE=("AVG_PRESSURE", "mean")
)

print("\nPIPELINE ANALYTICS SUMMARY")
print(summary.round(3))

# 5. Corrosion rate comparison
summary["AVG_CORROSION_RATE"].plot(
    kind="bar",
    title="Average Corrosion Rate by Pipeline",
    ylabel="Corrosion Rate",
    xlabel="Pipeline"
)

plt.tight_layout()
plt.savefig("corrosion_comparison.png")
plt.show()

# 6. Wall thickness trend
for pipeline in df["PIPELINE_CODE"].unique():
    pipeline_data = df[df["PIPELINE_CODE"] == pipeline]

    plt.plot(
        pipeline_data["READING_MONTH"],
        pipeline_data["AVG_WALL_THICKNESS"],
        marker="o",
        label=pipeline
    )

plt.title("Pipeline Wall Thickness Trends")
plt.xlabel("Month")
plt.ylabel("Average Wall Thickness (mm)")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("wall_thickness_trends.png")
plt.show()

print("\nData analytics completed successfully!")

import pandas as pd
import matplotlib.pyplot as plt

# 1. Load AI results
results = pd.read_csv("ml_anomaly_results.csv")

# 2. Identify anomaly column
possible_columns = [
    "ANOMALY_STATUS",
    "ANOMALY_FLAG",
    "ML_ANOMALY",
    "ANOMALY"
]

anomaly_col = next(
    (col for col in possible_columns if col in results.columns),
    None
)

if anomaly_col is None:
    raise ValueError(
        f"Anomaly column not found. Available columns: {list(results.columns)}"
    )

# 3. Count normal and anomalous readings
values = results[anomaly_col].astype(str).str.upper()

anomaly_mask = (
    values.isin(["ANOMALY", "TRUE", "-1", "YES"])
)

results["ANALYSIS_STATUS"] = "NORMAL"
results.loc[anomaly_mask, "ANALYSIS_STATUS"] = "ANOMALY"

print("\n===== AI ANOMALY SUMMARY =====")
print(results["ANALYSIS_STATUS"].value_counts())

# 4. Analyze anomalies by pipeline
pipeline_summary = (
    results.groupby("PIPELINE_CODE")["ANALYSIS_STATUS"]
    .value_counts()
    .unstack(fill_value=0)
)

print("\n===== ANOMALIES BY PIPELINE =====")
print(pipeline_summary)

# 5. Save reports
pipeline_summary.to_csv("pipeline_anomaly_summary.csv")
results.to_csv("final_anomaly_report.csv", index=False)

# 6. Create chart
results["ANALYSIS_STATUS"].value_counts().plot(
    kind="bar",
    title="Normal vs Anomalous Readings"
)

plt.xlabel("Reading Classification")
plt.ylabel("Number of Readings")
plt.tight_layout()
plt.savefig("anomaly_summary.png")
plt.show()

print("\nReports and chart saved successfully!")