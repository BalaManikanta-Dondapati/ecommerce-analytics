E-commerce Analytics Project

Overview
Analyzed the Online Retail II dataset to understand sales patterns, customer behavior, and segment high-value customers.
Techniques used: Data Cleaning, EDA, RFM Analysis, Clustering.

Folder Structure
- data/: Raw & processed datasets
- notebooks/: EDA and RFM segmentation notebooks
- src/: Python scripts for cleaning

Steps
1. Data Cleaning -> removed duplicates, handled missing values, and processed the dataset
2. EDA -> explored revenue trends, top countries, and monthly sales patterns
3. RFM Analysis -> calculated Recency, Frequency, and Monetary metrics per customer
4. Customer Segmentation -> applied KMeans clustering to segment customers into meaningful groups

Insights
- Top 10 countries contribute the majority of revenue
- Peak revenue months show clear seasonality
- Cluster 0: High-value, frequent, and recent customers
- Cluster 3: Low-value, infrequent customers

Visualizations
- notebooks/images/top_countries.png
- notebooks/images/monthly_revenue.png
- notebooks/images/rfm_clusters.png

How to Run
1. Clone the repository:
   git clone <your-github-url>
   cd ecommerce-analytics
2. Create virtual environment & install dependencies:
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
3. Open notebooks in VS Code or browser and run cells step by step:
   - eda_online_retail.ipynb -> for EDA
   - rfm_segmentation.ipynb -> for RFM analysis and clustering

Tech Stack
Python, Pandas, Matplotlib, Seaborn, Plotly, Scikit-learn, Jupyter Notebook
