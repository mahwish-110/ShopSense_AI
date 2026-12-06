from dotenv import load_dotenv
from groq import Groq
import os
import json
from product_search import search_products

load_dotenv()

api_key=os.getenv("GROQ_API_KEY")

print("API key loaded:", api_key is not None)

client=Groq(api_key=api_key)
print("Groq connected successfully!")

query="laptop for programming with 16GB RAM"

products=search_products(
    query,
    500000,
    "HP",
    "Laptop"
)
print("Products received from chromaDB:", products)


product_text=json.dumps(products, indent=2)

print("Products in JSON format:")
print(product_text)

prompt=f"""
You are an e_commerce product recommendation assistant.

User request:
{query}

Availbale products from our data:
{product_text}

Instructions:
1. Recommend only products from the provided list.
2. Don not invent products specifiactions or features.
3. Clearly mention product name and price.
4. The user requested 16GB RAM. Check the product names carefully.
5. If products do not meeet the requested RAM requirement,
clearly inform the user.
6. Do not claim that a product has 16GB RAM when it has 4 GB RAM."""


response=client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role":"user",
         "content": prompt}
    ],
    temperature=0.2
)
print("AI Product Recommendation:")
print(response.choices[0].message.content)