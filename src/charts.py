import plotly.express as px
import plotly.graph_objects as go

def plot_monthly_revenue_trend(df):
    # standard line chart for revenue over time
    fig = px.line(
        df, 
        x='month', 
        y='total_revenue', 
        title='Monthly Revenue Trend',
        labels={'month': 'Month', 'total_revenue': 'Total Revenue (R$)'},
        markers=True
    )
    fig.update_layout(xaxis_tickangle=-45)
    return fig

def plot_top_categories(df):
    # bar chart showing which categories bring in the most money
    fig = px.bar(
        df, 
        x='total_revenue', 
        y='category', 
        orientation='h',
        title='Top 10 Categories by Revenue',
        labels={'total_revenue': 'Total Revenue (R$)', 'category': 'Category'}
    )
    fig.update_layout(yaxis={'categoryorder': 'total ascending'})
    return fig

def plot_customer_state_distribution(df):
    # bar chart to see where our customers live
    fig = px.bar(
        df,
        x='state',
        y='customer_count',
        title='Customer Distribution by State',
        labels={'state': 'State', 'customer_count': 'Number of Customers'}
    )
    return fig

def plot_payment_type_distribution(df):
    # pie chart to break down how people pay
    fig = px.pie(
        df,
        values='count',
        names='payment_type',
        title='Payment Type Distribution',
        hole=0.4
    )
    return fig

def plot_review_score_distribution(df):
    # bar chart of the 1-5 star ratings
    fig = px.bar(
        df,
        x='score',
        y='count',
        title='Review Score Distribution',
        labels={'score': 'Review Score', 'count': 'Number of Reviews'},
        text='count'
    )
    fig.update_traces(textposition='outside')
    # make sure x-axis treats scores as discrete categories
    fig.update_layout(xaxis=dict(type='category'))
    return fig

def plot_late_delivery_rate(df):
    # line chart to monitor the percentage of late deliveries over time
    fig = px.line(
        df,
        x='month',
        y='late_rate',
        title='Late Delivery Rate by Month (%)',
        labels={'month': 'Month', 'late_rate': 'Late Rate (%)'},
        markers=True
    )
    fig.update_layout(xaxis_tickangle=-45)
    return fig

def plot_top_sellers(df):
    # horizontal bar chart of the best performing sellers
    fig = px.bar(
        df,
        x='total_revenue',
        y='seller_id',
        orientation='h',
        title='Top 10 Sellers by Revenue',
        labels={'total_revenue': 'Total Revenue (R$)', 'seller_id': 'Seller ID'}
    )
    fig.update_layout(yaxis={'categoryorder': 'total ascending'})
    return fig

def plot_avg_order_value_over_time(df):
    # track the average ticket size per month
    fig = px.line(
        df,
        x='month',
        y='avg_order_value',
        title='Average Order Value over Time',
        labels={'month': 'Month', 'avg_order_value': 'Average Order Value (R$)'},
        markers=True
    )
    fig.update_layout(xaxis_tickangle=-45)
    return fig
