🛍️ ShopSense AI

AI-Powered Product Recommendation System

ShopSense AI is an AI-powered product recommendation system that helps users find relevant products based on their search queries, preferences, brand, category, and budget.

It uses Semantic Search, Vector Database, and Large Language Models (LLMs) to provide relevant product recommendations.

✨ Features

Semantic Product Search: Finds products based on the meaning of the user's query.

AI-Powered Recommendations: Uses Groq LLM to generate recommendations.

Price Filtering: Filter products according to budget.

Brand Filtering: Search products by brand.

Category Filtering: Select a preferred product category.

Interactive Interface: Simple and user-friendly Streamlit application.

Product Information: Displays product names, brands, and prices.

🛠️ Technologies Used

Python

Pandas

Sentence Transformers

ChromaDB

Groq API

Streamlit

Hugging Face

📂 Project Structure

ShopSense_AI/
│
├── data/
│   ├── flipkart_com-ecommerce_sample.csv
│   └── clean_products.csv
│
├── chroma_db/
│
├── read_dataset.py
├── product_search.py
├── llm.py
├── streamlitapp.py
├── requirements.txt
├── .gitignore
└── README.md

⚙️ Installation and Setup

1. Clone the repository

git clone https://github.com/mahwish-110/ShopSense_AI.git

2. Navigate to the project folder

cd ShopSense_AI

3. Create a virtual environment

python -m venv venv

4. Activate the virtual environment

For Windows:

venv\Scripts\activate

5. Install dependencies

pip install -r requirements.txt

6. Configure the Groq API key

Create a .env file in the project root directory and add:

GROQ_API_KEY=your_groq_api_key_here

Replace the placeholder with your own Groq API key.

7. Prepare the vector database

Run the dataset processing script to create the ChromaDB product collection:

python read_dataset.py

8. Run the application

streamlit run streamlitapp.py

The application will open in your browser.

🧠 How It Works

Product data is loaded from the Flipkart e-commerce dataset.

Data is cleaned and prepared for processing.

Sentence Transformers convert product information into numerical embeddings.

ChromaDB stores the embeddings for semantic search.

User queries are converted into embeddings to find relevant products.

Filters refine the search results based on user preferences.

Groq LLM generates recommendations using the matched products.

📊 Dataset

This project uses a sample Flipkart e-commerce dataset containing product details such as product names, brands, categories, descriptions, and prices.

👩‍💻 Author

Alina Abbas
B.Tech – Computer Science and Engineering (AI & ML)

⭐ If you find this project interesting, feel free to explore the repository!