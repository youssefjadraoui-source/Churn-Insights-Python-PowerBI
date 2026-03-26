# ==============================
# 📌 IMPORT LIBRARIES
# ==============================
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==============================
# 📌 LOAD DATA
# ==============================
df = pd.read_csv(r"C:\Users\Dell\Desktop\projet 1\WA_Fn-UseC_-Telco-Customer-Churn.csv")


# ==============================
# 📌 DATA CLEANING
# ==============================
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
df = df.dropna()
df["Churn"] = df["Churn"].map({"Yes": 1, "No": 0})
df = df.drop_duplicates()

# ==============================
# 📌 DATA OVERVIEW
# ==============================
print("Churn Rate:")
print(df["Churn"].value_counts(normalize=True))

# ==============================
# 📊 EDA
# ==============================

# Churn by Contract
contract_churn = df.groupby("Contract")["Churn"].mean()

# Churn by Internet Service
internet_churn = df.groupby("InternetService")["Churn"].mean()

# Churn by Payment Method
payment_churn = df.groupby("PaymentMethod")["Churn"].mean()

# ==============================
# 📈 VISUALIZATION
# ==============================

# 1. Stacked Bar Chart
df.groupby(["Contract","Churn"])["Churn"].count().unstack().plot(kind='bar', stacked=True)
plt.title("Churn by Contract Type")
plt.show()

# 2. Churn Rate by Contract
contract_churn.plot(kind='bar')
plt.title("Churn Rate by Contract")
plt.ylabel("Churn Rate")
plt.show()

# 3. Internet Service vs Churn
sns.countplot(x='InternetService', hue='Churn', data=df)
plt.title("Internet Service vs Churn")
plt.show()

# 4. Monthly Charges vs Churn
sns.boxplot(x='Churn', y='MonthlyCharges', data=df)
plt.title("Monthly Charges vs Churn")
plt.show()

# 5. Scatter Plot
sns.scatterplot(x='MonthlyCharges', y='TotalCharges', data=df)
plt.title("Monthly vs Total Charges")
plt.show()

# ==============================
# 📤 EXPORT DATA FOR POWER BI
# ==============================
df.to_csv("clean_churn.csv", index=False)