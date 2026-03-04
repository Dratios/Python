import numpy as np
import matplotlib.pyplot as plt
from matplotlib.table import Table

# Constante gravitationnelle (en m^3 kg^(-1) s^(-2))
G = 6.67430e-11  

# Classe pour représenter un objet céleste
class Corps:
    def __init__(self, nom, masse, position, vitesse):
        self.nom = nom
        self.masse = masse
        self.position = np.array(position, dtype='float64')
        self.vitesse = np.array(vitesse, dtype='float64')
        self.force = np.array([0.0, 0.0], dtype='float64')

    def maj_force(self, autres_corps):
        self.force = np.array([0.0, 0.0], dtype='float64')
        
        for autre in autres_corps:
            if autre != self:
                delta_pos = autre.position - self.position
                distance = np.linalg.norm(delta_pos)
                
                if distance == 0:
                    continue

                force_magnitude = G * self.masse * autre.masse / distance**2
                force_direction = delta_pos / distance
                
                self.force += force_magnitude * force_direction

    def maj_position_et_vitesse(self, dt):
        acceleration = self.force / self.masse
        self.vitesse += acceleration * dt
        self.position += self.vitesse * dt

# Créer les corps (par exemple le Soleil, la Terre, et Mars)
soleil = Corps("Soleil", masse=1.989e30, position=[0, 0], vitesse=[0, 0])
terre = Corps("Terre", masse=5.972e24, position=[1.496e11, 0], vitesse=[0, 29780])  # 29.78 km/s
mars = Corps("Mars", masse=6.4171e23, position=[2.279e11, 0], vitesse=[0, 24077])  # 24.077 km/s

# Liste des corps dans le système
corps_celestes = [soleil, terre, mars]

# Paramètres de la simulation
dt = 24 * 3600  # Pas de temps (1 jour)
temps_total = 365 * 24 * 3600  # 1 an de simulation

# Stocker les positions et les vecteurs pour tracer
positions = {corps.nom: [] for corps in corps_celestes}
vitesse_vecteurs = {corps.nom: [] for corps in corps_celestes}
force_vecteurs = {corps.nom: [] for corps in corps_celestes}
difference_vecteurs = {corps.nom: [] for corps in corps_celestes}

# Échelle pour les flèches
echelle_vitesse = 1e6  
echelle_force = 1e23  

# Boucle de simulation
for step in range(int(temps_total // dt)):
    for corps in corps_celestes:
        corps.maj_force(corps_celestes)

    for corps in corps_celestes:
        corps.maj_position_et_vitesse(dt)
        positions[corps.nom].append(corps.position.copy())

        # Stocker les vecteurs de vitesse et de force tous les 30 jours
        if step % 30 == 0:
            vitesse_vecteurs[corps.nom].append(corps.vitesse.copy())
            force_vecteurs[corps.nom].append(corps.force.copy())
            # Calculer la différence entre la force et la vitesse
            diff = corps.force - corps.vitesse
            difference_vecteurs[corps.nom].append(diff.copy())

# Affichage final des trajectoires et des vecteurs
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 8))

# Tracé des trajectoires
for corps in corps_celestes:
    positions_arr = np.array(positions[corps.nom])
    
    ax1.plot(positions_arr[:, 0], positions_arr[:, 1], label=corps.nom)

    # Tracer les vecteurs à chaque 30 jours
    for i in range(0, len(positions_arr), 30):
        ax1.quiver(positions_arr[i, 0], positions_arr[i, 1], 
                   corps.vitesse[0], corps.vitesse[1], 
                   color='blue', scale=echelle_vitesse)
        ax1.quiver(positions_arr[i, 0], positions_arr[i, 1], 
                   corps.force[0], corps.force[1], 
                   color='red', scale=echelle_force)

# Tracé du Soleil
ax1.scatter([0], [0], color='yellow', label='Soleil')
ax1.legend()
ax1.set_title('Simulation du système solaire simplifié avec trajectoires et vecteurs')
ax1.set_xlabel('Position X (m)')
ax1.set_ylabel('Position Y (m)')
ax1.grid()

# Préparation du tableau des vecteurs
# Créer un tableau pour les valeurs de vecteurs de vitesse, force et leurs différences
table_data = []
headers = ["Corps", "Vitesse (vx, vy)", "Force (fx, fy)", "Différence (dfx, dfy)"]
table_data.append(headers)

for corps in corps_celestes:
    for i in range(len(vitesse_vecteurs[corps.nom])):
        v = vitesse_vecteurs[corps.nom][i]
        f = force_vecteurs[corps.nom][i]
        diff = difference_vecteurs[corps.nom][i]
        table_data.append([corps.nom, f"({v[0]:.2e}, {v[1]:.2e})", f"({f[0]:.2e}, {f[1]:.2e})", f"({diff[0]:.2e}, {diff[1]:.2e})"])

# Créer un tableau avec matplotlib
table = ax2.table(cellText=table_data, cellLoc='center', loc='center')
table.auto_set_font_size(False)
table.set_fontsize(10)
table.scale(1.2, 1.2)
ax2.axis('off')

plt.tight_layout()
plt.show()
