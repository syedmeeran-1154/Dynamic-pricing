import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import pickle

# Simulate training data: [BasePrice, Stock, Demand] -> OptimalPrice
data = {
    'base_price': [100, 100, 500, 500, 1000, 1000],
    'stock': [10, 50, 10, 80, 5, 40],
    'demand': [90, 20, 95, 10, 99, 30],
    'target_price': [130, 90, 650, 450, 1400, 950]
}
df = pd.DataFrame(data)

X = df[['base_price', 'stock', 'demand']]
y = df['target_price']

model = RandomForestRegressor(n_estimators=100)
model.fit(X, y)

with open('model.pkl', 'wb') as f:
    pickle.dump(model, f)
print("AI Model Trained and Saved as model.pkl!")