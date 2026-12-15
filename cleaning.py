import pandas as pd
import numpy as np

print("Data Cleaning Project Started!")
print("Pandas version:", pd.__version__)
print("NumPy version:", np.__version__)
import os


file_path = os.path.join(
    os.path.dirname(__file__),
    "retail_store_inventory.csv"
)

df = pd.read_csv(file_path)

print("\nDataset Loaded Successfully!")


print(df.head())
import os

# Load the raw dataset
file_path = os.path.join(
    os.path.dirname(__file__),
    "retail_store_inventory.csv"
)

df = pd.read_csv(file_path)

print("\nDataset Loaded Successfully!")

# Display first 5 rows
print(df.head())
# Check missing values
print(df.isnull().sum())

# Check duplicate rows
print("Duplicate Rows:", df.duplicated().sum())

# Check dataset shape
print("Before Cleaning:", df.shape)
df = df.drop_duplicates()

print("After Removing Duplicates:", df.shape)
df.to_csv("cleaned_retail_inventory.csv", index=False)

print("Cleaned Dataset Saved Successfully!")
# Final Data Validation

print("Final Dataset Shape:", df.shape)

print("Missing Values:")
print(df.isnull().sum())

print("Duplicate Rows:", df.duplicated().sum())

print("Dataset Preview:")
print(df.head())

print("Data Cleaning Completed Successfully!")