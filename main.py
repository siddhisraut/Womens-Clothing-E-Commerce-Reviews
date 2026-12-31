
# Step 1: Import libraries
import pickle
import pandas as pd

from fastapi import FastAPI
from pydantic import BaseModel

# Step 2: Create FastAPI App
app = FastAPI(
    title="Fashion Recommendation System",
    description="Product Recommendation using Cosine Similarity",
    version="1.0"
)

# Step 3: Load Pickle File
with open("fashion_recommendation.pkl", "rb") as file:
    model_data = pickle.load(file)

similarity_df = model_data["similarity_df"]
product_matrix = model_data["product_matrix"]
product_summary = model_data["product_summary"]

# Step 4: Create Input Schema
class ProductInput(BaseModel):
    product_id: int

# Step 5: Home API
@app.get("/")
def home():
    return {
        "message": "Fashion Recommendation API is Running Successfully"
    }

# Step 6: Product Recommendation API
@app.post("/recommend")
def recommend_products(data: ProductInput):

    product_id = data.product_id

    if product_id not in similarity_df.index:
        return {
            "message": "Product ID not found"
        }

    scores = similarity_df[product_id]

    similar_products = scores.sort_values(
        ascending=False
    )

    recommendations = []

    for pid, score in similar_products.items():

        if pid != product_id:

            recommendations.append({
                "Product ID": int(pid),
                "Similarity Score": round(float(score), 2)
            })

        if len(recommendations) == 5:
            break

    return {
        "Input Product ID": product_id,
        "Recommended Products": recommendations
    }

# Step 7: Product Summary API
@app.get("/top-products")
def top_products():

    top_10 = product_summary.head(10)

    result = []

    for product_id, row in top_10.iterrows():

        result.append({
            "Product ID": int(product_id),
            "Average Rating": round(float(row["Average_Rating"]), 2),
            "Total Reviews": int(row["Total_Reviews"])
        })

    return {
        "Top 10 Fashion Products": result
    }
