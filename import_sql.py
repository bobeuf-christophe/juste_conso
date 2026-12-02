import sqlite3
import pandas as pd

cars = pd.read_csv("cars_extract.csv")
cars.index.name = "id"

conn = sqlite3.connect("cars.db")
cars.to_sql("cars", conn, if_exists="replace")
conn.close()

print(len(cars), "voitures importées dans cars.db")