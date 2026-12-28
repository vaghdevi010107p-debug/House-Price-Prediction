import streamlit as st
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_absolute_error

st.set_page_config(page_title="House Price Predictor", page_icon="🏠", layout="wide")
st.title("🏠 House Price Prediction")
st.write("predict estimated house price")
@st.cache_data
def load_data():
     return pd.read_csv("house_price_data.csv")
@st.cache_resource
def train_model(data):
      X = data.drop(columns=["Price_INR"])
      y = data["Price_INR"]
      numeric_features = ["Area_sqft", "Bedrooms", "Bathrooms", "Age_years", "Floor"]
      categorical_features = ["Location"]
      numeric_pipeline = Pipeline([("imputer", SimpleImputer(strategy="median"))])
      categorical_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore")),
    ])
      preprocessor = ColumnTransformer([
        ("num", numeric_pipeline, numeric_features),
        ("cat", categorical_pipeline, categorical_features),
    ])
      model = Pipeline([("preprocessor", preprocessor), ("regressor", LinearRegression())])
      X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
      model.fit(X_train, y_train)
      predictions = model.predict(X_test)
      return model, r2_score(y_test, predictions), mean_absolute_error(y_test, predictions)
try:
    data = load_data()
    model, score, mae = train_model(data)

    left, right = st.columns(2)
    left.metric("Dataset records", f"{len(data):,}")
    right.metric("Model R² score", f"{score:.2%}")

    st.subheader("Enter House Details")
    c1, c2, c3 = st.columns(3)
    with c1:
        area = st.number_input("Area (sq. ft.)", min_value=200, max_value=10000, value=1200, step=50)
        bedrooms = st.number_input("Bedrooms", min_value=1, max_value=10, value=2)
    with c2:
        bathrooms = st.number_input("Bathrooms", min_value=1, max_value=10, value=2)
        location = st.selectbox("Location", sorted(data["Location"].unique()))
    with c3:
        age = st.number_input("House age (years)", min_value=0, max_value=100, value=5)
        floor = st.number_input("Floor", min_value=0, max_value=50, value=1)

    input_data = pd.DataFrame([{
        "Area_sqft": area, "Bedrooms": bedrooms, "Bathrooms": bathrooms,
        "Location": location, "Age_years": age, "Floor": floor,
    }])
    if st.button("Predict House Price", type="primary"):
        st.session_state["predicted_price"] = float(model.predict(input_data)[0])
        st.session_state["predicted_input"] = input_data

    if "predicted_price" in st.session_state:
        predicted_price = st.session_state["predicted_price"]
        st.success(f"Estimated House Price: ₹{predicted_price:,.0f}")
        st.caption("This is an educational estimate based on the supplied synthetic dataset, not a real property valuation.")
        st.subheader("Your House Compared with Dataset")
        comparison = data[["Area_sqft", "Price_INR"]].copy()
        comparison["Record"] = "Dataset"
        new_house = pd.DataFrame({
            "Area_sqft": [st.session_state["predicted_input"].iloc[0]["Area_sqft"]],
            "Price_INR": [predicted_price], "Record": ["Your estimate"],
        })
        comparison = pd.concat([comparison, new_house], ignore_index=True)
        st.scatter_chart(comparison, x="Area_sqft", y="Price_INR", color="Record", size=50,
                         use_container_width=True)

    st.subheader("Dataset Graphs")
    graph_left, graph_right = st.columns(2)
    with graph_left:
        st.caption("Price distribution across all dataset records")
        price_bins = pd.cut(data["Price_INR"], bins=20)
        price_counts = price_bins.value_counts().sort_index()
        price_counts.index = price_counts.index.map(
            lambda interval: f"₹{interval.left / 100000:.1f}–{interval.right / 100000:.1f}L"
        )
        st.bar_chart(price_counts, x_label="Price range", y_label="Number of houses")
    with graph_right:
        st.caption("Average price by location")
        location_prices = data.groupby("Location", as_index=False)["Price_INR"].mean()
        st.bar_chart(location_prices, x="Location", y="Price_INR", x_label="Location",
                     y_label="Average price (₹)")
    st.caption("Area and price for every house in the dataset")
    st.scatter_chart(data, x="Area_sqft", y="Price_INR", use_container_width=True,
                     x_label="Area (sq. ft.)", y_label="Price (₹)")

    st.subheader("Dataset Preview")
    st.dataframe(data.head(20), use_container_width=True)
    st.subheader("Model Evaluation")
    st.write(f"**Mean Absolute Error (MAE):** ₹{mae:,.0f}")
    st.write(f"**R² Score:** {score:.3f}")
    st.download_button("Download dataset CSV", data.to_csv(index=False), "house_price_data.csv", "text/csv")

except FileNotFoundError:
    st.error("house_price_data.csv not found. Keep the CSV file in the same folder as app.py.")



      
      
        
      
     
