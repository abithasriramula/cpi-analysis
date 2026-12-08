"""Consumer Price Index (CPI) analysis using simulated monthly data.

Builds a month-by-month CPI table for six categories and computes the
monthly inflation rate. The data is simulated with random fluctuation.
"""
import pandas as pd
import numpy as np
from datetime import datetime

# Initialize data
base_date = datetime(2020, 1, 1)
num_rows = 10

# Simulated base indices
cpi_total = 100.0
food_base = 100.0
housing_base = 100.0
transport_base = 100.0
medical_base = 100.0
education_base = 100.0

# Storage for rows
data = []

for i in range(num_rows):
    date = base_date + pd.DateOffset(months=i)

    # Add some random fluctuation
    food = food_base + np.random.normal(0.3, 0.1)
    housing = housing_base + np.random.normal(0.2, 0.05)
    transport = transport_base + np.random.normal(0.4, 0.2)
    medical = medical_base + np.random.normal(0.2, 0.05)
    education = education_base + np.random.normal(0.1, 0.02)

    # Total CPI as a weighted average
    cpi = (
        0.15 * food
        + 0.3 * housing
        + 0.2 * transport
        + 0.2 * medical
        + 0.15 * education
    )

    if i == 0:
        inflation = 0.00
    else:
        inflation = ((cpi - data[-1]["CPI Total"]) / data[-1]["CPI Total"]) * 100

    # Save row
    data.append({
        "Date": date.strftime("%Y-%m-%d"),
        "CPI Total": round(cpi, 2),
        "Food & Bev": round(food, 1),
        "Housing": round(housing, 1),
        "Transport": round(transport, 1),
        "Medical": round(medical, 1),
        "Education": round(education, 1),
        "Inflation Rate (%)": round(inflation, 2),
    })

# Convert to DataFrame
df = pd.DataFrame(data)

# Output
print(df)
