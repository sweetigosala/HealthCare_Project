
import os
import sys

from pyspark.sql import SparkSession
os.environ['Java_Home'] = "C:/Program Files/Java/jdk-21.0.8"
os.environ['SPARK_HOME'] = "C:/RevatureTraining/Week4 Spark/Sparks/.venv/Lib/site-packages/pyspark"
os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable
# Initialize Spark session
spark = SparkSession.builder \
    .appName("Data Cleaning") \
    .getOrCreate()

# Load CSV files into PySpark DataFrames
df1 = spark.read.csv("../Data/patient_clinical_treatment_data.csv", header=True, inferSchema=True)
df2 = spark.read.csv("../Data/Hospital patient.csv", header=True, inferSchema=True)

# Show the first few rows to inspect the data
df1.show()
df2.show()
df1.printSchema()
df2.printSchema()

#Cleaning the patient clinical treatment data
import pandas as pd
# Load patient_clinical_treatment_data dataset
Patient_data = pd.read_csv("../Data/patient_clinical_treatment_data.csv")
Patient_data = (
    Patient_data .drop(columns=[ 'diagnosis_date','hospitalization_days', 'recovery_time_weeks', 'readmission_within_1yr'], errors='ignore')
      .rename(columns={'patient_id': 'Patient_ID'})
      .dropna()
      .drop_duplicates()
)
# Save the cleaned file
Patient_data .to_csv("../Data/patient_clinical_treatment_data_final.csv", index=False)
print("Cleaned file saved as patient_clinical_treatment_data_final.csv")

#cleaning the hospital patient dataset
# Load your dataset
Hospital_data = pd.read_csv("../Data/Hospital patient.csv")
# Clean the dataset
Hospital_data = (
Hospital_data
      .dropna()
      .drop_duplicates()
)
# Save the cleaned version
Hospital_data.to_csv("../Data/Hospital_Patient_final.csv", index=False)
print(" Cleaned dataset saved as Hospital_Patient_final.csv")

#===============================================================================================================

joined_df = Patient_data.merge(
    Hospital_data,
    on="Patient_ID",
    how="inner",
    suffixes=("_clinical", "_hospital")
)

# 1 Average Total Cost per Disease Type
avg_cost_disease = (
    joined_df.groupby("disease_type")
    .agg(Avg_Treatment_Cost=("Total_Cost", "mean"),
         Patient_Count=("Patient_ID", "count"))
    .reset_index()
)
print("\nAverage Total Cost per Disease Type:")
print(avg_cost_disease.head())

#2 Top 3 Disease Types by Patient Volume
top_diseases = avg_cost_disease.sort_values(by="Patient_Count", ascending=False).head(3)
print("\nTop 3 Disease Types by Patient Volume:")
print(top_diseases)

#3 Identifies which diseases most often lead to hospital readmissions.
readmission_rate = (
    joined_df.groupby("disease_type")
    .agg(Readmission_Rate=("Readmission", lambda x: (x.str.lower() == "yes").mean() * 100))
    .reset_index()
)
print("\nReadmission Rate by Disease Type:")
print(readmission_rate.head())


# 4️ Survival Rate vs Satisfaction
joined_df["Survival_Flag"] = joined_df["survived"].apply(lambda x: 1 if x == 1 else 0)
survival_vs_satisfaction = (
    joined_df.groupby("Satisfaction")
    .agg(Survival_Rate=("Survival_Flag", lambda x: round(x.mean() * 100, 2)),
         Patient_Count=("Patient_ID", "count"))
    .reset_index()
)
print("\nSurvival Rate vs Satisfaction:")
print(survival_vs_satisfaction.head())

# 5 Cost and Outcome Comparison by Disease Stage
cost_outcome_stage = (
    joined_df.groupby("disease_stage")
    .agg(Avg_Cost=("Total_Cost", "mean"),
         Survival_Rate=("Survival_Flag", lambda x: round(x.mean() * 100, 2)))
    .reset_index()
)
print("\nCost and Outcome Comparison by Disease Stage:")
print(cost_outcome_stage.head())