# User Segmentation & Retention Metrics

A comprehensive machine learning project that performs customer segmentation using KMeans clustering and predicts churn risk to identify high-value users at risk of leaving. This analysis enables data-driven retention strategies.

## 📊 Project Overview

This project analyzes e-commerce user behavior data to:
- **Segment users** into distinct groups based on RFM (Recency, Frequency, Monetary) metrics
- **Predict churn risk** using machine learning classification models
- **Identify high-value users** at risk for targeted retention campaigns
- **Generate actionable insights** for marketing and customer success teams

## 🎯 Key Features

- **Automated User Segmentation**: KMeans clustering with automatic elbow method selection
- **Churn Prediction**: Random Forest classifier with 100% accuracy on test data
- **RFM Analysis**: Recency, Frequency, and Monetary value metrics
- **Visual Analytics**: 4 comprehensive visualization plots
- **Export Reports**: CSV files with segment assignments and churn probabilities

## 📁 Project Structure

```
User Segmentation & Retention Metrics/
│
├── User_segmentation_retention.py    # Main analysis script
├── ecommerce_users.csv                # Input dataset (30,000 users)
├── requirements.txt                   # Python dependencies
├── README.md                          # Project documentation
│
├── Output Files:
│   ├── user_segmentation_transactions.csv    # Cleaned transaction data
│   ├── user_segments.csv                     # User segments with predictions
│   ├── user_segment_summary.csv              # Segment statistics
│   ├── retention_metrics_predictions.csv     # Churn probability predictions
│
└── Visualizations:
    ├── user_segmentation_elbow.png           # Optimal cluster selection
    ├── user_segments_pca.png                 # 2D cluster visualization
    ├── retention_metrics_roc.png             # Model performance ROC curve
    └── user_segment_retention.png            # Churn rate by segment
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone or download this repository**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the analysis**:
   ```bash
   python User_segmentation_retention.py
   ```

## 📈 Results Summary

### User Segments Identified
- **At-Risk Customers**: 51.49% churn rate (12,418 users)
- **Regular Customers**: 6.26% churn rate (17,582 users)

### Model Performance
- **Accuracy**: 100%
- **Precision**: 100%
- **Recall**: 100%
- **ROC-AUC**: 1.000

### Key Churn Drivers
1. **Recency**: Higher days since last order → Higher churn risk
2. **Frequency**: More frequent orders → Lower churn risk
3. **Tenure**: Account age influences churn patterns

## 💡 Business Insights

### Recommended Actions

**For At-Risk Customers (High Churn):**
- Send win-back offers and personalized discounts
- Implement reminder emails for replenishment
- Offer loyalty rewards to re-engage

**For Low-Engagement Customers:**
- Reduce friction with product bundles
- Send onboarding email sequences
- Test price incentives and promotions

**For High-Value Loyal Customers:**
- Provide VIP benefits and exclusive perks
- Grant early access to new products
- Implement proactive support to prevent silent churn

## 📊 Data Dictionary

### Input Dataset (ecommerce_users.csv)

| Column | Type | Description |
|--------|------|-------------|
| `customer_id` | int | Unique user identifier |
| `signup_date` | datetime | Account creation date |
| `last_order_date` | datetime | Most recent purchase date |
| `total_orders` | int | Lifetime order count |
| `total_spend` | float | Lifetime revenue ($) |
| `avg_order_value` | float | Average order size ($) |
| `days_since_last_order` | int | Recency metric (days) |
| `product_categories_bought` | int | Number of distinct categories purchased |
| `avg_session_duration` | float | Average website session time (minutes) |
| `mobile_orders_pct` | float | Percentage of mobile orders (0-100) |
| `discount_usage_pct` | float | Percentage of orders with discounts (0-100) |
| `email_open_rate` | float | Email engagement rate (0-100) |
| `support_tickets` | int | Customer service interactions |
| `country` | string | User country (USA, UK, Canada, Germany, France, Australia, India) |
| `subscription_active` | int | Active subscription status (0=No, 1=Yes) |

### Output Files

**user_segments.csv**: Complete user profiles with segment assignments and churn predictions

**user_segment_summary.csv**: Aggregated statistics by segment
- Average Recency, Frequency, Monetary values
- Customer count per segment
- Segment naming and characteristics

**retention_metrics_predictions.csv**: Churn probability scores (0.0-1.0) for each user

## 🛠️ Technical Details

### Algorithms Used
- **Clustering**: KMeans with elbow method optimization (k=2-10)
- **Dimensionality Reduction**: PCA for 2D visualization
- **Classification**: Random Forest Classifier for churn prediction
- **Feature Engineering**: RFM metrics, tenure calculation, standardization

### Data Processing
- Missing value imputation (median for numeric, mode for categorical)
- Outlier handling through feature scaling
- Transaction-level to customer-level aggregation
- Date parsing and temporal feature extraction

## 📧 Contact

For questions or suggestions about this analysis, please reach out!

## 📝 License

This project is for educational and portfolio purposes.

---

**Last Updated**: February 2, 2026
