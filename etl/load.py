import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text, URL

# Charger les variables du fichier .env
load_dotenv()

# Configuration de la connexion
url = URL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)

# Création du moteur de connexion
engine = create_engine(url)

# Test de connexion
with engine.connect() as conn:
    result = conn.execute(text("SELECT current_database();"))
    print("Connexion réussie :", result.scalar())
import pandas as pd

# Lecture des données transformées
df = pd.read_csv("data/california_housing_clean.csv")

# Chargement dans PostgreSQL
df.to_sql(
    name="housing_staging",
    con=engine,
    if_exists="replace",
    index=False
)

print("Chargement réussi !")
print("Nombre de lignes chargées :", len(df))