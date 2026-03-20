# =====================================================
# 1️⃣ IMPORT LIBRARIES
# =====================================================

import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score, mean_squared_error, r2_score


# =====================================================
# 2️⃣ LOAD DATASET
# =====================================================

df = pd.read_csv("project dataset.csv")

print("First 5 rows:")
print(df.head())

print("\nMissing Values:")
print(df.isnull().sum())

# Drop missing values
df.dropna(inplace=True)
print(df.isnull().sum())

# =====================================================
# 3️⃣ DATE CONVERSION
# =====================================================

df['created_at'] = pd.to_datetime(df['created_at'], format='%d-%m-%Y %H:%M')
df['actual_delivery_time'] = pd.to_datetime(df['actual_delivery_time'], format='%d-%m-%Y %H:%M')

df = df.dropna(subset=['created_at', 'actual_delivery_time'])


# =====================================================
# 4️⃣ FEATURE ENGINEERING
# =====================================================

# Delivery Duration (minutes)
df['delivery_duration'] = (
    df['actual_delivery_time'] - df['created_at']
).dt.total_seconds() / 60

# Delay Classification (Threshold = 45 mins)
df['Is_Delayed'] = df['delivery_duration'].apply(lambda x: 1 if x > 45 else 0)

# Time-based features
df['Hour'] = df['created_at'].dt.hour
df['Day_of_Week'] = df['created_at'].dt.dayofweek

print("\nDelay Percentage:")
print(df['Is_Delayed'].value_counts(normalize=True) * 100)


# =====================================================
# 5️⃣ EXPLORATORY DATA ANALYSIS
# =====================================================

# Delay by Market
sns.countplot(x='market_id', hue='Is_Delayed', data=df)
plt.title("Delay by Market")
plt.show()
plt.savefig("delay_distribution.png", dpi=300)

# Delay by Store Category
plt.figure(figsize=(10,5))
sns.countplot(x='store_primary_category', hue='Is_Delayed', data=df)
plt.xticks(rotation=90)
plt.title("Delay by Store Category")
plt.show()
plt.savefig("delay_distribution.png", dpi=300)

# Boxplot: Busy Partners vs Delay
sns.boxplot(x='Is_Delayed', y='total_busy_partners', data=df)
plt.title("Busy Partners vs Delay")
plt.show()

# Correlation Heatmap
plt.figure(figsize=(10,6))
sns.heatmap(df.corr(numeric_only=True), cmap='coolwarm')
plt.title("Correlation Heatmap")
plt.show()
plt.savefig("delay_distribution.png", dpi=300)



# =====================================================
# 6️⃣ REGRESSION LINE GRAPHS
# =====================================================

# Busy Partners vs Delivery Duration
sns.regplot(x='total_busy_partners',
            y='delivery_duration',
            data=df,
            scatter_kws={'alpha':0.3})
plt.title("Busy Partners vs Delivery Duration")
plt.show()

# Outstanding Orders vs Delivery Duration
sns.regplot(x='total_outstanding_orders',
            y='delivery_duration',
            data=df,
            scatter_kws={'alpha':0.3})
plt.title("Outstanding Orders vs Delivery Duration")
plt.show()

# Total Items vs Delivery Duration
sns.regplot(x='total_items',
            y='delivery_duration',
            data=df,
            scatter_kws={'alpha':0.3})
plt.title("Total Items vs Delivery Duration")
plt.show()


# =====================================================
# 7️⃣ MACHINE LEARNING - CLASSIFICATION
# =====================================================

# Encode categorical column
le = LabelEncoder()
df['store_primary_category'] = le.fit_transform(df['store_primary_category'])

X = df[['market_id',
        'store_primary_category',
        'order_protocol',
        'total_items',
        'subtotal',
        'num_distinct_items',
        'min_item_price',
        'max_item_price',
        'total_onshift_partners',
        'total_busy_partners',
        'total_outstanding_orders',
        'Hour',
        'Day_of_Week']]

y = df['Is_Delayed']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Logistic Regression
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

log_model = LogisticRegression(max_iter=1000)
log_model.fit(X_train_scaled, y_train)

log_pred = log_model.predict(X_test_scaled)

print("\nLogistic Regression Accuracy:", accuracy_score(y_test, log_pred))
print(confusion_matrix(y_test, log_pred))
print(classification_report(y_test, log_pred))

rf_model = RandomForestClassifier(random_state=42)
rf_model.fit(X_train, y_train)
rf_pred = rf_model.predict(X_test)
cm = confusion_matrix(y_test, rf_pred)

sns.heatmap(cm, annot=True, fmt='d')
plt.title("Confusion Matrix")
plt.show()
plt.savefig("delay_distribution.png", dpi=300)


# Random Forest
rf_model = RandomForestClassifier(random_state=42)
rf_model.fit(X_train, y_train)

rf_pred = rf_model.predict(X_test)

print("\nRandom Forest Accuracy:", accuracy_score(y_test, rf_pred))
print(confusion_matrix(y_test, rf_pred))
print(classification_report(y_test, rf_pred))
plt.savefig("delay_distribution.png", dpi=300)


# Feature Importance
importances = rf_model.feature_importances_
feature_importance = pd.Series(importances, index=X.columns)

feature_importance.sort_values().plot(kind='barh')
plt.title("Feature Importance - Random Forest")
plt.show()


# =====================================================
# 8️⃣ MACHINE LEARNING - LINEAR REGRESSION
# (Predicting delivery duration)
# =====================================================

X_reg = X
y_reg = df['delivery_duration']

X_train_r, X_test_r, y_train_r, y_test_r = train_test_split(
    X_reg, y_reg, test_size=0.2, random_state=42
)

lin_model = LinearRegression()
lin_model.fit(X_train_r, y_train_r)

y_pred_r = lin_model.predict(X_test_r)

print("\nLinear Regression R2 Score:", r2_score(y_test_r, y_pred_r))
print("Mean Squared Error:", mean_squared_error(y_test_r, y_pred_r))

df.to_csv("cleaned_chain_delay_dataset.csv", index=False)


