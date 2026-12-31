
# Step 1: Import Libraries
import streamlit as st
import pandas as pd
import pickle

# Step 2: Page Configuration
st.set_page_config(
    page_title="Style Finder | Fashion AI",
    page_icon="👗",
    layout="wide"
)

# Step 3: Custom Design
st.markdown("""
<style>
.stApp {
    background-color: #f7f5f2;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #28233d;
}

.sub-title {
    color: #777184;
    font-size: 16px;
}

.product-card {
    background-color: white;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #e8e3ed;
    margin-bottom: 12px;
}

.product-name {
    color: #28233d;
    font-size: 20px;
    font-weight: bold;
}

.metric-card {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #e8e3ed;
    text-align: center;
}

div.stButton > button {
    background-color: #6c4ab6;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 20px;
    font-weight: bold;
}

div.stButton > button:hover {
    background-color: #50348e;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# Step 4: Load Pickle Model
with open("fashion_recommendation.pkl", "rb") as file:
    model_data = pickle.load(file)

similarity_df = model_data["similarity_df"]
product_matrix = model_data["product_matrix"]
product_summary = model_data["product_summary"]

# Step 5: Sidebar
st.sidebar.markdown("# 👗 STYLE FINDER")
st.sidebar.caption("AI Fashion Recommendation")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Home",
        "Find Recommendations",
        "Product Analytics"
    ]
)

st.sidebar.markdown("---")
st.sidebar.info(
    "Discover similar fashion products "
    "using Cosine Similarity."
)

# Step 6: Home Page
if page == "Home":

    st.markdown(
        '<p class="main-title">STYLE FINDER 👗</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="sub-title">Your personal AI-powered fashion discovery platform.</p>',
        unsafe_allow_html=True
    )

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            f"""
            <div class="metric-card">
                <h2>{len(product_matrix)}</h2>
                <p>Fashion Products</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            f"""
            <div class="metric-card">
                <h2>{len(product_summary)}</h2>
                <p>Product Profiles</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            """
            <div class="metric-card">
                <h2>AI</h2>
                <p>Recommendation Engine</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("## ✨ Explore Fashion")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="product-card">
            <h3>🔍 Smart Recommendations</h3>
            <p>Find similar fashion products based on
            customer rating patterns.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="product-card">
            <h3>📊 Product Analytics</h3>
            <p>Explore average ratings and total
            customer reviews.</p>
        </div>
        """, unsafe_allow_html=True)

# Step 7: Recommendation Page
elif page == "Find Recommendations":

    st.markdown(
        '<p class="main-title">FIND YOUR STYLE ✨</p>',
        unsafe_allow_html=True
    )

    st.write(
        "Select a product ID to discover similar fashion products."
    )

    product_ids = similarity_df.index.tolist()

    selected_id = st.selectbox(
        "Select Fashion Product ID",
        product_ids,
        index=product_ids.index(1078)
        if 1078 in product_ids else 0
    )

    number = st.slider(
        "Number of Recommendations",
        min_value=1,
        max_value=10,
        value=5
    )

    if st.button("✨ Discover Similar Products"):

        scores = similarity_df[selected_id]

        similar_products = scores.sort_values(
            ascending=False
        )

        similar_products = similar_products[
            similar_products.index != selected_id
        ].head(number)

        st.markdown("---")

        st.success(
            f"Recommendations generated for Product ID: {selected_id}"
        )

        if selected_id in product_summary.index:

            details = product_summary.loc[selected_id]

            col1, col2 = st.columns(2)

            col1.metric(
                "Average Rating",
                f"{details['Average_Rating']:.2f} / 5 ⭐"
            )

            col2.metric(
                "Total Reviews",
                int(details["Total_Reviews"])
            )

        st.markdown("## 💜 Recommended Fashion Products")

        for pid, score in similar_products.items():

            if pid in product_summary.index:

                rating = product_summary.loc[
                    pid, "Average_Rating"
                ]

                reviews = product_summary.loc[
                    pid, "Total_Reviews"
                ]

            else:
                rating = 0
                reviews = 0

            st.markdown(
                f"""
                <div class="product-card">
                    <p class="product-name">
                        👗 Product ID: {pid}
                    </p>
                    <p>⭐ Average Rating: {rating:.2f} / 5</p>
                    <p>📝 Total Reviews: {int(reviews)}</p>
                    <p>💜 Similarity Score: {score:.2%}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

# Step 8: Product Analytics Page
elif page == "Product Analytics":

    st.markdown(
        '<p class="main-title">PRODUCT INSIGHTS 📊</p>',
        unsafe_allow_html=True
    )

    st.write(
        "Analyze fashion products using customer review information."
    )

    st.markdown("---")

    st.markdown("## 🏆 Top 10 Fashion Products")

    top_products = product_summary.head(10).copy()

    top_products.index.name = "Product ID"

    st.dataframe(
        top_products.style.format({
            "Average_Rating": "{:.2f}",
            "Total_Reviews": "{:.0f}"
        }),
        use_container_width=True
    )

    st.markdown("## ⭐ Average Product Rating")

    st.bar_chart(
        top_products["Average_Rating"]
    )

    st.markdown("## 📝 Total Product Reviews")

    st.bar_chart(
        top_products["Total_Reviews"]
    )

    st.markdown("---")

    st.markdown("### 📌 Model Information")

    st.write("**Algorithm:** Cosine Similarity")
    st.write("**Technique:** Item-Based Product Similarity")
    st.write("**Dataset:** Women's Clothing E-Commerce Reviews")
    st.write("**Recommendation Type:** Fashion Product Recommendation")

# Step 9: Footer
st.markdown("---")

st.markdown(
    """
    <center>
        <p style="color:gray;">
            STYLE FINDER | AI Fashion Recommendation System
        </p>
    </center>
    """,
    unsafe_allow_html=True
)
