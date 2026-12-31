import joblib

from fastapi import FastAPI, HTTPException
from src.recommendation import  search_products, get_recommendations

app = FastAPI(
  title="E-commerce Product Recommendation API",
  description="API for searching products and getting similar product recommendations.",
  version="1.0.0"
)

products = joblib.load("models/products.pkl")
tfidf = joblib.load("models/tfidf_vectorizer.pkl")
similarity_matrix = joblib.load( "models/similarity_matrix.pkl")

@app.get("/")
def home():
  return {
    "message": "E-commerce Product Recommendation API is running!"
  }

@app.get("/search")
def search(query: str):
  results = search_products(products, query)

  return {
    "total_results": len(results),
    "products": results.to_dict(orient="records")
  }
  
@app.get("/recommend/{product_id}")
def recommend(product_id: str, top_n: int = 5):

  if product_id not in products["parent_asin"].values:
    raise HTTPException(
      status_code=404,
      detail="Product not found"
    )

  if top_n < 1 or top_n > 10:
    raise HTTPException(
      status_code=400,
      detail="top_n must be between 1 and 10"
    )

  recommendations = get_recommendations(
    product_id,
    products,
    similarity_matrix,
    top_n=top_n
  )

  return {
    "product_id": product_id,
    "total_recommendations": len(recommendations),
    "recommendations": recommendations.to_dict(
      orient="records"
    )
  }