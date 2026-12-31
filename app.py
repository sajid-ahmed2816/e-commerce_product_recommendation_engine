import joblib
import streamlit as st

from src.recommendation import search_products, get_recommendations

products = joblib.load("models/products.pkl")
tfidf = joblib.load("models/tfidf_vectorizer.pkl")
similarity_matrix = joblib.load("models/similarity_matrix.pkl")

# Page configuration
st.set_page_config(
    page_title="E-commerce Product Recommendation Engine",
    page_icon="🛍️",
    layout="wide"
)

# Application title
st.title("🛍️ E-commerce Product Recommendation Engine")

st.write(
  "Find products and discover similar items "
  "based on product information."
)

# Product search
st.subheader("Search Products")

query = st.text_input(
  "Enter product name",
  placeholder="e.g. Garmin, Samsung, Book..."
)

if query:
  search_results = search_products(products, query)

  if not search_results.empty:
    st.write(f"Found {len(search_results)} products")

    selected_product = st.selectbox(
      "Select a product",
      options=search_results["parent_asin"],
      format_func=lambda product_id: (
        search_results.loc[
          search_results["parent_asin"] == product_id,
          "title"
        ].iloc[0]
      )
    )
    
    st.subheader("Selected Product")

    selected_details = products[
      products["parent_asin"] == selected_product
    ].iloc[0]

    st.write("**Product:**", selected_details["title"])
    st.write("**Category:**", selected_details["category"])
    st.write("**Store:**", selected_details["store"])

    # Get similar products
    recommendations = get_recommendations(
      selected_product,
      products,
      similarity_matrix,
      top_n=5
    )

    st.subheader("Recommended Products")

    st.dataframe(
      recommendations,
      hide_index=True,
      column_config={
        "similarity_score": st.column_config.NumberColumn(
          "Similarity Score",
          format="%.3f"
        )
      }
    )
  else:
    st.warning("No matching products found.")