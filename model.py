import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

data = pd.read_csv("House_Rent_Dataset.csv")

X = data[["BHK", "Size", "Bathroom"]]
y = data["Rent"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

def predict_rent(bhk, size, bathroom):
    prediction = model.predict([[bhk, size, bathroom]])
    return prediction[0]