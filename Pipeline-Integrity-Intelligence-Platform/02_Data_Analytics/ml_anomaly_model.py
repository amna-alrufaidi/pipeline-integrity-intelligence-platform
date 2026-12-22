
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import IsolationForest
from sklearn.impute import SimpleImputer

# 1. Load data
df = pd.read_csv("export.csv")
df["READING_MONTH"] = pd.to_datetime(df["READING_MONTH"])
df = df.sort_values(["PIPELINE_CODE", "READING_MONTH"])

features = [
    "AVG_WALL_THICKNESS",
    "AVG_CORROSION_RATE",
    "AVG_TEMPERATURE",
    "AVG_PRESSURE"
]

for col in features:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# 2. Detect anomalies separately per pipeline
df["ML_ANOMALY"] = "NORMAL"
df["ANOMALY_SCORE"] = 0.0

for pipeline in df["PIPELINE_CODE"].unique():

    mask = df["PIPELINE_CODE"] == pipeline
    X = df.loc[mask, features]

    imputer = SimpleImputer(strategy="median")
    X_clean = imputer.fit_transform(X)

    model = IsolationForest(
        n_estimators=100,
        contamination=0.10,
        random_state=42
    )

    model.fit(X_clean)

    predictions = model.predict(X_clean)
    scores = -model.decision_function(X_clean)

    df.loc[mask, "ML_ANOMALY"] = [
        "ANOMALY" if p == -1 else "NORMAL"
        for p in predictions
    ]

    df.loc[mask, "ANOMALY_SCORE"] = scores

# 3. Create summary
summary = df.groupby("PIPELINE_CODE").agg(
    TOTAL_READINGS=("ML_ANOMALY", "count"),
    ANOMALIES=("ML_ANOMALY", lambda x: (x == "ANOMALY").sum()),
    NORMAL_READINGS=("ML_ANOMALY", lambda x: (x == "NORMAL").sum()),
    AVG_CORROSION_RATE=("AVG_CORROSION_RATE", "mean"),
    AVG_WALL_THICKNESS=("AVG_WALL_THICKNESS", "mean")
).reset_index()

print("\nPIPELINE ANOMALY SUMMARY")
print(summary.to_string(index=False))

# 4. Save detailed results
df.to_csv("improved_ml_results.csv", index=False)
summary.to_csv("improved_pipeline_summary.csv", index=False)

# 5. Investigate anomalies
anomalies = df[df["ML_ANOMALY"] == "ANOMALY"].copy()

anomalies.to_csv(
    "improved_anomaly_investigation.csv",
    index=False
)

print("\nANOMALY INVESTIGATION")
print(anomalies.to_string(index=False))

# 6. Visualize results
df["ML_ANOMALY"].value_counts().plot(
    kind="bar",
    title="Anomaly Detection by Pipeline"
)

plt.ylabel("Number of Readings")
plt.tight_layout()
plt.savefig("improved_anomaly_chart.png")
plt.show()

print("\nImproved analysis completed successfully!")
