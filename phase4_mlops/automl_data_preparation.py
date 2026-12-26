# 1. Import Pandas library
import pandas as pd
# Read the original dataset
df = pd.read_csv("Dataset/Raw/consumer_electronics_sales_data.csv")
# Display the dataset - Top ones
print(df.head())
# Check/verify the dataset size
print("Total records:", len(df))
print("Total columns:", len(df.columns))


# 2. Select the required features and target
ml_df = df[[
    "ProductCategory", "ProductBrand", "ProductPrice", "CustomerAge",
    "CustomerGender", "PurchaseFrequency", "CustomerSatisfaction",
    "PurchaseIntent"
]].copy()
# Verify the selected dataset
print(ml_df.head())
print("Total records:", len(ml_df))
print("Total columns:", len(ml_df.columns))


# 3. Check for missing values
print(ml_df.isnull().sum())


# 4. Check the distribution of the target variable
print("Class counts:")
print(ml_df["PurchaseIntent"].value_counts())
# Calculate class percentages
print("Class percentages:")
print(ml_df["PurchaseIntent"].value_counts(normalize=True) * 100)



# 5. Import the group-aware splitting method
from sklearn.model_selection import GroupShuffleSplit
# Purpose of using group shuffle split rather than train test split is because group shuffle splits records by groups ensuring the same group does not appear in both datasets 
# rather than randomly spliting individual records (Train test split) and it is also mentioned in the brief.
# Configure an 80:20 split
splitter = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=20)
# Split the data using product IDs
train_index, val_index = next(splitter.split(ml_df, groups=df["ProductID"]))
# Create training and validation datasets
train_df = ml_df.iloc[train_index].copy()
val_df = ml_df.iloc[val_index].copy()
# Display the dataset sizes
print("Training records:", len(train_df))
print("Validation records:", len(val_df))



# 6. Retrieve product IDs from both datasets
train_ids = set(df.iloc[train_index]["ProductID"])
val_ids = set(df.iloc[val_index]["ProductID"])
# Check for overlapping product IDs
print("Overlapping product IDs:", len(train_ids & val_ids))



# 7. Check class balance in the training dataset
print("Training class percentages:")
print(train_df["PurchaseIntent"].value_counts(normalize=True) * 100)
# Normalize is used to return relative frequencies
# Check class balance in the validation dataset
print("Validation class percentages:")
print(val_df["PurchaseIntent"].value_counts(normalize=True) * 100)
# It is to check whether both datasets retain a similar class distribution to the original dataset


# 8. Import required libraries
import os
import shutil
# Create the training folder
os.makedirs("automl_train", exist_ok=True)
# Copy the CSV into the folder
shutil.copy("automl_train.csv", "automl_train")
# Create the MLTable file
with open("automl_train/MLTable", "w") as file:
    file.write("""paths:
  - file: ./automl_train.csv
transformations:
  - read_delimited:
      delimiter: ","
      header: all_files_same_headers
      infer_column_types: true
""")
# Compress the folder
shutil.make_archive("automl_train", "zip", "automl_train")


# 9. Create the validation folder
os.makedirs("automl_validation", exist_ok=True)
# Copy the CSV into the folder
shutil.copy("automl_validation.csv", "automl_validation")
# Create the MLTable file
with open("automl_validation/MLTable", "w") as file:
    file.write("""paths:
  - file: ./automl_validation.csv
transformations:
  - read_delimited:
      delimiter: ","
      header: all_files_same_headers
      infer_column_types: true
""")
# Compress the folder
shutil.make_archive("automl_validation", "zip", "automl_validation")


# 10. Export training and validation datasets
train_df.to_csv("automl_train.zip")
val_df.to_csv("automl_validation.zip")
print("Datasets exported successfully")

