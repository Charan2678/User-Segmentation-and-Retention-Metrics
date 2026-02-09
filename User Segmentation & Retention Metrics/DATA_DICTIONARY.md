# Data Dictionary

Complete description of all data fields used in the User Segmentation & Retention Metrics project.

## 📥 Input Dataset: ecommerce_users.csv

### User Identification
| Field | Type | Description | Example |
|-------|------|-------------|---------|
| `customer_id` | Integer | Unique identifier for each customer | 10001 |

### Temporal Features
| Field | Type | Description | Example |
|-------|------|-------------|---------|
| `signup_date` | DateTime | Date when customer created account | 2024-01-01 08:00:00 |
| `last_order_date` | DateTime | Most recent purchase date | 2024-09-15 14:30:00 |
| `days_since_last_order` | Integer | Days between last order and analysis date | 120 |

### Transaction Metrics
| Field | Type | Description | Range/Values |
|-------|------|-------------|--------------|
| `total_orders` | Integer | Lifetime count of orders placed | 1-30+ |
| `total_spend` | Float | Total lifetime revenue in USD | $50 - $5000+ |
| `avg_order_value` | Float | Average dollar amount per order | $20 - $500+ |

### Behavioral Metrics
| Field | Type | Description | Range/Values |
|-------|------|-------------|--------------|
| `product_categories_bought` | Integer | Number of distinct product categories purchased | 1-7 |
| `avg_session_duration` | Float | Average time spent on website per session (minutes) | 1-20+ |
| `mobile_orders_pct` | Float | Percentage of orders placed via mobile device | 0-100 |
| `discount_usage_pct` | Float | Percentage of orders using discount/promo codes | 0-100 |

### Engagement Metrics
| Field | Type | Description | Range/Values |
|-------|------|-------------|--------------|
| `email_open_rate` | Float | Percentage of marketing emails opened | 0-100 |
| `support_tickets` | Integer | Number of customer service interactions | 0-10+ |

### Categorical Features
| Field | Type | Description | Possible Values |
|-------|------|-------------|-----------------|
| `country` | String | Customer's country of residence | USA, UK, Canada, Germany, France, Australia, India |
| `subscription_active` | Binary | Whether customer has active subscription | 0 (No), 1 (Yes) |

---

## 📤 Output Files

### 1. user_segmentation_transactions.csv
Cleaned and standardized transaction-level data.

| Field | Type | Description |
|-------|------|-------------|
| `customer_id` | String | Standardized customer identifier |
| `order_date` | DateTime | Purchase timestamp |
| `order_amount` | Float | Transaction value in USD |
| `invoice_id` | String | Transaction reference (if available) |

### 2. user_segments.csv
Complete customer profiles with segmentation and predictions.

**Original Features** (from ecommerce_users.csv)

**Derived RFM Metrics:**
| Field | Type | Description |
|-------|------|-------------|
| `recency` | Integer | Days since last purchase |
| `frequency` | Integer | Total number of orders |
| `monetary` | Float | Total lifetime spend |
| `avg_order_value` | Float | Average order size |
| `tenure_days` | Integer | Days since account creation |

**Segmentation Outputs:**
| Field | Type | Description |
|-------|------|-------------|
| `cluster` | Integer | Cluster number (0-n) |
| `segment_name` | String | Human-readable segment label |

**Churn Prediction:**
| Field | Type | Description | Range |
|-------|------|-------------|-------|
| `churn` | Binary | Actual churn label (1=churned, 0=active) | 0 or 1 |
| `churn_probability` | Float | Predicted probability of churn | 0.0 - 1.0 |

### 3. user_segment_summary.csv
Aggregated statistics for each segment.

| Field | Type | Description |
|-------|------|-------------|
| `cluster` | Integer | Cluster number |
| `segment_name` | String | Descriptive segment name |
| `customers` | Integer | Number of users in segment |
| `avg_recency` | Float | Average days since last order |
| `avg_frequency` | Float | Average order count |
| `avg_monetary` | Float | Average lifetime spend |

### 4. retention_metrics_predictions.csv
Simplified churn predictions for quick lookup.

| Field | Type | Description | Range |
|-------|------|-------------|-------|
| `customer_id` | String | User identifier | - |
| `churn` | Binary | Churn label | 0 or 1 |
| `churn_probability` | Float | Churn risk score | 0.0 - 1.0 |

---

## 📊 Calculated Metrics Explained

### RFM Analysis

**Recency (R)**
- Definition: Days since customer's last purchase
- Interpretation: Lower is better (recent activity = engaged user)
- Typical Range: 0-365 days

**Frequency (F)**
- Definition: Total number of orders placed
- Interpretation: Higher is better (frequent buyers = loyal)
- Typical Range: 1-30+ orders

**Monetary (M)**
- Definition: Total amount spent across all orders
- Interpretation: Higher is better (high spenders = valuable)
- Typical Range: $50 - $5000+

### Churn Definition
A customer is considered **churned** if:
- `days_since_last_order > 120` (4 months of inactivity)

This threshold can be adjusted based on business context.

### Segment Naming Logic

Segments are automatically named based on RFM characteristics:

| Segment Name | Characteristics |
|--------------|-----------------|
| **High-Value Loyal** | Low recency, high frequency, high monetary |
| **Regular Customers** | Medium recency, medium frequency, medium monetary |
| **At-Risk Customers** | High recency, low frequency, varying monetary |
| **Low-Engagement** | High recency, low frequency, low monetary |
| **New Users** | Low tenure, low frequency, low monetary |

---

## 🔍 Data Quality Notes

### Missing Values
- Numeric columns: Filled with median
- Categorical columns: Filled with mode or "unknown"

### Data Types
- All monetary values in USD
- All dates in ISO 8601 format (YYYY-MM-DD HH:MM:SS)
- All percentages as 0-100 (not 0-1)

### Data Limitations
- Synthetic dataset generated for demonstration
- Perfect model performance indicates potential overfitting on synthetic data
- Real-world data would show more variance and lower metrics

---

**Last Updated**: February 2, 2026
