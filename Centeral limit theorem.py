import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

np.random.seed(42)
population = np.random.exponential(scale=50000, size=100000)
df_population = pd.DataFrame(population, columns=["Income"])
print("Original Population Statistics")
print("Mean:", df_population["Income"].mean())
print("Median:", df_population["Income"].median())
print("Standard Deviation:", df_population["Income"].std())
plt.figure(figsize=(8,5))
sns.histplot(df_population["Income"], bins=50, kde=True)
plt.title("Original Skewed Population Distribution")
plt.xlabel("Income")
plt.ylabel("Frequency")
plt.show()
sample_means = []
for i in range(1000):
    sample = np.random.choice(population, size=30, replace=False)
    sample_means.append(np.mean(sample))
df_means = pd.DataFrame(sample_means, columns=["Sample Mean"])
print("\nSample Means Distribution Statistics")
print("Mean of Sample Means:", df_means["Sample Mean"].mean())
print("Standard Deviation of Sample Means:", df_means["Sample Mean"].std())
plt.figure(figsize=(8,5))
sns.histplot(df_means["Sample Mean"], bins=30, kde=True)
plt.title("Distribution of 1,000 Sample Means (n=30)")
plt.xlabel("Sample Mean")
plt.ylabel("Frequency")
plt.show()
