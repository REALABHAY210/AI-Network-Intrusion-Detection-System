import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load your dataset
df = pd.read_csv(r"C:\Users\Abhay Partap singh\Desktop\INTEL_final\uploads\NF-UNSW-NB15.csv")

# DROP non-numeric columns (IP addresses)
df = df.drop(columns=["IPV4_SRC_ADDR", "IPV4_DST_ADDR"])

# Select target column
TARGET_COL = "Attack"

# Heatmap only on numeric data
plt.figure(figsize=(12,7))
sns.heatmap(df.corr(numeric_only=True), annot=False, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

# Attack distribution
plt.figure(figsize=(10,5))
df[TARGET_COL].value_counts().plot(kind='bar', color='skyblue')
plt.title("Attack Class Distribution")
plt.xlabel("Attack Type")
plt.ylabel("Count")
plt.show()

# Feature distribution examples
df["IN_BYTES"].plot(kind='hist', bins=40, figsize=(8,4))
plt.title("IN_BYTES Distribution")
plt.show()
