import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder

# -------------------------------
# Create synthetic dataset
# -------------------------------
np.random.seed(42)

# Neighborhood (categorical, no order)
neighborhoods = ["A", "B", "C"]
data = pd.DataFrame({
    "Neighborhood": np.random.choice(neighborhoods, 100),
    "Size": np.random.randint(500, 3000, 100)  # continuous feature
})

# Let's define true prices:
# Neighborhood A -> expensive, B -> cheap, C -> medium
price_map = {"A": 500000, "B": 200000, "C": 350000}
data["Price"] = data["Size"] * 100 + data["Neighborhood"].map(price_map) + np.random.randint(-20000, 20000, 100)

# -------------------------------
# Case 1: Treat categorical as continuous (Label Encoding)
# -------------------------------
data["Neighborhood_Label"] = data["Neighborhood"].map({"A": 1, "B": 2, "C": 3})

X1 = data[["Neighborhood_Label", "Size"]]
y = data["Price"]

X1_train, X1_test, y_train, y_test = train_test_split(X1, y, test_size=0.3, random_state=42)

model1 = LinearRegression().fit(X1_train, y_train)
y_pred1 = model1.predict(X1_test)
print("Case 1 (Continuous Encoding) R²:", r2_score(y_test, y_pred1))

# -------------------------------
# Case 2: One-Hot Encoding
# -------------------------------
encoder = OneHotEncoder(drop="first")  # avoid dummy variable trap
X2_cat = encoder.fit_transform(data[["Neighborhood"]]).toarray()
X2 = np.hstack([X2_cat, data[["Size"]].values])

X2_train, X2_test, y_train, y_test = train_test_split(X2, y, test_size=0.3, random_state=42)

model2 = LinearRegression().fit(X2_train, y_train)
y_pred2 = model2.predict(X2_test)
print("Case 2 (One-Hot Encoding) R²:", r2_score(y_test, y_pred2))
