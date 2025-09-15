#  Assignment: Data Analysis & Visualization with Pandas & Matplotlib

# Import required libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Task 1: Load and Explore the Dataset

try:
    # Load dataset (replace 'your_dataset.csv' with your file)
    df = pd.read_csv("iris.csv")

    print(" Dataset loaded successfully!\n")
except FileNotFoundError:
    print(" Error: Dataset file not found. Please check the filename and path.")
    exit()

# Display first few rows
print(" First 5 rows of the dataset:")
print(df.head(), "\n")

# Check dataset info
print(" Dataset Info:")
print(df.info(), "\n")

# Check for missing values
print(" Missing values per column:")
print(df.isnull().sum(), "\n")

# Fill or drop missing values
df = df.dropna()  # (Alternatively: df.fillna(value, inplace=True))

# Task 2: Basic Data Analysi

# Statistical summary
print(" Statistical Summary:")
print(df.describe(), "\n")

# Example grouping (change column names to match your dataset)
# E.g., if dataset has 'species' and 'sepal_length'
if "species" in df.columns and "sepal_length" in df.columns:
    grouped = df.groupby("species")["sepal_length"].mean()
    print(" Mean sepal length by species:")
    print(grouped, "\n")

# Task 3: Data Visualization

# Set seaborn style
sns.set(style="whitegrid")

# 1. Line chart (requires a time or index column)
if "date" in df.columns and "sales" in df.columns:
    df["date"] = pd.to_datetime(df["date"])
    df.set_index("date")["sales"].plot(kind="line", figsize=(8, 5))
    plt.title("Sales Over Time")
    plt.xlabel("Date")
    plt.ylabel("Sales")
    plt.show()

# 2. Bar chart (example: average sepal length per species)
if "species" in df.columns and "sepal_length" in df.columns:
    df.groupby("species")["sepal_length"].mean().plot(kind="bar", figsize=(6, 4))
    plt.title("Average Sepal Length per Species")
    plt.xlabel("Species")
    plt.ylabel("Average Sepal Length")
    plt.show()

# 3. Histogram (example: distribution of petal length)
if "petal_length" in df.columns:
    df["petal_length"].plot(kind="hist", bins=20, figsize=(6, 4))
    plt.title("Distribution of Petal Length")
    plt.xlabel("Petal Length")
    plt.show()

# 4. Scatter plot (sepal length vs. petal length)
if "sepal_length" in df.columns and "petal_length" in df.columns:
    df.plot(kind="scatter", x="sepal_length", y="petal_length", figsize=(6, 4))
    plt.title("Sepal Length vs Petal Length")
    plt.xlabel("Sepal Length")
    plt.ylabel("Petal Length")
    plt.show()

# Observations
print(" Observations:")
print("- Dataset loaded and cleaned successfully.")
print("- Summary statistics calculated.")
print("- Visualizations generated for data exploration.")
