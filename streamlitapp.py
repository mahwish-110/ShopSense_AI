import streamlit as st
from product_search import search_products
from dotenv import load_dotenv
from groq import Groq
import os
import json

load_dotenv()
api_key=os.getenv("GROQ_API_KEY")
client=Groq(api_key=api_key)

st.set_page_config(
    page_title="ShopSense_AI",
    page_icon="🛍️",
    layout="wide"
)

st.title("🛍️ ShopSense AI")
st.subheader("AI-Powered Product Recommendation System ")

st.write("Find the right products based on your needs and bidget.")

st.divider()
st.header("Find Your Product")

query=st.text_input(
    "What product are you looking for?",
    placeholder="Example:Laptop for programming with 16GB RAM"
)

max_price=st.number_input(
    "Maximum Budget(rs)",
    min_value=0,
    value=50000,
    step=1000
)


selected_brand=st.selectbox(
    "Select Brand",
    ["HP", "Dell","Lenovo","Apple","Samsung"]
)
selected_category=st.selectbox(
    "Selected Category",
    ["Laptop","Mobile","Camera","Home Appliance"]
)
search_button=st.button("Search Products")

if search_button:
    if not query.strip():
        st.warning("Please enter a product search query.")
    else:
        products=search_products(
            query,
            max_price,
            selected_brand,
            selected_category

        )
        st.subheader("Matching Products")

        if products:
            for product in products:
                st.write("Product:",product["product_name"])
                st.write("Brand:",product["brand"])
                st.write("price: rs", product["price"])
                st.divider()

            product_text=json.dumps(products, indent=2)

            prompt=f"""
                You are an e-commerce product recommendation assistant.

                User request:{query}
                Available products:{product_text}
                Instructions:
                1. Recommend only products from this list.
                2. Do not invent product specifications.
                3. Mention product name and price.
                4. Check whether products meet the user's requirements.
                5. If the requested specification is not met,
                   clearly explain why.
                   """

            with st.spinner("AI is generating recommendaions..."):
                response=client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=[
                        {
                            "role": "user",
                            "content":prompt
                         }
                        ],
                        temperature=0.2
                    )
                st.subheader("AI Product Recommendation")
                st.write(response.choices[0].message.content)
        else:
            st.info("No matching products found.")





