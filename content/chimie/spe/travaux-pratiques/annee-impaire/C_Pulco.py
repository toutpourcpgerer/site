import numpy as np
import matplotlib.pyplot as plt

# Valeurs expérimentales
Vfiole = 50e-3
Vprel = 5e-3
V0 = 20e-3
Cs =
Veq =

# Incertitudes-types
Dfiole = 0.12e-3    # Demi-étendue fiole 50 mL
Dprel = 0.03e-3     # Demi-étendue pipette 5 mL
DV0 =
uCs =
DVeq =

# Création des tableaux
N = 100000
Tfiole = Vfiole + np.random.uniform(-Dfiole, Dfiole, N)
Tprel = Vprel + np.random.uniform(-Dprel, Dprel, N)
TV0 = V0 + np.random.uniform(-DV0, DV0, N)
TCs = Cs + np.random.normal(0, uCs, N)
TVeq =
Cacide =

# Extraction des données de la simulation
C_moy = np.mean(Cacide)
u_C = np.std(Cacide, ddof=1)

# Affichage
print("concentration en acide :",c_moy,"incertitude-type :", u_c)

# Plots des histogrammes
plt.figure(figsize=(15, 8))
plt.subplot(1, 3, 1)
plt.hist(TV0, bins=50)
plt.title("Histogramme de V0")
plt.subplot(1, 3, 2)
plt.hist(TCs, bins=50)
plt.title("Histogramme de Cs")
plt.subplot(1, 3, 3)
plt.hist(Cacide, bins=50)
plt.title("Histogramme de Cacide")

plt.tight_layout()
plt.show()