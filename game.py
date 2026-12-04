import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
VARIABLES = ["weight", "horsepower", "cylinders"]
TARGET = "conso_l100km"

def train_ai(path="voitures.csv"):
    cars = pd.read_csv(path)
    X_train, X_test, y_train, y_test = train_test_split(
        cars[VARIABLES], cars[TARGET], test_size=0.2, random_state=42)
    modele = LinearRegression()
    modele.fit(X_train, y_train)
    test = cars.loc[X_test.index]
    return modele, test

def train_easy_ai(path="voitures.csv", nb_cars=20):
    cars = pd.read_csv(path)
    X_train, X_test, y_train, y_test = train_test_split(
        cars[VARIABLES], cars[TARGET], test_size=0.2, random_state=42)
    X_small = X_train.sample(nb_cars)
    y_small = y_train.loc[X_small.index]
    modele = LinearRegression()
    modele.fit(X_small, y_small)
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

def play_game(modele, test, nb_rounds=5):
    cars = test.sample(nb_rounds)
    score_player = 0
    score_ai = 0
    errors_player = []
    errors_ai = []

    for _, car in cars.iterrows():
        print(car["name"], "-", car["weight"], "kg,", car["horsepower"], "ch,", car["cylinders"], "cm3")

        while True:
            player = read_propositions(input("Votre estimation (L/100 km) : "))
            if player:
                break

        ai = modele.predict(pd.DataFrame([car[VARIABLES]]))[0]
        real = car[TARGET]

        winner = compare(player, ai, real)
        if winner == "player":
            score_player += 1
        elif winner == "ai":
            score_ai += 1
        errors_player.append(abs(player - real))
        errors_ai.append(abs(ai - real))

        print("Vraie conso :", real, "| Vous :", player, "| IA :", round(ai, 1), "-> gagnant :", winner)
        print("Score : vous", score_player, "-", score_ai, "IA")
        print()

    print("Partie terminée !")
    print("Votre erreur moyenne :", round(sum(errors_player) / len(errors_player), 2))
    print("Erreur moyenne de l'IA :", round(sum(errors_ai) / len(errors_ai), 2))

if __name__ == "__main__":
    level = input("Niveau facile ? (o/n) : ")
    if level == "o":
        modele, test = train_easy_ai()
    else:
        modele, test = train_ai()
    play_game(modele, test)