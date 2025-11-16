

import os
import shutil
from matplotlib import pyplot as plt
from HPA.Data_Clean  import avg_cost_disease,cost_outcome_stage,readmission_rate,survival_vs_satisfaction,top_diseases

# STEP 5: Save Outputs

output_dir = "../output-data"
os.makedirs(output_dir, exist_ok=True)

# Clean old outputs
for subdir in ["avg_cost_disease","top_diseases","readmission_rate", "survival_vs_satisfaction", "cost_outcome_stage"]:
    path = os.path.join(output_dir, subdir)
    if os.path.exists(path):
        shutil.rmtree(path)

# ==========================================
# STEP 6: Visualization
# ==========================================

# Plot 1: Average Cost by Disease Type
plt.figure(figsize=(8,5))
plt.bar(avg_cost_disease["disease_type"], avg_cost_disease["Avg_Treatment_Cost"], color='teal')
plt.xticks(rotation=45, ha="right")
plt.title("Average Treatment Cost by Disease Type")
plt.xlabel("Disease Type")
plt.ylabel("Avg Treatment Cost (₹)")
plt.tight_layout()
plt.show()


# top disease
plt.figure(figsize=(6,6))
plt.pie(
    top_diseases["Patient_Count"],
    labels=top_diseases["disease_type"],
    autopct="%1.1f%%",
    startangle=90,
    colors=plt.cm.Set2.colors
)
plt.title("Top 3 Disease Types by Patient Volume")
plt.tight_layout()
plt.show()


# plot 3: readmission
plt.figure(figsize=(9,5))
plt.plot(readmission_rate["disease_type"], readmission_rate["Readmission_Rate"], marker='o', linestyle='-', color='mediumvioletred')
plt.xticks(rotation=45, ha="right")
plt.title("Readmission Rate by Disease Type")
plt.xlabel("Disease Type")
plt.ylabel("Readmission Rate (%)")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()


# Plot 3: Survival Rate vs Satisfaction
plt.figure(figsize=(7,5))
plt.plot(survival_vs_satisfaction["Satisfaction"], survival_vs_satisfaction["Survival_Rate"], color='limegreen')
plt.title("Survival Rate vs Hospital Satisfaction")
plt.xlabel("Satisfaction Score")
plt.ylabel("Survival Rate (%)")
plt.tight_layout()
plt.show()

# Plot 4: Avg Cost vs Survival by Disease Stage
plt.figure(figsize=(7,5))
plt.scatter(cost_outcome_stage["Avg_Cost"], cost_outcome_stage["Survival_Rate"], color='purple')
plt.title("Avg Cost vs Survival Rate by Disease Stage")
plt.xlabel("Average Cost (₹)")
plt.ylabel("Survival Rate (%)")
plt.tight_layout()
plt.show()
