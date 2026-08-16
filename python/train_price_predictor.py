import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
import os

print("Building House Price Prediction & Real Estate Analytics Pipeline...")

# 1. Generate Synthetic Real Estate Dataset
np.random.seed(42)
n_samples = 1000

sqft = np.random.randint(600, 4500, n_samples)
bedrooms = np.random.choice([1, 2, 3, 4, 5], size=n_samples, p=[0.1, 0.3, 0.4, 0.15, 0.05])
bathrooms = bedrooms + np.random.choice([0, 1], size=n_samples, p=[0.7, 0.3])
location_tier = np.random.choice(["Tier 1 Prime", "Tier 2 Suburban", "Tier 3 Metro Outskirts"], size=n_samples, p=[0.4, 0.4, 0.2])
age_years = np.random.randint(0, 30, n_samples)

# Price calculation formula with realistic multipliers
base_price = sqft * 180 + bedrooms * 15000 + bathrooms * 12000 - age_years * 1200
multiplier = np.where(location_tier == "Tier 1 Prime", 1.45, np.where(location_tier == "Tier 2 Suburban", 1.15, 0.85))
noise = np.random.normal(0, 25000, n_samples)

price = (base_price * multiplier + noise).astype(int)

df = pd.DataFrame({
    "property_id": [f"PROP-{i:05d}" for i in range(1, n_samples + 1)],
    "sqft": sqft,
    "bedrooms": bedrooms,
    "bathrooms": bathrooms,
    "location_tier": location_tier,
    "age_years": age_years,
    "price_usd": price,
    "price_per_sqft": np.round(price / sqft, 2)
})

os.makedirs("../data", exist_ok=True)
os.makedirs("../excel", exist_ok=True)

df.to_csv("../data/house_price_dataset.csv", index=False)
print("Saved dataset to ../data/house_price_dataset.csv")

# 2. Train Random Forest Regressor Model
df_encoded = pd.get_dummies(df[['sqft', 'bedrooms', 'bathrooms', 'location_tier', 'age_years']], drop_first=True)
X = df_encoded
y = df['price_usd']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
r2 = r2_score(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))

print(f"R² Score: {r2:.4f}")
print(f"RMSE: ${rmse:,.2f}")

# 3. Export Excel Report
wb = openpyxl.Workbook()
ws1 = wb.active
ws1.title = "Real Estate Executive Summary"
ws1.views.sheetView[0].showGridLines = True

ws1.merge_cells('A1:E2')
banner = ws1['A1']
banner.value = "HOUSE PRICE PREDICTION & REAL ESTATE ANALYTICS"
banner.font = Font(name='Calibri', size=16, bold=True, color='FFFFFF')
banner.fill = PatternFill(start_color='1E3A8A', end_color='1E3A8A', fill_type='solid')
banner.alignment = Alignment(horizontal='center', vertical='center')

kpis = [
    ("Total Properties Analyzed", len(df), "#,##0"),
    ("Average Property Price", f"${df['price_usd'].mean():,.2f}", "$#,##0"),
    ("Average Price / SqFt", f"${df['price_per_sqft'].mean():,.2f}", "$#,##0"),
    ("Regression R² Accuracy Score", f"{r2*100:.2f}%", "0.0%"),
    ("Root Mean Squared Error (RMSE)", f"${rmse:,.2f}", "$#,##0")
]

ws1.cell(row=4, column=1, value="Analytical Metric").font = Font(bold=True)
ws1.cell(row=4, column=2, value="Calculated Value").font = Font(bold=True)

for idx, (metric, val, fmt) in enumerate(kpis, start=5):
    c1 = ws1.cell(row=idx, column=1, value=metric)
    c2 = ws1.cell(row=idx, column=2, value=val)
    c1.font = Font(size=11)
    c2.font = Font(size=11, bold=True)

wb.save("../excel/House_Price_Prediction_Report.xlsx")
print("Saved Excel report to ../excel/House_Price_Prediction_Report.xlsx")
print("Project 2 Python Script Completed Successfully!")
