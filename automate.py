# Représentation de l'automate sous forme de dictionnaire
automate = {
    'q0': {'0': 'q2', '1': 'q1'},
    'q1': {'0': 'q3', '1': 'q0'},
    'q2': {'0': 'q0', '1': 'q3'},
    'q3': {'0': 'q1', '1': 'q2'}
}

# État initial
etat_initial = 'q0'

# États finaux (ici on suppose que l'état q0 est final)
etats_finaux = ['q0']  # État final

# Fonction qui simule le parcours d'un automate pour un mot donné
def simuler_automate(automate, etat_initial, etats_finaux, mot):
    etat_actuel = etat_initial
    print(f"Début du parcours : {etat_actuel}")  # Suivi de l'état initial
    for symbole in mot:
        if symbole in automate[etat_actuel]:
            etat_actuel = automate[etat_actuel][symbole]
            print(f"Symbole : {symbole}, nouvel état : {etat_actuel}")  # Suivi de chaque transition
        else:
            print(f"Symbole '{symbole}' non reconnu depuis l'état '{etat_actuel}'")
            return False  # Si le symbole n'est pas dans les transitions, le mot est rejeté
    print(f"Fin du parcours : {etat_actuel}")  # Suivi de l'état final
    return etat_actuel in etats_finaux  # Vérifie si on est dans un état final après avoir parcouru tout le mot

def reconnaitre_mot(mot):
    return simuler_automate(automate, etat_initial, etats_finaux, mot)

mots_a_tester = ["0101", "0110", "1010", "1111", "0000", "010010", "010101"]
for mot in mots_a_tester:
    resultat = reconnaitre_mot(mot)
    print(f"Le mot '{mot}' est accepté ? {resultat}")
    print("---")
