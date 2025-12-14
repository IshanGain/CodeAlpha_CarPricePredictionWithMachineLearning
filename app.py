from flask import Flask, render_template, request
import numpy as np
import pickle

app = Flask(__name__)

# Load trained model
with open("car_price_model.pkl", "rb") as file:
    model = pickle.load(file)

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    error = None
    form_data = {}

    if request.method == "POST":
        try:
            present_price = float(request.form["present_price"])
            kms_driven = int(request.form["kms_driven"])
            owner = int(request.form["owner"])
            car_age = int(request.form["car_age"])

            fuel_type = request.form["fuel_type"]
            seller_type = request.form["seller_type"]
            transmission = request.form["transmission"]

            # Encoding
            fuel_diesel = 1 if fuel_type == "Diesel" else 0
            fuel_petrol = 1 if fuel_type == "Petrol" else 0
            seller_individual = 1 if seller_type == "Individual" else 0
            trans_manual = 1 if transmission == "Manual" else 0

            input_data = np.array([[present_price, kms_driven, owner, car_age,
                                    fuel_diesel, fuel_petrol,
                                    seller_individual, trans_manual]])

            prediction = round(model.predict(input_data)[0], 2)

            # Store form data to repopulate
            form_data = {
                'present_price': request.form["present_price"],
                'kms_driven': request.form["kms_driven"],
                'owner': request.form["owner"],
                'car_age': request.form["car_age"],
                'fuel_type': fuel_type,
                'seller_type': seller_type,
                'transmission': transmission
            }
        except Exception as e:
            error = str(e)

    return render_template("index.html", prediction=prediction, error=error, **form_data)

if __name__ == "__main__":
    app.run(debug=True)
