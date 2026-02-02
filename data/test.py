import polars as pl

# 1. Mock Data: Similar to 'Trade Logs', but for 'Customer Events'
data = {
    "customer_id": ["A", "A", "A", "A", "A", "B", "B", "B", "B", "B"],
    "date": [
        "2024-01-01",
        "2024-01-02",
        "2024-01-03",
        "2024-01-04",
        "2024-01-05",  # Cust A is steady
        "2024-01-01",
        "2024-01-02",
        "2024-01-03",
        "2024-01-04",
        "2024-01-05",  # Cust B drops off
    ],
    "event_count": [100, 105, 102, 98, 101, 100, 95, 20, 15, 10],
}

# Convert to Polars DataFrame (LazyFrame is better for big data, but we use DataFrame for demo)
df = pl.DataFrame(data)

# Ensure date is datetime type
df = df.with_columns(pl.col("date").str.to_date())

# --- THE CORE LOGIC ---

# 2. Calculate Rolling Average per Customer
# In Quant: distinct partitions by 'Ticker'. In SaaS: distinct partitions by 'Customer_ID'
result = df.sort(["customer_id", "date"]).with_columns(
    [
        pl.col("event_count")
        .rolling_mean(window_size=3)  # Using 3 days for this small demo data
        .over("customer_id")  # 'over' is like SQL partition by or Pandas groupby
        .alias("rolling_avg_3d")
    ]
)

# 3. Generate the "Churn Risk" Signal
# Logic: If current activity < 50% of rolling average, flag as RISK.
result = result.with_columns(
    pl.when(pl.col("event_count") < (0.5 * pl.col("rolling_avg_3d")))
    .then(pl.lit("Risk"))
    .otherwise(pl.lit("Safe"))
    .alias("signal")
)

print(result)
