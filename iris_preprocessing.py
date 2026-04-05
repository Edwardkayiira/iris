import pandas as pd
from sklearn.preprocessing import LabelEncoder, MinMaxScaler, StandardScaler

# -------------------------------
# TASK 1: DATASET EXPLORATION
# -------------------------------

columns = [
    "sepal_length",
    "sepal_width",
    "petal_length",
    "petal_width",
    "species"
]

df = pd.read_csv("iris.data", names=columns)

print("\n===== DATASET EXPLORATION =====")

print("\nFirst 5 rows:")
print(df.head())

print("\nNumber of rows and columns:")
print(df.shape)

print("\nFeature names:")
print(df.columns)

print("\nLabel column:")
print("species")

print("\nData types:")
print(df.dtypes)


# -------------------------------
# TASK 2: IDENTIFY DATA ISSUES
# -------------------------------

print("\n===== DATA ISSUES CHECK =====")

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:")
print(df.duplicated().sum())

print("\nChecking incorrect data types:")
print(df.dtypes)

print("\nDataset statistics (used to observe possible outliers):")
print(df.describe())


# -------------------------------
# TASK 3: HANDLE MISSING VALUES
# -------------------------------

print("\n===== HANDLING MISSING VALUES =====")

# Strategy: Replace missing numeric values with mean
df.fillna(df.mean(numeric_only=True), inplace=True)

print("Missing values after handling:")
print(df.isnull().sum())


# -------------------------------
# TASK 4: ENCODE CATEGORICAL VARIABLES
# -------------------------------

print("\n===== ENCODING CATEGORICAL VARIABLES =====")

encoder = LabelEncoder()

df["species"] = encoder.fit_transform(df["species"])

print("\nEncoded dataset:")
print(df.head())


# -------------------------------
# TASK 5: FEATURE SCALING
# -------------------------------

print("\n===== FEATURE SCALING =====")

X = df.drop("species", axis=1)

# Normalization (Min-Max)
minmax = MinMaxScaler()
X_normalized = minmax.fit_transform(X)

print("\nNormalization applied (Min-Max Scaling)")

# Standardization (Z-score)
standard = StandardScaler()
X_standardized = standard.fit_transform(X)

print("Standardization applied (Z-score Scaling)")


# -------------------------------
# TASK 6: FEATURES AND LABELS
# -------------------------------

print("\n===== FEATURES AND LABEL =====")

X = df.drop("species", axis=1)
y = df["species"]

print("\nFeatures (X):")
print(X.head())

print("\nLabels (y):")
print(y.head())

print("\nExplanation:")
print("The 'species' column is the label because it represents the output we want the machine learning model to predict.")


print("\n===== PREPROCESSING COMPLETE =====")