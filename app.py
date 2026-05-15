import streamlit as st
from src import queries
from src import charts

# layout configuration
st.set_page_config(page_title="Olist Retail Analytics", layout="wide")

# sidebar navigation and information
st.sidebar.title("Olist Retail Analytics")
page = st.sidebar.selectbox(
    "Navigation",
    ["Business Overview", "Revenue Analysis", "Customer Insights", "Operations & Delivery"]
)
st.sidebar.markdown("---")
st.sidebar.caption("Data Source: Olist Brazilian E-Commerce Dataset (Kaggle)")

def format_currency(value):
    return f"R$ {value:,.2f}"

# routing to different pages
if page == "Business Overview":
    st.title("Business Overview")
    
    # fetch all the high level metrics
    total_rev = queries.get_total_revenue()
    total_ords = queries.get_total_orders()
    total_custs = queries.get_total_customers()
    
    # calculate average order value
    avg_order_val = total_rev / total_ords if total_ords else 0
    
    # fetch delivery and repeat customer stats
    delivery_df = queries.get_average_delivery_time()
    avg_delivery = delivery_df['avg_delivery_days'].iloc[0]
    
    repeat_df = queries.get_repeat_customer_rate()
    repeat_rate = repeat_df['repeat_rate_percentage'].iloc[0]

    # layout the KPI cards in a grid
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total Revenue", format_currency(total_rev))
        st.metric("Average Order Value", format_currency(avg_order_val))
        
    with col2:
        st.metric("Total Orders", f"{total_ords:,}")
        st.metric("Average Delivery Time", f"{avg_delivery:.1f} days")
        
    with col3:
        st.metric("Total Customers", f"{total_custs:,}")
        st.metric("Repeat Customer Rate", f"{repeat_rate:.2f}%")

elif page == "Revenue Analysis":
    st.title("Revenue Analysis")
    
    # plot revenue trend
    st.subheader("Monthly Revenue Trend")
    rev_trend_df = queries.get_monthly_revenue_trend()
    st.plotly_chart(charts.plot_monthly_revenue_trend(rev_trend_df), use_container_width=True)
    st.caption("Revenue peaked significantly around late 2017, likely aligning with Black Friday sales events.")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Top Categories")
        top_cat_df = queries.get_top_categories_revenue()
        st.plotly_chart(charts.plot_top_categories(top_cat_df), use_container_width=True)
        st.caption("Health and beauty along with watches are the strongest performing product categories.")
        
    with col2:
        st.subheader("Average Order Value")
        aov_df = queries.get_average_order_value_over_time()
        st.plotly_chart(charts.plot_avg_order_value_over_time(aov_df), use_container_width=True)
        st.caption("The average amount spent per order has remained relatively stable with minor fluctuations.")

elif page == "Customer Insights":
    st.title("Customer Insights")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Customer Distribution")
        state_df = queries.get_customer_state_distribution()
        st.plotly_chart(charts.plot_customer_state_distribution(state_df), use_container_width=True)
        st.caption("São Paulo (SP) holds the vast majority of our customer base.")
        
        st.subheader("Review Scores")
        review_df = queries.get_review_score_distribution()
        st.plotly_chart(charts.plot_review_score_distribution(review_df), use_container_width=True)
        st.caption("Most customers are highly satisfied, giving 5-star ratings on their orders.")
        
    with col2:
        st.subheader("Payment Methods")
        payment_df = queries.get_payment_type_distribution()
        st.plotly_chart(charts.plot_payment_type_distribution(payment_df), use_container_width=True)
        st.caption("Credit cards are overwhelmingly the preferred payment method for customers.")

elif page == "Operations & Delivery":
    st.title("Operations and Delivery")
    
    st.subheader("Delivery Times")
    delivery_df = queries.get_average_delivery_time()
    avg_delivery = delivery_df['avg_delivery_days'].iloc[0]
    min_delivery = delivery_df['min_delivery_days'].iloc[0]
    max_delivery = delivery_df['max_delivery_days'].iloc[0]
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Average Delivery Time", f"{avg_delivery:.1f} days")
    col2.metric("Fastest Delivery", f"{min_delivery:.1f} days")
    col3.metric("Longest Delivery", f"{max_delivery:.1f} days")
    
    st.subheader("Late Deliveries over Time")
    late_df = queries.get_late_delivery_rate()
    st.plotly_chart(charts.plot_late_delivery_rate(late_df), use_container_width=True)
    st.caption("Late deliveries spiked in early 2018, possibly due to logistical bottlenecks.")
    
    st.subheader("Top Sellers")
    sellers_df = queries.get_top_sellers_revenue()
    st.plotly_chart(charts.plot_top_sellers(sellers_df), use_container_width=True)
    st.caption("A small handful of sellers drive a large portion of the overall platform revenue.")
