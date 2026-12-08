import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("data.csv")
X = 13
Y = 4

# 1. Toate valorile pentru toate coloanele (Durata, Puls, MaxPuls, Calorii)
df.plot(title="Toate valorile")
plt.tight_layout()
plt.show()

# 2. Primele X = 13 valori pentru Durata, Puls, Calorii
df[["Durata", "Puls", "Calorii"]].head(X).plot(marker="o", title=f"Primele {X} valori")
plt.show()

# 3. Ultimele Y = 4 valori pentru Durata si Puls (X = 13 -> X % 6 == 1)
# Verifică în tabelul din Tema1.v0.3.pdf culorile și markerul exacte pentru restul X % 6 == 1
ultimele = df[["Durata", "Puls"]].tail(Y)
plt.plot(ultimele.index, ultimele["Durata"], color="blue", marker="o", label="Durata")
plt.plot(ultimele.index, ultimele["Puls"], color="red", marker="o", label="Puls")
plt.title(f"Ultimele {Y} valori")
plt.legend()
plt.show()