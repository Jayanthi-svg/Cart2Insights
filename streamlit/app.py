import streamlit as st
import pandas as pd
import plotly.express as px

from database import run_query

st.set_page_config(
    page_title="Cart2Insights",
    page_icon="🛒",
    layout="wide"
)

st.title("🛒 Cart2Insights")
st.subheader("E-commerce Analytics Dashboard")

#streamlit run streamlit/app.py  
# Sidebar navigation
section = st.sidebar.selectbox(
    "Choose Dashboard",
    [
        "Business Overview",
        "Sales Analysis",
        "Customer Analysis",
        "Seller & Product Analysis",
        "Delivery Analysis",
        "Customer Experience"
    ]
)

# 1. BUSINESS OVERVIEW
if section == "Business Overview":

    st.header("Business Overview")

    query = """
    SELECT
        (SELECT SUM(payment_value) FROM payments) AS revenue,
        (SELECT COUNT(DISTINCT order_id) FROM orders) AS total_orders,
        (SELECT COUNT(DISTINCT customer_unique_id) FROM customers) AS customers,
        (SELECT COUNT(DISTINCT seller_id) FROM sellers) AS sellers,
        (SELECT AVG(review_score) FROM reviews) AS avg_review,
        (SELECT SUM(payment_value) / COUNT(DISTINCT order_id)
         FROM payments) AS avg_order_value
    """

    df = run_query(query)

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Revenue", f"₹{df['revenue'][0]:,.2f}")
    col2.metric("Total Orders", f"{df['total_orders'][0]:,}")
    col3.metric("Total Customers", f"{df['customers'][0]:,}")

    col4, col5, col6 = st.columns(3)

    col4.metric("Total Sellers", f"{df['sellers'][0]:,}")
    col5.metric("Average Order Value", f"₹{df['avg_order_value'][0]:,.2f}")
    col6.metric("Average Review Score", round(df['avg_review'][0], 2))


# 2. SALES ANALYSIS
elif section == "Sales Analysis":

    st.header("Sales Analysis")

    st.subheader("Monthly Revenue")

    query = """
    WITH monthly_sales AS (
        SELECT
            DATE_FORMAT(o.order_purchase_timestamp, '%%Y-%%m') AS month,
            SUM(p.payment_value) AS revenue
        FROM orders o
        JOIN payments p ON o.order_id = p.order_id
        GROUP BY month
    )
    SELECT * FROM monthly_sales
    ORDER BY month
    """

    df = run_query(query)

    st.plotly_chart(
        px.line(df, x='month', y='revenue', markers=True),
        use_container_width=True
    )

    st.subheader("Revenue by Product Category")

    query = """
    SELECT
        p.product_category_name,
        SUM(oi.price) AS revenue
    FROM order_items oi
    JOIN products p ON oi.product_id = p.product_id
    GROUP BY p.product_category_name
    ORDER BY revenue DESC
    LIMIT 10
    """

    df = run_query(query)

    st.plotly_chart(
        px.bar(df, x='product_category_name', y='revenue'),
        use_container_width=True
    )

    st.subheader("Top-Selling Products")

    query = """
    SELECT
        product_id,
        COUNT(*) AS units_sold
    FROM order_items
    GROUP BY product_id
    ORDER BY units_sold DESC
    LIMIT 10
    """

    df = run_query(query)
    st.dataframe(df, use_container_width=True)

    st.subheader("Sales by Location")

    query = """
    SELECT
        c.customer_state,
        SUM(oi.price) AS sales
    FROM orders o
    JOIN customers c ON o.customer_id = c.customer_id
    JOIN order_items oi ON o.order_id = oi.order_id
    GROUP BY c.customer_state
    ORDER BY sales DESC
    """

    df = run_query(query)

    st.plotly_chart(
        px.bar(df, x='customer_state', y='sales'),
        use_container_width=True
    )


# 3. CUSTOMER ANALYSIS
elif section == "Customer Analysis":

    st.header("Customer Analysis")

    st.subheader("Customer Distribution")

    query = """
    SELECT customer_state, COUNT(*) AS total_customers
    FROM customers
    GROUP BY customer_state
    ORDER BY total_customers DESC
    """

    df = run_query(query)

    st.plotly_chart(
        px.bar(df, x='customer_state', y='total_customers'),
        use_container_width=True
    )

    st.subheader("Top Customers by Spending")

    query = """
    SELECT
        c.customer_unique_id,
        SUM(p.payment_value) AS spending
    FROM customers c
    JOIN orders o ON c.customer_id = o.customer_id
    JOIN payments p ON o.order_id = p.order_id
    GROUP BY c.customer_unique_id
    ORDER BY spending DESC
    LIMIT 10
    """

    df = run_query(query)
    st.dataframe(df, use_container_width=True)

    st.subheader("Repeat vs New Customers")

    query = """
    SELECT
        CASE
            WHEN order_count > 1 THEN 'Repeat Customer'
            ELSE 'New Customer'
        END AS customer_type,
        COUNT(*) AS total_customers
    FROM (
        SELECT
            c.customer_unique_id,
            COUNT(DISTINCT o.order_id) AS order_count
        FROM customers c
        JOIN orders o ON c.customer_id = o.customer_id
        GROUP BY c.customer_unique_id
    ) AS customer_orders
    GROUP BY customer_type
    """

    df = run_query(query)

    st.plotly_chart(
        px.pie(df, names='customer_type', values='total_customers'),
        use_container_width=True
    )


