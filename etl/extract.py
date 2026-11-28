from sklearn.datasets import fetch_california_housing

# Récupération du dataset
housing = fetch_california_housing(as_frame=True)

# Conversion en DataFrame
df = housing.frame

# Affichage des 5 premières lignes
print(df.head())

# Dimensions du dataset
print(df.shape)
df.to_csv("data/california_housing_raw.csv", index=False)

print("Extraction completed successfully!")