
# Step 1: Import libraries
import pandas as pd
import pickle

from sklearn.metrics.pairwise import cosine_similarity

# Step 2: Load Dataset
df = pd.read_csv("Womens Clothing E-Commerce Reviews.csv")

# Step 3: Data Preprocessing
df.drop("Unnamed: 0", axis=1, inplace=True)

df["Title"] = df["Title"].fillna("No Title")
df["Review Text"] = df["Review Text"].fillna("No Review")
df["Division Name"] = df["Division Name"].fillna("Unknown")
df["Department Name"] = df["Department Name"].fillna("Unknown")
df["Class Name"] = df["Class Name"].fillna("Unknown")

df.drop_duplicates(inplace=True)
df.reset_index(drop=True, inplace=True)

# Step 4: Select Required Columns
df = df[
    [
        "Clothing ID",
        "Rating",
        "Age",
        "Recommended IND",
        "Department Name",
        "Class Name"
    ]
]

# Step 5: Create Product Rating Matrix
product_matrix = df.pivot_table(
    index="Clothing ID",
    columns="Rating",
    values="Recommended IND",
    aggfunc="count",
    fill_value=0
)

# Step 6: Calculate Cosine Similarity
similarity = cosine_similarity(product_matrix)

similarity_df = pd.DataFrame(
    similarity,
    index=product_matrix.index,
    columns=product_matrix.index
)

# Step 7: Create Product Summary
product_summary = df.groupby("Clothing ID").agg(
    Average_Rating=("Rating", "mean"),
    Total_Reviews=("Rating", "count")
)

product_summary = product_summary.sort_values(
    by="Average_Rating",
    ascending=False
)

# Step 8: Save Trained Model
model_data = {
    "similarity_df": similarity_df,
    "product_matrix": product_matrix,
    "product_summary": product_summary
}

with open("fashion_recommendation.pkl", "wb") as file:
    pickle.dump(model_data, file)

print("Fashion Recommendation Model Trained Successfully!")
print("Pickle File Saved Successfully!")
