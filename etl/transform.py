import pandas as pd

# Lecture des données brutes
df = pd.read_csv("data/california_housing_raw.csv")

# Dimensions
print("Dimensions :", df.shape)

# Types des colonnes
print("\nTypes des données :")
print(df.dtypes)

# Valeurs manquantes
print("\nValeurs manquantes :")
print(df.isnull().sum())

# Doublons
print("\nNombre de doublons :")
print(df.duplicated().sum())

# Statistiques descriptives
print("\nStatistiques :")
print(df.describe())
# Nombre total de valeurs manquantes
print("\nTotal valeurs manquantes :")
print(df.isnull().sum().sum())

# Affichage des 5 valeurs les plus élevées
print("\nValeurs atypiques AveRooms :")
print(df.nlargest(5, "AveRooms"))

# Standardisation des noms de colonnes
df = df.rename(columns={
    "MedInc": "median_income",
    "HouseAge": "house_age",
    "AveRooms": "avg_rooms",
    "AveBedrms": "avg_bedrooms",
    "Population": "population",
    "AveOccup": "avg_occupancy",
    "Latitude": "latitude",
    "Longitude": "longitude",
    "MedHouseVal": "median_house_value"
})

print("\nNouvelles colonnes :")
print(df.columns.tolist())

# Conversion des valeurs monétaires en dollars
df["median_income"] = (df["median_income"] * 10000).round(2)

df["median_house_value"] = (df["median_house_value"] * 100000).round(2)

# Vérification des résultats
print("\nValeurs après conversion :")
print(df[["median_income", "median_house_value"]].head())

# Validation finale
print("\nDimensions finales :", df.shape)
print("Valeurs manquantes :", df.isnull().sum().sum())
print("Doublons :", df.duplicated().sum())

# Sauvegarde des données transformées
df.to_csv("data/california_housing_clean.csv", index=False)

print("\nTransformation completed successfully!")