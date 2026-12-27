## Code Python pour TP 221
## Libre à vous de compléter le code comme bon vous semble (graphes, ...)

# Importation des bibliothèques
import numpy as np
import matplotlib.pyplot as plt


## Partie A : Tracé de la conductivité corrigée en fonction du volume ajouté

Ca = 0,5
Vi = 20
Vaj = np.linspace(0,20,21)

sigma = np.array()  # Données expérimentales de conductivité
sigmacorr =         # Calcul de la conductivité corrigée

a,b = np.polyfit(Vaj, sigmacorr, 1) # Régression linéaire

# Graphe des données et de la régression linéaire
plt.scatter(Vaj, sigmacorr, label='Données')
plt.plot(Vaj, a*Vaj+b, label='Regression linéaire')
plt.xlabel('Volume ajouté')
plt.ylabel('Conductivité corrigée')
plt.legend()
plt.show()


## Partie B : Détermination de l'incertitude-type sur la concentration massique en ion calcium

# Données
M = 40,1
C1 = 0,400
u_C1 = C1/100
V0 = 20
Veq =

# Tirage aléatoire
# Rappel spécification :
    # Loi normale : np.random.normal(moyenne, écart-type, N)
    # Loi uniforme : np.random.uniform(min, max, N)

N = 100000
C1_sim =
V0_sim =
Veq_sim =

# Calcul de la grandeur voulue
c_Ca =

# Moyenne et écart-type
c_moy = np.mean(c_Ca)
u_c = np.std(c_Ca, ddof = 1)
print('concentration en masse moyenne : ', c_moy, '\n', 'incertitude-type ', u_c)


# Quelques histogrammes
plt.figure(figsize=(12, 6))
plt.subplot(1, 3, 1)
plt.hist(C1_sim, bins=50)
plt.title("Histogramme de C1")
plt.subplot(1, 3, 2)
plt.hist(Veq_sim, bins=50)
plt.title("Histogramme de Veq")
plt.subplot(1, 3, 3)
plt.hist(c_Ca, bins=50)
plt.title("Histogramme de c")

plt.tight_layout()
plt.show()