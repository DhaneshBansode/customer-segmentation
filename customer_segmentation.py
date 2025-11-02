# Customer Segmentation using RFM Analysis
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("=== CUSTOMER SEGMENTATION USING RFM ANALYSIS ===\n")

# Create sample customer data
np.random.seed(42)
n_customers = 200

data = {
    'customer_id': range(1, n_customers + 1),
    'last_purchase_days': np.random.randint(1, 365, n_customers),
    'total_purchases': np.random.randint(1, 51, n_customers),
    'total_spent': np.random.uniform(20, 5000, n_customers)
}

df = pd.DataFrame(data)
print("Sample Customer Data:")
print(df.head())
print(f"\nTotal Customers: {len(df)}")

# Calculate RFM Scores
def calculate_rfm_scores(df):
    # Recency Score (lower days = better)
    df['recency_score'] = pd.qcut(df['last_purchase_days'], 5, labels=[5, 4, 3, 2, 1])
    df['frequency_score'] = pd.qcut(df['total_purchases'], 5, labels=[1, 2, 3, 4, 5])
    df['monetary_score'] = pd.qcut(df['total_spent'], 5, labels=[1, 2, 3, 4, 5])
    
    # Convert to numeric
    df[['recency_score', 'frequency_score', 'monetary_score']] = df[[
        'recency_score', 'frequency_score', 'monetary_score']].astype(int)
    
    # RFM Score (combined)
    df['rfm_score'] = df['recency_score'] + df['frequency_score'] + df['monetary_score']
    
    return df

# Calculate RFM
df = calculate_rfm_scores(df)
print("\n=== RFM SCORES CALCULATED ===")
print(df[['customer_id', 'recency_score', 'frequency_score', 'monetary_score', 'rfm_score']].head())

# Customer Segmentation
def segment_customers(df):
    conditions = [
        (df['rfm_score'] >= 12),
        (df['rfm_score'] >= 9) & (df['rfm_score'] < 12),
        (df['rfm_score'] >= 6) & (df['rfm_score'] < 9),
        (df['rfm_score'] < 6)
    ]
    
    segments = ['Champions', 'Loyal Customers', 'Potential Customers', 'At Risk']
    df['segment'] = np.select(conditions, segments, default='Unknown')
    return df

# Apply segmentation
df = segment_customers(df)

print("\n=== CUSTOMER SEGMENTS ===")
segment_summary = df['segment'].value_counts()
print(segment_summary)

# Create Visualizations
plt.figure(figsize=(12, 8))

# Plot 1: Customer Segments Distribution
plt.subplot(2, 2, 1)
segment_counts = df['segment'].value_counts()
colors = ['green', 'lightgreen', 'gold', 'red']
plt.pie(segment_counts.values, labels=segment_counts.index, autopct='%1.1f%%', colors=colors)
plt.title('Customer Segments Distribution')

# Plot 2: Average Spending by Segment
plt.subplot(2, 2, 2)
avg_spending = df.groupby('segment')['total_spent'].mean()
avg_spending.plot(kind='bar', color='blue', alpha=0.7)
plt.title('Average Spending by Segment')
plt.xticks(rotation=45)

# Plot 3: RFM Score Distribution
plt.subplot(2, 2, 3)
plt.hist(df['rfm_score'], bins=15, color='orange', alpha=0.7)
plt.title('RFM Score Distribution')
plt.xlabel('RFM Score')

plt.tight_layout()
plt.savefig('customer_segmentation_results.png', dpi=300, bbox_inches='tight')
plt.show()

# Business Recommendations
print("\n=== BUSINESS RECOMMENDATIONS ===")
print("📍 Champions: Reward these customers - they are your most valuable")
print("📍 Loyal Customers: Upsell higher value products and engage regularly")
print("📍 Potential Customers: Offer membership benefits and encourage more purchases")  
print("📍 At Risk: Send personalized offers to win them back")

# Save results
df.to_csv('customer_segments.csv', index=False)
print(f"\n✅ Analysis complete! Results saved to:")
print("   - customer_segments.csv")
print("   - customer_segmentation_results.png")

print(f"\n📊 Total Customers Analyzed: {len(df)}")
print(f"💰 Total Revenue: ${df['total_spent'].sum():,.2f}")