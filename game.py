import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
VARIABLES = ["weight", "horsepower", "cylinders"]
TARGET = "conso_l100km"

def train_ai(path="cars.csv"):
    cars = pd.read_csv(path)
    X_train, X_test, y_train, y_test = train_test_split(
        cars[VARIABLES], cars[TARGET], test_size=0.2, random_state=42)
    modele = LinearRegression()
    modele.fit(X_train, y_train)
    test = cars.loc[X_test.index]
    return modele, test

def read_propositions(text):
    try:
        value = float(text.replace(",", "."))
    except ValueError:
        return None
    if value <= 0:
        return None
    return value

def compare(proposition_player, proposition_ai, real_value):
    player = abs(proposition_player - real_value)
    ai = abs(proposition_ai - real_value)
    if player < ai:
        return "player"
    if ai < player:
        return "ai"
    return "draw"

print(read_propositions("aq"))
#print(train_ai())