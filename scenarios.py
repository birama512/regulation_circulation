class Scenario:
    def __init__(self,nom):
        self.nom=nom
        self.vitesse_voiture = 8
        self.interval_voiture =2000
        self.mode_manuel=False
        self.orange_clignotant =False
        self.durees_feu={"vert":10000,"orange":4000,"rouge":14000}
        self.configurer()

    def configurer(self):
        if self.nom=="normal":
            pass
        elif self.nom=="pointe":
            self.vitesse_voiture=3
            self.interval_voiture=1000
            self.durees_feu={"vert":15000,"orange":2000,"rouge":10000}
        elif self.nom=="nuit":
            self.orange_clignotant=True
            self.vitesse_voiture=7
            self.durees_feu = None
        elif self.nom=="manuel":
            self.mode_manuel=True
    def appliquer_au_feu(self,feu):
        feu.durees=self.durees_feu
        feu.mode_manuel=self.mode_manuel
        if self.orange_clignotant:
            feu.etat="orange"
    def appliquer_au_voitures(self,voitures):
        for v in voitures:
            v.deplacer=self.vitesse_voiture
