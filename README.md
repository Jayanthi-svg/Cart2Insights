# Cart2Insights – E-Commerce Data Analysis & Interactive Dashboard

## Project Overview

Cart2Insights is an end-to-end E-commerce Data Analysis project built using the Olist E-commerce dataset.

The project focuses on analyzing sales performance, customer behavior, product categories, seller performance, delivery efficiency, and customer satisfaction.

It uses Python, SQL, MySQL, and Streamlit to transform raw e-commerce data into meaningful business insights through data analysis and an interactive dashboard.

## Objectives

- Analyze overall e-commerce sales and revenue.
- Understand customer purchasing behavior.
- Identify top-performing products and sellers.
- Evaluate delivery performance and delays.
- Analyze customer reviews and satisfaction.
- Build an interactive dashboard to visualize business insights.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data analysis and processing |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| MySQL | Database management |
| SQL | Data querying and analysis |
| SQLAlchemy | Database connectivity |
| Streamlit | Interactive dashboard |
| Plotly | Interactive charts |
| Jupyter Notebook | Exploratory data analysis |
| VS Code | Development environment |

## Project Workflow

1. Data Collection
2. Data Cleaning and Preprocessing
3. Exploratory Data Analysis (EDA)
4. Univariate Analysis
5. Bivariate Analysis
6. Multivariate Analysis
7. Trend Analysis
8. Correlation Analysis
9. Statistical Analysis
10. SQL Analysis
11. Interactive Streamlit Dashboard
12. Business Insights and Recommendations

## Dataset

The project uses the Olist Brazilian E-Commerce Public Dataset.

The dataset contains information about:

- Customers
- Orders
- Order Items
- Payments
- Products
- Sellers
- Reviews
- Geolocation

## Key Analysis Areas

### 1. Sales Analysis
- Total revenue
- Monthly sales trends
- Revenue by product category
- Top-selling products
- Sales by customer location

### 2. Customer Analysis
- Customer distribution by state
- Top customers by spending
- New vs. repeat customers
- Customer purchasing behavior

### 3. Product and Seller Analysis
- Best-performing product categories
- Top sellers by revenue
- Seller performance
- Product category performance

### 4. Delivery Analysis
- Average delivery time
- On-time vs. delayed deliveries
- Delivery performance by state

### 5. Customer Experience
- Review score distribution
- Reviews by product category
- Delivery performance vs. customer satisfaction

## SQL Concepts Covered

- SELECT and WHERE
- ORDER BY
- GROUP BY
- HAVING
- Aggregate functions
- INNER JOIN and LEFT JOIN
- Subqueries
- Common Table Expressions (CTEs)
- Window Functions

## Dashboard

The Streamlit dashboard provides interactive visualizations and business performance metrics.

Dashboard sections:

- Business Overview
- Sales Analysis
- Customer Analysis
- Seller & Product Analysis
- Delivery Analysis
- Customer Experience

## Project Structure

```text
Cart2Insights/
│
├── dataset/
│
├── notebooks/
│   └── EDA.ipynb
│
├── streamlit/
│   └── app.py
│
├── database.py
├── .gitignore
├── requirements.txt
└── README.md
```

*Update the folder structure above to match your actual project files.*

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Cart2Insights.git
```

### 2. Navigate to the project folder

```bash
cd Cart2Insights
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure MySQL connection

Update your database connection settings in `database.py`.

Do not publish your database password or other credentials.

### 5. Run the Streamlit dashboard

```bash
streamlit run streamlit/app.py
```

## Key Outcomes

This project demonstrates how data analysis and SQL can be used to understand e-commerce business performance, identify customer trends, evaluate delivery efficiency, and generate actionable business insights.

## Jayanthi S

**Cart2Insights – E-Commerce Data Analysis Project**

Developed as part of the HCL GUVI Data Science Program.