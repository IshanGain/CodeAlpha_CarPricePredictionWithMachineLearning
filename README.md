CAR PRICE PREDICTION (INTERNSHIP PROJECT BY CODEALPHA):
- This project predicts the selling price of a used car using a Linear Regression model. The model estimates the price based on key vehicle attributes: present showroom price (in lakhs), kilometers driven, car age (years), number of previous owners, fuel type (Petrol/Diesel/CNG), seller type (Dealer/Individual), and transmission type (Manual/Automatic). The predictions are served through a clean web interface where users can enter these details and instantly see the estimated selling price.

LIVE DEMO:
- https://codealpha-met3.onrender.com

FEATURES:
- Implements a Linear Regression model for car price prediction.
- Uses car data.csv as the dataset for training and evaluation.
- Jupyter notebook CarPrice.ipynb for data preprocessing, EDA, feature engineering, and model training.
- Saved model file car_price_model.pkl for reuse without retraining.
- Web app built in app.py using templates from the templates/ folder for user-friendly predictions.

INSTALLATION:
- git clone https://github.com/IshanGain/CodeAlpha_CarPricePredictionWithMachineLearning.git
- cd CodeAlpha_CarPricePredictionWithMachineLearning
- pip install -r requirements.txt

- Make sure Python and all packages listed in requirements.txt are installed in your environment.

USAGE (Run the notebook) :
1. Open CarPrice.ipynb in Jupyter/VS Code.
2. Run cells to:
   - Load car data.csv.
   - Preprocess data (handle categorical features, scaling/encoding).
   - Train and evaluate the Linear Regression model (check metrics like R² and MAE).
3. (Optional) Save or update car_price_model.pkl after retraining.

RUN THE WEB APP:
- python app.py
- Open the URL displayed in the terminal.
- Enter car details in the form, submit, and the app will display the predicted selling price using the trained Linear Regression model.

PROJECT STRUCTURE:
- CodeAlpha_CarPricePredictionWithMachineLearning/
- ├── CarPrice.ipynb        # Notebook: EDA + model training
- ├── app.py                # Web app for predictions
- ├── car data.csv          # Dataset
- ├── car_price_model.pkl   # Trained Linear Regression model
- ├── templates/            # HTML templates for UI
- ├── requirements.txt      # Dependencies
- └── README.md             # Project documentation
