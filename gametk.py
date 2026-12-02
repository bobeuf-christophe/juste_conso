import pandas as pd
import tkinter as tk

from game import train_ai, read_propositions, compare, VARIABLES, TARGET

# Préparer la partie
modele, test = train_ai()
cars = test.sample(5)
index = 0
score_player = 0
score_ai = 0
total_error_player = 0
total_error_ai = 0


def show_car():
    car = cars.iloc[index]
    car_label["text"] = (car["car_name"] + "\n" + str(car["weight"]) + " kg, "
                         + str(car["horsepower"]) + " ch, "
                         + str(car["cylinders"]) + " cm3")


def validate():
    global index, score_player, score_ai, total_error_player, total_error_ai

    player = read_propositions(entry.get())
    if player is None:
        result_label["text"] = "Saisie invalide, entrez un nombre positif."
        return

    car = cars.iloc[index]
    ai = modele.predict(pd.DataFrame([car[VARIABLES]]))[0]
    real = car[TARGET]

    winner = compare(player, ai, real)
    if winner == "player":
        score_player += 1
    if winner == "ai":
        score_ai += 1
    total_error_player += abs(player - real)
    total_error_ai += abs(ai - real)

    result_label["text"] = ("Vraie conso : " + str(real) + " | Vous : " + str(player)
                            + " | IA : " + str(round(ai, 1)))
    score_label["text"] = "Score : vous " + str(score_player) + " - " + str(score_ai) + " IA"
    entry.delete(0, tk.END)

    index += 1
    if index < len(cars):
        show_car()
    else:
        car_label["text"] = ("Partie terminée !\n"
                             + "Votre erreur moyenne : " + str(round(total_error_player / len(cars), 2)) + "\n"
                             + "Erreur moyenne de l'IA : " + str(round(total_error_ai / len(cars), 2)))
        button["state"] = "disabled"


window = tk.Tk()
window.title("La Juste Conso contre l'IA")

car_label = tk.Label(window, font=("Arial", 14))
car_label.pack(padx=20, pady=10)

tk.Label(window, text="Votre estimation (L/100 km) :").pack()
entry = tk.Entry(window)
entry.pack(pady=5)

button = tk.Button(window, text="Valider", command=validate)
button.pack(pady=5)

result_label = tk.Label(window)
result_label.pack(pady=5)

score_label = tk.Label(window, text="Score : vous 0 - 0 IA")
score_label.pack(pady=10)

show_car()
window.mainloop()