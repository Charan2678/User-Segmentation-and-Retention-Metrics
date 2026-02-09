"""
User Segmentation & Retention Metrics Dashboard
Interactive web application for visualizing customer analytics
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
import numpy as np
from PIL import Image
import os

# Page configuration
st.set_page_config(
    page_title="User Segmentation & Retention Metrics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

# Load data
@st.cache_data
def load_data():
    try:
        segments = pd.read_csv("user_segments.csv")
        summary = pd.read_csv("user_segment_summary.csv")
        predictions = pd.read_csv("retention_metrics_predictions.csv")
        return segments, summary, predictions
    except FileNotFoundError as e:
        st.error(f"Data files not found. Please run User_segmentation_retention.py first.")
        st.stop()

# Load the data
segments_df, summary_df, predictions_df = load_data()

# Header
st.markdown('<div class="main-header">📊 User Segmentation & Retention Metrics Dashboard</div>', unsafe_allow_html=True)

# Sidebar filters
st.sidebar.header("🔍 Filters")

# Segment filter
if 'segment_name' in segments_df.columns:
    selected_segments = st.sidebar.multiselect(
        "Select Segments",
        options=segments_df['segment_name'].unique(),
        default=segments_df['segment_name'].unique()
    )
    filtered_df = segments_df[segments_df['segment_name'].isin(selected_segments)]
else:
    filtered_df = segments_df

# Churn risk filter
if 'churn_probability' in filtered_df.columns:
    churn_risk = st.sidebar.slider(
        "Churn Probability Range",
        0.0, 1.0, (0.0, 1.0)
    )
    filtered_df = filtered_df[
        (filtered_df['churn_probability'] >= churn_risk[0]) & 
        (filtered_df['churn_probability'] <= churn_risk[1])
    ]

# Country filter (if available)
if 'country' in filtered_df.columns:
    countries = st.sidebar.multiselect(
        "Select Countries",
        options=filtered_df['country'].unique(),
        default=filtered_df['country'].unique()
    )
    filtered_df = filtered_df[filtered_df['country'].isin(countries)]

# KPI Metrics Row
st.markdown("### 📈 Key Performance Indicators")
col1, col2, col3, col4 = st.columns(4)

with col1:
    total_users = len(filtered_df)
    st.metric("Total Users", f"{total_users:,}", delta=None)

with col2:
    if 'churn' in filtered_df.columns:
        avg_churn = filtered_df['churn'].mean() * 100
        st.metric("Overall Churn Rate", f"{avg_churn:.2f}%", delta=f"-{100-avg_churn:.1f}% healthy")

with col3:
    if 'churn_probability' in filtered_df.columns:
        high_risk = len(filtered_df[filtered_df['churn_probability'] > 0.7])
        st.metric("High Risk Users", f"{high_risk:,}", delta=f"{(high_risk/total_users*100):.1f}%")

with col4:
    if 'monetary' in filtered_df.columns:
        total_revenue = filtered_df['monetary'].sum()
        st.metric("Total Revenue", f"${total_revenue:,.0f}", delta=None)

st.divider()

# Row 1: Segment Distribution and Churn by Segment
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🎯 User Segment Distribution")
    if 'segment_name' in summary_df.columns:
        fig_pie = px.pie(
            summary_df, 
            values='customers', 
            names='segment_name',
            title='Customer Distribution by Segment',
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        fig_pie.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig_pie, use_container_width=True)

with col2:
    st.markdown("### 📉 Churn Rate by Segment")
    if 'segment_name' in filtered_df.columns and 'churn' in filtered_df.columns:
        churn_by_segment = filtered_df.groupby('segment_name')['churn'].mean().reset_index()
        churn_by_segment['churn'] = churn_by_segment['churn'] * 100
        
        fig_bar = px.bar(
            churn_by_segment.sort_values('churn', ascending=False),
            x='churn',
            y='segment_name',
            orientation='h',
            title='Churn Rate by User Segment',
            labels={'churn': 'Churn Rate (%)', 'segment_name': 'Segment'},
            color='churn',
            color_continuous_scale='Reds'
        )
        st.plotly_chart(fig_bar, use_container_width=True)

st.divider()

# Row 2: RFM Analysis
st.markdown("### 📊 RFM Analysis")
col1, col2, col3 = st.columns(3)

with col1:
    if 'recency' in summary_df.columns:
        fig_recency = go.Figure(data=[
            go.Bar(
                x=summary_df['segment_name'],
                y=summary_df['avg_recency'],
                marker_color='lightblue'
            )
        ])
        fig_recency.update_layout(
            title='Average Recency by Segment',
            xaxis_title='Segment',
            yaxis_title='Days Since Last Order',
            height=350
        )
        st.plotly_chart(fig_recency, use_container_width=True)

with col2:
    if 'frequency' in summary_df.columns:
        fig_frequency = go.Figure(data=[
            go.Bar(
                x=summary_df['segment_name'],
                y=summary_df['avg_frequency'],
                marker_color='lightgreen'
            )
        ])
        fig_frequency.update_layout(
            title='Average Frequency by Segment',
            xaxis_title='Segment',
            yaxis_title='Order Count',
            height=350
        )
        st.plotly_chart(fig_frequency, use_container_width=True)

with col3:
    if 'monetary' in summary_df.columns:
        fig_monetary = go.Figure(data=[
            go.Bar(
                x=summary_df['segment_name'],
                y=summary_df['avg_monetary'],
                marker_color='lightcoral'
            )
        ])
        fig_monetary.update_layout(
            title='Average Monetary Value by Segment',
            xaxis_title='Segment',
            yaxis_title='Lifetime Value ($)',
            height=350
        )
        st.plotly_chart(fig_monetary, use_container_width=True)

st.divider()

# Row 3: Geographic Distribution and Behavioral Metrics
col1, col2 = st.columns(2)

with col1:
    if 'country' in filtered_df.columns:
        st.markdown("### 🌍 Geographic Distribution")
        country_dist = filtered_df['country'].value_counts().reset_index()
        country_dist.columns = ['country', 'count']
        
        fig_geo = px.bar(
            country_dist.head(10),
            x='count',
            y='country',
            orientation='h',
            title='Top 10 Countries by User Count',
            color='count',
            color_continuous_scale='Blues'
        )
        st.plotly_chart(fig_geo, use_container_width=True)

with col2:
    if 'email_open_rate' in filtered_df.columns:
        st.markdown("### 📧 Engagement Metrics")
        
        engagement_metrics = pd.DataFrame({
            'Metric': ['Email Open Rate', 'Mobile Orders %', 'Discount Usage %'],
            'Average': [
                filtered_df['email_open_rate'].mean() if 'email_open_rate' in filtered_df.columns else 0,
                filtered_df['mobile_orders_pct'].mean() if 'mobile_orders_pct' in filtered_df.columns else 0,
                filtered_df['discount_usage_pct'].mean() if 'discount_usage_pct' in filtered_df.columns else 0
            ]
        })
        
        fig_engagement = px.bar(
            engagement_metrics,
            x='Metric',
            y='Average',
            title='Average Engagement Metrics',
            color='Average',
            color_continuous_scale='Greens'
        )
        st.plotly_chart(fig_engagement, use_container_width=True)

st.divider()

# Row 4: Model Performance and Cluster Analysis
st.markdown("### 🤖 Machine Learning Model Insights")

col1, col2 = st.columns(2)

with col1:
    st.markdown("#### 📈 ROC Curve - Churn Prediction Model")
    roc_path = "retention_metrics_roc.png"
    if os.path.exists(roc_path):
        roc_img = Image.open(roc_path)
        st.image(roc_img, use_column_width=True, caption="ROC Curve showing model's True Positive vs False Positive Rate")
    else:
        st.warning("ROC curve image not found. Run User_segmentation_retention.py to generate it.")

with col2:
    st.markdown("#### 🎯 Optimal Number of Clusters")
    elbow_path = "user_segmentation_elbow.png"
    if os.path.exists(elbow_path):
        elbow_img = Image.open(elbow_path)
        st.image(elbow_img, use_column_width=True, caption="Elbow method for determining optimal cluster count")
    else:
        st.warning("Elbow plot not found. Run User_segmentation_retention.py to generate it.")

st.divider()

# Row 5: PCA Visualization and Segment Retention
col1, col2 = st.columns(2)

with col1:
    st.markdown("#### 🔮 PCA - 2D Cluster Visualization")
    pca_path = "user_segments_pca.png"
    if os.path.exists(pca_path):
        pca_img = Image.open(pca_path)
        st.image(pca_img, use_column_width=True, caption="Principal Component Analysis - Customer segments in 2D space")
    else:
        st.warning("PCA visualization not found. Run User_segmentation_retention.py to generate it.")

with col2:
    st.markdown("#### 📊 Churn Distribution by Segment")
    retention_path = "user_segment_retention.png"
    if os.path.exists(retention_path):
        retention_img = Image.open(retention_path)
        st.image(retention_img, use_column_width=True, caption="Churn rate comparison across customer segments")
    else:
        st.warning("Segment retention chart not found. Run User_segmentation_retention.py to generate it.")

st.divider()

# High Risk Customers Table
st.markdown("### 🚨 High-Risk Customers (Top 20)")
if 'churn_probability' in filtered_df.columns:
    high_risk_df = filtered_df[filtered_df['churn_probability'] > 0.7].sort_values(
        'monetary' if 'monetary' in filtered_df.columns else 'churn_probability', 
        ascending=False
    ).head(20)
    
    display_cols = ['customer_id', 'segment_name', 'churn_probability', 'recency', 'frequency', 'monetary']
    display_cols = [col for col in display_cols if col in high_risk_df.columns]
    
    st.dataframe(
        high_risk_df[display_cols].style.background_gradient(
            subset=['churn_probability'], 
            cmap='Reds'
        ),
        use_container_width=True,
        height=400
    )

st.divider()

# Segment Summary Table
st.markdown("### 📋 Segment Summary Statistics")
if not summary_df.empty:
    st.dataframe(summary_df, use_container_width=True)

# Footer
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: gray;'>
        <p>User Segmentation & Retention Metrics Dashboard | Built with Streamlit & Plotly</p>
        <p>Last Updated: February 2026</p>
    </div>
""", unsafe_allow_html=True)
