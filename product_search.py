import chromadb
from sentence_transformers import SentenceTransformer

#load the embedding model

model=SentenceTransformer("all-MiniLM-L6-v2")

#connect to existing chromadb

client=chromadb.PersistentClient(path="./chroma_db")
collection=client.get_collection(name="products")

print("ChromaDB connected successfully!")
print("Total products:",collection.count())

def search_products(query,max_price,selected_brand,selected_category):

    #convert user query into embedding
    query_embedding=model.encode(query)

    #search similar product in chromadb
    results=collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=20
    )
    matched_products = []

    for i in range(len(results["metadatas"][0])):

        product = results["metadatas"][0][i]
        distance = results["distances"][0][i]

        if (
            product.get("price", 0) <= max_price
            and product.get("brand", "").lower() == selected_brand.lower()
            and selected_category.lower() in product.get("category", "").lower()
        ):
            matched_products.append({
                "product_name": product.get("product_name", "Unknown"),
                "brand": product.get("brand", "Not available"),
                "price": product.get("price", 0),
                "distance": round(distance, 4)
            })

    return matched_products


if __name__ == "__main__":

    products = search_products(
        "laptop for programming with 16GB RAM",
        50000,
        "HP",
        "Laptop"
    )

    print("Matching products:", products)


    