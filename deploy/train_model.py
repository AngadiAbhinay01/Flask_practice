# train_model.py
from sklearn.linear_model import LinearRegression
import joblib

# Dummy dataset
X = [[1000], [1500], [2000], [2500]]
y = [100000, 150000, 200000, 250000]

# Train model
model = LinearRegression()
model.fit(X, y)

# Save trained model
joblib.dump(model, "model.pkl")
print("Model trained and saved as model.pkl")
