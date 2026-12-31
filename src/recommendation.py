import pandas as pd

def search_products(products, query):
  results = products[
    products["title"].str.contains(
      query,
      case=False,
      na=False
    )
  ];

  return results[["parent_asin", "title", "category", "store"]]

def get_recommendations(
    product_id,
    products,
    similarity_matrix,
    top_n=5
):
    # Find the product index
    product_indices = pd.Series(
        products.index,
        index=products["parent_asin"]
    )

    product_idx = product_indices[product_id]

    # Get similarity scores
    similarity_scores = list(
        enumerate(similarity_matrix[product_idx])
    )

    # Sort scores in descending order
    similarity_scores = sorted(
        similarity_scores,
        key=lambda x: x[1],
        reverse=True
    )

    # Exclude selected product itself
    similarity_scores = [
        item for item in similarity_scores
        if item[0] != product_idx
    ]

    # Select Top N products
    top_products = similarity_scores[:top_n]

    recommended_indices = [
        item[0] for item in top_products
    ]

    recommendations = products.iloc[recommended_indices][
        ["parent_asin", "title", "category", "store"]
    ].copy()

    recommendations["similarity_score"] = [
        item[1] for item in top_products
    ]

    return recommendations