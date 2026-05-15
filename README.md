# Retail Customer Behavior Analysis Dashboard

## Overview
A comprehensive, interactive dashboard built to analyze and visualize the customer behavior and operational performance of a Brazilian E-Commerce company. The project serves as a portfolio piece demonstrating end-to-end data processing, SQL querying, and data storytelling capabilities.

## Business Problem
E-commerce businesses generate massive amounts of data daily. Turning this raw data into actionable insights is crucial for strategic decision making. This dashboard provides a consolidated view of key business metrics like revenue growth, customer satisfaction, delivery efficiency, and top-performing categories to help stakeholders identify growth opportunities and logistical bottlenecks.

## Dataset Overview
The dataset used is the Olist Brazilian E-Commerce Dataset from Kaggle. It contains information on 100k orders from 2016 to 2018 made at multiple marketplaces in Brazil.

We loaded 8 distinct tables into our local SQLite database:
- `orders`: Core order details including status and timestamps.
- `order_items`: Specific products purchased within an order, pricing, and freight values.
- `customers`: Customer geographic data and unique identifiers.
- `payments`: Payment methods, installments, and transaction values.
- `products`: Product dimensions, weight, and category.
- `sellers`: Seller geographic data.
- `reviews`: Customer feedback scores and comments.
- `category_translation`: Maps Portuguese product category names to English.

## Tech Stack
- **Python**: Core programming language.
- **SQLite**: Local database storage and SQL querying.
- **Pandas**: Data manipulation and loading.
- **Streamlit**: Web application framework for the dashboard UI.
- **Plotly**: Interactive data visualizations.

## How to Run

1. **Clone the repository** (if applicable) and navigate to the project root.
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Build the Database**:
   Make sure all CSVs are placed in the `data/` directory, then run:
   ```bash
   python src/load_data.py
   ```
4. **Launch the Dashboard**:
   ```bash
   streamlit run app.py
   ```

## Key Findings
- **Revenue Spikes**: Significant revenue peaks occurred during late 2017, strongly correlating with Black Friday and holiday shopping trends.
- **Top Categories**: Health & Beauty and Watches/Gifts are the most lucrative product categories, driving the highest total revenue.
- **Customer Concentration**: A massive majority of the customer base resides in the state of São Paulo (SP), presenting an opportunity for targeted regional marketing.
- **Payment Preferences**: Credit cards are overwhelmingly the most popular payment method among customers.
- **Delivery Bottlenecks**: Late delivery rates saw a sharp increase in early 2018, indicating potential logistical strain as order volumes scaled.

## Screenshots

*(Placeholder for screenshots of the dashboard. Add your images here once the app is running!)*

![Business Overview](path/to/screenshot1.png)
![Revenue Analysis](path/to/screenshot2.png)
