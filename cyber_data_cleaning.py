# Cyber Incident Data Cleaning Project
# This program loads, cleans, analyses and visualises a cyber incident dataset.

import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv("Data/cyber_incidents.csv")

print("Original Dataset")
print(df)

print("\nMissing Values Before Cleaning")
print(df.isnull().sum())

print("\nDuplicate Rows Before Cleaning")
print(df.duplicated().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Standardise text columns
df["Incident_Type"] = df["Incident_Type"].str.strip().str.title()
df["Severity"] = df["Severity"].str.strip().str.title()
df["Status"] = df["Status"].str.strip().str.title()

# Fill missing text values
df["Incident_Type"] = df["Incident_Type"].fillna("Unknown")
df["Severity"] = df["Severity"].fillna("Unknown")

# Fill missing Days_To_Resolve with the average value
average_days = df["Days_To_Resolve"].mean()
df["Days_To_Resolve"] = df["Days_To_Resolve"].fillna(average_days)

# Save cleaned dataset
df.to_csv("Data/cleaned_cyber_incidents.csv", index=False)

print("\nCleaned Dataset")
print(df)

print("\nMissing Values After Cleaning")
print(df.isnull().sum())

print("\nDuplicate Rows After Cleaning")
print(df.duplicated().sum())

# Analysis 1: Incident type counts
incident_counts = df["Incident_Type"].value_counts()

print("\nIncident Type Counts")
print(incident_counts)

incident_counts.plot(kind="bar")
plt.title("Number of Cyber Incidents by Type")
plt.xlabel("Incident Type")
plt.ylabel("Number of Incidents")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("Charts/incident_type_chart.png")
plt.close()

# Analysis 2: Severity counts
severity_counts = df["Severity"].value_counts()

print("\nSeverity Counts")
print(severity_counts)

severity_counts.plot(kind="bar")
plt.title("Number of Cyber Incidents by Severity")
plt.xlabel("Severity")
plt.ylabel("Number of Incidents")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("Charts/severity_chart.png")
plt.close()

print("\nProject Summary")
print("Cleaned dataset saved as Data/cleaned_cyber_incidents.csv")
print("Incident type chart saved as Charts/incident_type_chart.png")
print("Severity chart saved as Charts/severity_chart.png")
print("Data cleaning and analysis completed.")