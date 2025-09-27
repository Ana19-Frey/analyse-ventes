import pandas as pd
import matplotlib.pyplot as plt

# Données
data={
    "Produit":["Chaussures", "T-shit", "Pantalon", "Veste", "Sac", "Robe", "Jupe"],
    "Prix_unitaire": [100,200,500,1000,1500,2000,1000],
    "Quantité_vendue": [100,20,13,90,25,50,70]
}

df = pd.DataFrame(data)

# Calcul
df["Chiffre_affaires"] = df["Prix_unitaire"] * df["Quantité_vendue"]
chiffre_affaires_total= df["Chiffre_affaires"].sum()
produit_plus_vendu=df.loc[df["Quantité_vendue"].idxmax(), "Produit"]
produit_plus_rentable=df.loc[df["Chiffre_affaires"].idxmax(), "Produit"]

print("Résultats de l'analyse:")
print(df)
print(f"\n Chiffre d'affaires total: {chiffre_affaires_total} FCFA")
print(f"Produit le plus vendu: {produit_plus_vendu}")
print(f"Produit le plus rentable: {produit_plus_rentable}")

# Visualisation
plt.bar(df["Produit"], df["Chiffre_affaires"], color="orange")
plt.title("Chiffre d'affaires par produit")
plt.xlabel("Produit")
plt.ylabel("Chiffres d'affaires (FCFA)")
plt.savefig("chiffre_affaires.png")
plt.show()