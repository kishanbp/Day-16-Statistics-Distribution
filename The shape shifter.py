import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
np.random.seed(42)

heights = np.random.normal(loc=170, scale=10, size=1000)
df_heights = pd.DataFrame(heights, columns=["Height"])

mean_height = df_heights["Height"].mean()
median_height = df_heights["Height"].median()

print("\nHuman Heights (Normal Distribution)")
print("Mean:", mean_height)
print("Median:", median_height)

if mean_height > median_height:
    print("Skew: Right-Skewed")
elif mean_height < median_height:
    print("Skew: Left-Skewed")
else:
    print("Skew: Approximately Normal")

plt.figure(figsize=(8,5))
sns.histplot(df_heights["Height"], kde=True, bins=30)
plt.title("Histogram of Human Heights (Normal Distribution)")
plt.xlabel("Height")
plt.ylabel("Frequency")
plt.show()

incomes = np.random.exponential(scale=50000, size=1000)
df_income = pd.DataFrame(incomes, columns=["Income"])

mean_income = df_income["Income"].mean()
median_income = df_income["Income"].median()

print("\nHousehold Incomes (Right-Skewed Distribution)")
print("Mean:", mean_income)
print("Median:", median_income)

if mean_income > median_income:
    print("Skew: Right-Skewed")
elif mean_income < median_income:
    print("Skew: Left-Skewed")
else:
    print("Skew: Approximately Normal")

plt.figure(figsize=(8,5))
sns.histplot(df_income["Income"], kde=True, bins=30)
plt.title("Histogram of Household Incomes (Right-Skewed Distribution)")
plt.xlabel("Income")
plt.ylabel("Frequency")
plt.show()

scores = 100 - np.random.exponential(scale=10, size=1000)
df_scores = pd.DataFrame(scores, columns=["Score"])

# Keep scores between 0 and 100
df_scores["Score"] = df_scores["Score"].clip(0, 100)

mean_score = df_scores["Score"].mean()
median_score = df_scores["Score"].median()

print("\nTest Scores (Left-Skewed Distribution)")
print("Mean:", mean_score)
print("Median:", median_score)

if mean_score > median_score:
    print("Skew: Right-Skewed")
elif mean_score < median_score:
    print("Skew: Left-Skewed")
else:
    print("Skew: Approximately Normal")

plt.figure(figsize=(8,5))
sns.histplot(df_scores["Score"], kde=True, bins=30)
plt.title("Histogram of Test Scores (Left-Skewed Distribution)")
plt.xlabel("Score")
plt.ylabel("Frequency")
plt.show()
