class Scenario:
    def __init__(self,nom):
        self.nom=nom
        self.vitesse_voiture = 8
        self.mode_manuel=False
        self.orange_clignotant =False
        self.durees_feu={"vert":10000,"orange":4000,"rouge":14000}
        self.nb_voitures = 9  # Nombre de voitures par défaut
        self.configurer()

    def configurer(self):
        if self.nom=="normal":
            self.nb_voitures = 6  # Moins de voitures en période normale
        elif self.nom=="pointe":
            self.vitesse_voiture=3
            self.durees_feu={"vert":15000,"orange":2000,"rouge":17000}
            self.nb_voitures = 11  # Maximum de voitures en heure de pointe
        elif self.nom=="nuit":
            self.orange_clignotant=True
            self.vitesse_voiture=5
            self.durees_feu={"vert":10000,"orange":4000,"rouge":14000}
            self.nb_voitures = 4  # Encore moins de voitures la nuit
        elif self.nom=="manuel":
            self.mode_manuel=True
            self.nb_voitures = 9  # Nombre moyen en mode manuel
    def appliquer_au_feu(self,feu):
        feu.durees=self.durees_feu
        feu.mode_manuel=self.mode_manuel
        feu.clignotant=self.orange_clignotant
        if self.orange_clignotant:
            feu.clignotant=True
            feu.etat="orange"
            feu.compteur=500
        else:
            feu.clignotant = False
            feu.etat = feu.etat_initial
            feu.compteur = feu.durees[feu.etat]
        if feu.position == "verticale":
            feu.afficher(14.5)
        else:
            feu.afficher()
    def appliquer_au_voitures(self,voitures):
        # Appliquer la vitesse et gérer la visibilité selon le nombre de voitures
        for i, v in enumerate(voitures):
            if i < self.nb_voitures:
                v.deplacer=self.vitesse_voiture
                v.afficher()  # Montrer la voiture
            else:
                v.cacher()  # Cacher la voiture si elle dépasse le nombre autorisé
