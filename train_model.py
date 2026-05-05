import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib
import os

print("=== TRAINING STARTED ===")

# Check file
if not os.path.exists("data.csv"):
    print("❌ data.csv NOT FOUND")
    exit()

# Load dataset
df = pd.read_csv("data.csv")

print("\nDataset Preview:")
print(df)

# Train model
X = df[["rain", "temp"]]
y = df["power"]

model = LinearRegression()
model.fit(X, y)

# Save model
joblib.dump(model, "model.pkl")

print("\n✅ Model successfully saved as model.pkl")