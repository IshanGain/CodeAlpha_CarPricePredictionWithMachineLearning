import pickle
with open('car_price_model.pkl', 'rb') as f:
    model = pickle.load(f)
print('Model loaded successfully')