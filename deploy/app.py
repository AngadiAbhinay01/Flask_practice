from flask import Flask, request, jsonify
import joblib

# Load the saved model
model = joblib.load("model.pkl")

app = Flask(__name__)

@app.route("/")
def home():
    return "House Price Prediction API is running! Use /predict?sqft=value to get a prediction."

@app.route("/Evaluate", methods=["GET", "POST"])
def Evaluate():
    if request.method == "POST":
        # Read data from JSON body
        data = request.get_json()
        sqft = data.get("sqft", 0)
    else:
        # Read data from query string
        sqft = request.args.get("sqft", 0, type=float)

    # Make prediction
    prediction = model.predict([[sqft]])[0]

    return jsonify({"predicted_price": prediction})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
