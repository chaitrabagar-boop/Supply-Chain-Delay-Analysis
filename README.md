# Supply-Chain-Delay-Analysis
📌 Project Overview

This project focuses on analyzing and predicting delivery delays in a supply chain system using data analytics and machine learning techniques. The goal is to identify key factors affecting delivery time and help businesses improve operational efficiency.

🎯 Objectives

Analyze delivery performance and delay patterns

Identify key factors contributing to delays

Build a predictive model to forecast delivery delays

Provide actionable insights using data visualization

📊 Dataset Description

The dataset contains order and delivery-related information:

Column Name	Description
market_id	Market identifier
created_at	Order creation time
actual_delivery_time	Delivery completion time
store_id	Store identifier
store_primary_category	Store category
order_protocol	Order type
total_items	Total items in order
subtotal	Total cost before tax
num_distinct_items	Unique items count
min_item_price	Minimum item price
max_item_price	Maximum item price
total_onshift_partners	Available delivery partners
total_busy_partners	Busy delivery partners
total_outstanding_orders	Pending orders
⚙️ Technologies Used

Python (Pandas, NumPy)

Data Visualization (Matplotlib, Seaborn)

Machine Learning (Scikit-learn)

SQL (MySQL)

Power BI (Dashboarding)

🧹 Data Preprocessing

Handled missing values

Converted datetime columns

Created new feature: delivery_delay

Removed outliers and irrelevant columns

📈 Exploratory Data Analysis (EDA)

Distribution of delivery times

Orders vs delays analysis

Impact of:

Number of items

Store category

Partner availability

🤖 Machine Learning Model
Model Used:

Random Forest Classifier

Steps:

Feature Selection

Train-Test Split

Model Training

Prediction

Evaluation Metrics:

Accuracy

Confusion Matrix

Precision & Recall

📊 Sample Visualization

Delay Distribution Histogram

Heatmap (Correlation Matrix)

Confusion Matrix

Feature Importance Plot

📉 Key Insights

Higher outstanding orders lead to more delays

Busy partners significantly impact delivery time

Orders with more items tend to have higher delays

Certain store categories are more prone to delays

📊 Power BI Dashboard

Dashboard includes:

KPI Cards (Total Orders, Delayed Orders, Avg Delay)

Delay by Store Category

Delay vs Number of Items

Partner Availability Impact

Time-based trend analysis

🚀 How to Run the Project
# Clone repository
git clone https://github.com/your-username/supply-chain-delay-analysis.git

# Navigate to project
cd supply-chain-delay-analysis

# Install dependencies
pip install -r requirements.txt

# Run the script
python supply_chain_delay_analysis.py
📁 Project Structure
📦 Supply-Chain-Delay-Analysis
 ┣ 📂 data
 ┣ 📂 notebooks
 ┣ 📂 visuals
 ┣ 📜 supply_chain_delay_analysis.py
 ┣ 📜 requirements.txt
 ┗ 📜 README.md
🧠 Future Improvements

Use advanced models (XGBoost, LightGBM)

Real-time delay prediction system

Deployment using Flask/Streamlit

Integration with live supply chain data

🤝 Contributing

Contributions are welcome! Feel free to fork this repo and submit a pull request.
