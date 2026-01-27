class Scenario:
    def __init__(self,nom):
        self.nom=nom
        self.vitesse_voiture = 8
        self.mode_manuel=False
        self.orange_clignotant =False
        self.durees_feu={"vert":10000,"orange":4000,"rouge":14000}
        self.nombre_voiture=7
        self.configurer()

    def configurer(self):
        if self.nom=="normal":
            pass
        elif self.nom=="pointe":
            self.vitesse_voiture=5
            self.durees_feu={"vert":15000,"orange":2000,"rouge":17000}
            self.nombre_voiture=13
        elif self.nom=="nuit":
            self.orange_clignotant=True
            self.vitesse_voiture=5
            self.durees_feu={"vert":10000,"orange":4000,"rouge":14000}
            self.nombre_voiture=4
        elif self.nom=="manuel":
            self.mode_manuel=True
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
        for i,v in enumerate(voitures):
            if i<self.nombre_voiture:
                v.reset()
                v.deplacer=self.vitesse_voiture
                v.afficher()
            else:
                v.cacher()

