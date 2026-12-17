
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("Iris.csv")

# Remove ID column
df = df.drop("Id", axis=1)

# Display dataset information
print("Dataset Information:")
print(df.info())

# 1. Species distribution
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x="Species")
plt.title("Distribution of Iris Flower Species")
plt.xticks(rotation=15)
plt.show()

# 2. Sepal length comparison
plt.figure(figsize=(7, 5))
sns.boxplot(data=df, x="Species", y="SepalLengthCm")
plt.title("Sepal Length Comparison")
plt.show()

# 3. Petal length comparison
plt.figure(figsize=(7, 5))
sns.boxplot(data=df, x="Species", y="PetalLengthCm")
plt.title("Petal Length Comparison")
plt.show()

print("Data Visualization Completed Successfully!")
