import pandas as pd

INPUT_FILE = "cars.csv"
OUTPUT_FILE = "cars_extract.csv"
COLUMNS = ["car_name", "model_year", "weight", "horsepower", "displacement", "mpg"]

# Lire le fichier de départ
cars = pd.read_csv(INPUT_FILE)

# Vérifier que les colonnes demandées existent
for column in COLUMNS:
    if column not in cars.columns:
        print("Colonne introuvable :", column)
        print("Colonnes disponibles :", list(cars.columns))
        exit()
        
# Supprime les données non conformes
cars = cars[cars["horsepower_imputed"] == False]

# Garder seulement les colonnes choisies
extract = cars[COLUMNS].copy()

# Conversion du poids : livres (lb) -> kilogrammes (kg)
if "weight" in COLUMNS:
    extract["weight"] = (extract["weight"] * 0.453592).round().astype(int)

# Conversion de la consommation : miles par gallon (mpg) -> litres aux 100 km
if "mpg" in COLUMNS:
    extract["mpg"] = (235.215 / extract["mpg"]).round(1)
    extract = extract.rename(columns={"mpg": "conso_l100km"})

# Conversion de la cylindrée : pouces cubes -> cm3
if "displacement" in COLUMNS:
    extract["displacement"] = (extract["displacement"] * 16.387).round().astype(int)
    extract = extract.rename(columns={"displacement": "cylinders"})

if "displacement" in COLUMNS:
    extract = extract.rename(columns={"model_year": "year"})

if "displacement" in COLUMNS:
    extract = extract.rename(columns={"car_name": "name"})

# Écrire le nouveau fichier
extract.to_csv(OUTPUT_FILE, index=False)

print(len(extract), "lignes écrites dans", OUTPUT_FILE)