import csv
import pandas as pd
import chromadb
from sentence_transformers import SentenceTransformer
model=SentenceTransformer("all-MiniLM-L6-v2")
file_path="data/flipkart_com-ecommerce_sample.csv"
print(pd.__version__)

#total_products=0
#missing_names=0
#missing_prices=0
#valid_products=0
#missing_description=0
#invalid_prices=0
# seen_ids=set()
# duplicate_ids=0


# with open(file_path, "r", encoding="utf-8") as file:

#     reader=csv.DictReader(file)

#     for row in reader:
#         total_products+=1

        #if not row["product_name"].strip():
           # missing_names+=1
        # if not row["discounted_price"].strip():
        #     missing_prices+=1
        #     continue
        # price=float(row["discounted_price"])
        # if price<=0:
        #     invalid_price+=1
        #     continue
            
        # valid_products+=1    
        #if not row["description"].strip():
           # missing_description+=1


   # print("Missing Product Names:", missing_names)
    #print("Misiing prices:",missing_prices)
    #print("Missing description:",missing_description).
    #print("Valid Products:", valid_products)
    #print("Invalid prices:",invalid_prices)
#         product_id=row["uniq_id"]
#         if product_id in seen_ids:
#             duplicate_ids+=1
#         else:
#             seen_ids.add(product_id)
# print("total product:",total_products) 
# print("unique product ids:",len(seen_ids))
# print("duplicate id:",duplicate_ids)


# data={
#     "product_id":[101,102,103],
#     "product_name":["HP Laptop", "Dell Laptop", "Lenovo Laptop"],
#     "price":[55000,60000,45000]
# }
# df=pd.DataFrame(data)
# print(df)
#df=pd.read_csv("data/flipkart_com-ecommerce_sample.csv")
# print(df.head())
# print(df.shape)
# print(df.info())
# print(df.isnull().sum())
# missing_percentage = (df.isnull().sum() / len(df)) * 100

# print(missing_percentage)
df=pd.read_csv("data/flipkart_com-ecommerce_sample.csv")
missing_price=df[df["retail_price"].isnull()]
print(missing_price[["product_name", "retail_price", "discounted_price"]])
print("Missing retail prices:", df["retail_price"].isnull().sum())
print("Missing discounted prices:",df["discounted_price"].isnull().sum())
both_missing = df[
    df["retail_price"].isnull() &
    df["discounted_price"].isnull()
]

print("Both prices missing:", len(both_missing))

df_clean=df.dropna(subset=["discounted_price"])

print("Original products:", len(df))
print("Products after cleaning:",len(df_clean))
print("Removed products:",len(df)-len(df_clean))

print("Missing description:", df_clean["description"].isnull().sum())

missing_desc=df_clean[df_clean["description"].isnull()]
print(missing_desc[["product_name","product_category_tree","description"]])

df_clean["description"]=df["description"].fillna(df["product_name"])
print("Missing description:",df_clean["description"].isnull().sum())

print("Duplicate product names:", df_clean["product_name"].duplicated().sum())

df_clean=df_clean[[
    "uniq_id",
    "product_name",
    "product_category_tree",
    "retail_price",
    "discounted_price",
    "description",
    "brand",
    "product_url",
    "image"
]]
print(df_clean.shape)
print(df_clean.head())

df_clean.to_csv("data/clean_products.csv", index=False)

df_saved=pd.read_csv("data/clean_products.csv")
print("Total products:", len(df_saved))
print(df_saved.head())

print(df_saved[[
    "product_name",
    "product_category_tree",
    "brand",
    "description"
]].head(1))

#product information combine krna

df_saved["product_text"]=(
    "Product: " +df_saved["product_name"].fillna("")+
    " | Category: "+ df_saved["product_category_tree"].fillna("")+
    " | Brand: "+ df_saved["brand"].fillna("")+
    " | Description: "+df_saved["description"].fillna("")
 )
print(df_saved["product_text"].iloc[0])


sample_text=df_saved["product_text"].iloc[0]

embedding=model.encode(sample_text)
print(embedding)
print("Embedding dimensions:", len(embedding))

product_texts=df_saved["product_text"].tolist()
print("Total product texts:",len(product_texts))

invalid_texts = [
    (i, text)
    for i, text in enumerate(product_texts)
    if not isinstance(text, str)
]

print("Invalid texts:", len(invalid_texts))
print("First 10 invalid values:", invalid_texts[:10])

# embedding=model.encode(
#     product_texts,
#     show_progress_bar=True
#  )
print("Embeddings shape:", embedding.shape)



client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(name="products")

print("ChromaDB connected successfully!")
print("Collection:", collection.name)
print("Existing products:", collection.count())



# for start in range(0, len(product_texts), 500):

#     end = start + 500

#     batch_texts = product_texts[start:end]

#     batch_embeddings = model.encode(batch_texts)

#     batch_ids = [
#         "flipkart_" + str(x)
#         for x in df_saved["uniq_id"].iloc[start:end]
#     ]

#     batch_metadatas = [
#         {"product_name": str(x)}
#         for x in df_saved["product_name"].iloc[start:end]
#     ]

#     collection.upsert(
#         ids=batch_ids,
#         documents=batch_texts,
#         embeddings=batch_embeddings.tolist(),
#         metadatas=batch_metadatas
#     )

#     print(f"Saved products: {min(end, len(product_texts))}/{len(product_texts)}")

# print("All products stored successfully!")
print("Total products in ChromaDB:", collection.count())

query= "laptop for programming with 16GB RAM"
max_price=50000
selected_brand="HP"
selected_category="Laptop"
query_embedding=model.encode(query)

print(query_embedding.shape)

results=collection.query(
    query_embeddings=[query_embedding.tolist()],
    n_results=20
)
print(results["ids"])
print(results["documents"])
for product in results["documents"][0]:
    print(product.split("|")[0])

print(results["distances"])    




print(collection.get(limit=1, include=["metadatas"]))

print(collection.get(
    ids=["flipkart_458c697fe5824552890b0e674cf5c109"],
    include=["metadatas"]
))
batch_metadatas = []

for _, row in df_saved.iterrows():
    batch_metadatas.append({
        "product_name": str(row["product_name"]),
        "brand": str(row["brand"]),
        "price": float(row["discounted_price"]),
        "category": str(row["product_category_tree"])
    })

print("Total metadata:", len(batch_metadatas))

for start in range(0, len(batch_metadatas), 500):
    batch_ids = [
        "flipkart_" + str(x)
        for x in df_saved["uniq_id"].iloc[start:start + 500]
    ]

    collection.update(
        ids=batch_ids,
        metadatas=batch_metadatas[start:start + 500]
    )

print("Metadata saved successfully!")

print(collection.get(
    ids=["flipkart_458c697fe5824552890b0e674cf5c109"],
    include=["metadatas"]
))
matched_products=[]

for i in range(len(results["metadatas"][0])):
    product = results["metadatas"][0][i]
    distance = results["distances"][0][i]

    if (
        product.get("price",0)<=max_price 
        and product.get("brand", "").lower()==selected_brand.lower()
        and selected_category.lower() in product.get("category", "").lower()
    ):
        matched_products.append({
            "Product:": product.get("product_name", product.get("name", "Unknown")),
            "Brand:":product.get("brand", "Not available"),
            "Price: ₹": product.get("price", "Not available"),
            "Distance:": round(distance, 4)
             
     })
print("matching products:",matched_products)        

print(df_saved["brand"].value_counts().head(20))
print("Dell products:", (df_saved["brand"].str.lower() == "dell").sum())

print("HP products:", (df_saved["brand"].str.lower() == "hp").sum())    