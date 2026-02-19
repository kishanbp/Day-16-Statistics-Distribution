import numpy as np
import pandas as pd
np.random.seed(42)
data = np.random.normal(loc=70, scale=10, size=1000)
data = np.append(data, [120, 130, 20, 15])

df = pd.DataFrame(data, columns=["Value"])
mu = df["Value"].mean()
sigma = df["Value"].std()
print("Mean (μ):", mu)
print("Standard Deviation (σ):", sigma)
df["z_score"] = (df["Value"] - mu) / sigma
print("\nDataset with Z-scores:")
print(df.head())
outliers = df[np.abs(df["z_score"]) > 3]
print("\nOutliers where |Z| > 3:")
print(outliers)

print("\nNumber of Outliers Found:", len(outliers))