# 4. SELLER & PRODUCT ANALYSIS
elif section == "Seller & Product Analysis":

    st.header("Seller & Product Analysis")

    st.subheader("Top Sellers")

    query = """
    SELECT
        seller_id,
        SUM(price) AS seller_revenue
    FROM order_items
    GROUP BY seller_id
    ORDER BY seller_revenue DESC
    LIMIT 10
    """

    df = run_query(query)

    st.plotly_chart(
        px.bar(df, x='seller_id', y='seller_revenue'),
        use_container_width=True
    )

    st.subheader("Product Category Performance")

    query = """
    SELECT
        p.product_category_name,
        COUNT(*) AS products_sold,
        SUM(oi.price) AS revenue
    FROM order_items oi
    JOIN products p ON oi.product_id = p.product_id
    GROUP BY p.product_category_name
    ORDER BY revenue DESC
    LIMIT 10
    """

    df = run_query(query)
    st.dataframe(df, use_container_width=True)

    st.subheader("Seller Ratings")

    query = """
    SELECT
        oi.seller_id,
        AVG(r.review_score) AS average_rating
    FROM order_items oi
    JOIN reviews r ON oi.order_id = r.order_id
    GROUP BY oi.seller_id
    ORDER BY average_rating DESC
    LIMIT 10
    """

    df = run_query(query)

    st.plotly_chart(
        px.bar(df, x='seller_id', y='average_rating'),
        use_container_width=True
    )


# 5. DELIVERY ANALYSIS
elif section == "Delivery Analysis":

    st.header("Delivery Analysis")

    st.subheader("Average Delivery Time")

    query = """
    SELECT
        AVG(
            TIMESTAMPDIFF(
                DAY,
                order_purchase_timestamp,
                order_delivered_customer_date
            )
        ) AS average_delivery_days
    FROM orders
    WHERE order_status = 'delivered'
    """

    df = run_query(query)

    st.metric(
        "Average Delivery Time",
        f"{df['average_delivery_days'][0]:.2f} days"
    )

    st.subheader("On-Time vs Delayed Orders")

    query = """
    SELECT
        CASE
            WHEN order_delivered_customer_date <= order_estimated_delivery_date
            THEN 'On Time'
            ELSE 'Delayed'
        END AS delivery_status,
        COUNT(*) AS total_orders
    FROM orders
    WHERE order_status = 'delivered'
    GROUP BY delivery_status
    """

    df = run_query(query)

    st.plotly_chart(
        px.pie(df, names='delivery_status', values='total_orders'),
        use_container_width=True
    )

    st.subheader("Delivery Performance by Location")

    query = """
    SELECT
        c.customer_state,
        AVG(
            TIMESTAMPDIFF(
                DAY,
                o.order_purchase_timestamp,
                o.order_delivered_customer_date
            )
        ) AS delivery_days
    FROM orders o
    JOIN customers c ON o.customer_id = c.customer_id
    WHERE o.order_status = 'delivered'
    GROUP BY c.customer_state
    ORDER BY delivery_days
    """

    df = run_query(query)

    st.plotly_chart(
        px.bar(df, x='customer_state', y='delivery_days'),
        use_container_width=True
    )


# 6. CUSTOMER EXPERIENCE
elif section == "Customer Experience":

    st.header("Customer Experience")

    st.subheader("Review Score Distribution")

    query = """
    SELECT
        review_score,
        COUNT(*) AS total_reviews
    FROM reviews
    GROUP BY review_score
    ORDER BY review_score
    """

    df = run_query(query)

    st.plotly_chart(
        px.bar(df, x='review_score', y='total_reviews'),
        use_container_width=True
    )

    st.subheader("Reviews by Product Category")

    query = """
    SELECT
        p.product_category_name,
        AVG(r.review_score) AS average_rating
    FROM reviews r
    JOIN order_items oi ON r.order_id = oi.order_id
    JOIN products p ON oi.product_id = p.product_id
    GROUP BY p.product_category_name
    ORDER BY average_rating DESC
    LIMIT 10
    """

    df = run_query(query)

    st.plotly_chart(
        px.bar(df, x='product_category_name', y='average_rating'),
        use_container_width=True
    )

    st.subheader("Delivery Performance vs Review Score")

    query = """
    SELECT
        CASE
            WHEN o.order_delivered_customer_date <= o.order_estimated_delivery_date
            THEN 'On Time'
            ELSE 'Delayed'
        END AS delivery_status,
        AVG(r.review_score) AS average_rating
    FROM orders o
    JOIN reviews r ON o.order_id = r.order_id
    WHERE o.order_status = 'delivered'
    GROUP BY delivery_status
    """

    df = run_query(query)

    st.plotly_chart(
        px.bar(df, x='delivery_status', y='average_rating'),
        use_container_width=True
    )