# E-commerce Product Recommendation Engine

A Machine Learning-based Content-Based Recommendation System that recommends similar e-commerce products using **TF-IDF Vectorization** and **Cosine Similarity**.

## Project Overview

This project analyzes product information and recommends similar products based on their textual features.

It uses product titles, categories, store information, and descriptions to calculate product similarity. Users can search for products through a Streamlit interface and view the Top 5 similar product recommendations with similarity scores.

The project also provides a FastAPI backend with REST API endpoints for product search and recommendations.

## Live Applications

| Component | URL |
|---|---|
| Streamlit Application | https://ecomprdrecommeng.streamlit.app/ |
| FastAPI Backend | https://e-commerce-product-recommendation-e.vercel.app/ |
| Swagger Documentation | https://e-commerce-product-recommendation-e.vercel.app/docs |

## Features

- Public e-commerce product dataset.
- Data cleaning and preprocessing.
- Product feature extraction.
- TF-IDF text vectorization.
- Cosine similarity calculation.
- Content-based product recommendations.
- Search products by name.
- Display selected product details.
- Generate Top 5 similar product recommendations.
- Display similarity scores.
- FastAPI REST endpoints.
- Interactive Streamlit interface.
- Swagger API documentation.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- TF-IDF Vectorizer
- Cosine Similarity
- Joblib
- FastAPI
- Uvicorn
- Streamlit
- Git & GitHub

## Dataset

**Dataset:** Amazon Products Sample Dataset

**Source:** Hugging Face Datasets

**License:** Apache License 2.0

The dataset contains 2,000 product records and 13 columns.

Important product fields include:

- `parent_asin`
- `title`
- `description`
- `category`
- `store`
- `price`
- `average_rating`
- `features`

**Note:** The dataset does not provide a separate brand column. The `store` field is used as available store/brand-related information during feature preparation.

Dataset page: [Add the original Hugging Face dataset URL]

## Machine Learning Workflow

### 1. Data Loading and Understanding

- Loaded the product dataset from a Parquet file.
- Examined dataset dimensions, columns, and data types.
- Checked missing values and duplicate product identifiers.

### 2. Data Cleaning and Preprocessing

- Converted array-based text fields into readable text.
- Handled missing store information.
- Prepared product information for text processing.
- Created a combined text feature using product title, category, store, and description.
- Excluded product identifiers from recommendation features.

### 3. TF-IDF Vectorization

Used Scikit-learn's `TfidfVectorizer` to convert product text into numerical feature vectors.

Generated TF-IDF matrix:

- Rows: 2,000 products
- Features: 38,553

### 4. Cosine Similarity

Calculated cosine similarity between product vectors to measure textual similarity between products.

Generated similarity matrix:

- Dimensions: 2,000 × 2,000

### 5. Recommendation Generation

Created a recommendation function that:

1. Finds the selected product.
2. Retrieves its similarity scores.
3. Sorts products by similarity in descending order.
4. Excludes the selected product itself.
5. Returns the Top 5 similar products.

### 6. Model and Data Serialization

Saved the processed product data, TF-IDF vectorizer, and similarity matrix using Joblib.

The deployed applications use the saved product data and similarity matrix to generate recommendations without recalculating the entire similarity matrix for every request.

## Project Structure

```text
e-commerce-product-recommendation-engine/
│
├── data/
│   └── train-00000-of-00001.parquet
│
├── models/
│   ├── products.pkl
│   ├── tfidf_vectorizer.pkl
│   └── similarity_matrix.pkl
│
├── notebooks/
│   └── e_com_prdct_recom_eng.ipynb
│
├── src/
│   └── recommendation.py
│
├── app.py
├── main.py
├── requirements.txt
├── vercel.json
└── README.md
```

## Running the Project Locally

### 1. Clone the Repository

```bash
git clone https://github.com/sajid-ahmed2816/e-commerce-product-recommendation-engine.git
```

```bash
cd e-commerce-product-recommendation-engine
```

### 2. Create a Virtual Environment

```bash
py -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
py -m pip install -r requirements.txt
```

Install Streamlit if it is not already included:

```bash
py -m pip install streamlit
```

### 4. Run the Streamlit Application

```bash
py -m streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

### 5. Run the FastAPI Backend

Open another terminal and run:

```bash
py -m uvicorn main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

## FastAPI Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/search?query=Garmin` | Search products by title |
| GET | `/recommend/{product_id}?top_n=5` | Get similar product recommendations |

### Example API Requests

**Search Products**

```text
GET /search?query=Garmin
```

**Get Recommendations**

```text
GET /recommend/B07BJ7ZZL7?top_n=5
```

The recommendation endpoint returns product information and similarity scores.

### API Testing

The FastAPI endpoints were tested using the interactive Swagger documentation.

[Open Swagger UI](https://e-commerce-product-recommendation-e.vercel.app/docs)

## Deployment

The project is deployed using:

- **Streamlit Community Cloud:** Streamlit application.
- **Vercel:** FastAPI backend.

The Streamlit interface currently loads its saved product data and similarity matrix directly. The FastAPI backend is separately deployed and exposes its own recommendation endpoints.

## Screenshots

Add screenshots of the working application below:

### 1. Product Search

`![Product Search](screenshots/product-search.png)`

### 2. Product Details and Recommendations

`![Recommendations](screenshots/product-recommendations.png)`

### 3. FastAPI Swagger Documentation

`![Swagger Documentation](screenshots/swagger-docs.png)`

## Key Learning Outcomes

- Understanding content-based recommendation systems.
- Working with real-world e-commerce product data.
- Data cleaning and feature preparation.
- Text vectorization using TF-IDF.
- Measuring similarity using Cosine Similarity.
- Building reusable recommendation functions.
- Developing interactive applications using Streamlit.
- Creating REST APIs using FastAPI.
- Testing APIs through Swagger.
- Deploying machine learning applications.