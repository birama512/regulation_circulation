import turtle
import scenarios
screen = turtle.Screen()
turtle.tracer(0)
screen.setup(600, 400)
simulation_active = True
simulation_pause = False
scenario_actuel = "normal"
simulation_reset=False
simulation_stop= False
manuel_vertical_rouge=False
manuel_horizontale_rouge=False
manuel_vertical_orange=False
manuel_horizontale_orange=False
manuel_vertical_vert=False
manuel_horizontale_vert=False
scenario_nuit=False
feu_actuel = None
info = turtle.Turtle()
info.hideturtle()
info.penup()
boutons=[]
tableau=[]
class Bouton:
    def __init__(self, x, y, couleur, msg, symbole, taille,action):
        self.x = x
        self.y = y
        self.couleur = couleur
        self.msg = msg
        self.symbole = symbole
        self.taille = taille
        self.t = turtle.Turtle()
        self.t.hideturtle()
        self.t.penup()
        self.t.speed(0)
        self.largeur = 50
        self.hauteur = 50
        self.action=action
        boutons.append(self)
        self.dessiner()

    def dessiner(self):
        self.t.goto(self.x, self.y)
        self.t.color(self.couleur)
        self.t.write(self.symbole, font=("Arial", self.taille, "bold"))

    def afficher(self):
        info.clear()
        info.goto(self.x, self.y - 20)
        info.color(self.couleur)
        info.write(self.msg, font=("Arial", 14, "normal"))

def click(x,y):
    for b in boutons:
        if b.x < x < b.x + b.largeur and b.y < y < b.y + b.hauteur:
            b.action()
            screen.update()

def check_hover():
        x, y = screen.cv.winfo_pointerx(), screen.cv.winfo_pointery()
        sx, sy = screen.cv.winfo_rootx(), screen.cv.winfo_rooty()
        mx = x - sx - screen.window_width() // 2
        my = screen.window_height() // 2 - (y - sy)
        info.clear()
        for b in boutons:
            if (b.x < mx < b.x + b.largeur and b.y < my < b.y + b.hauteur):
                b.afficher()
        screen.ontimer(check_hover, 100)

screen.onclick(click)
check_hover()

def afficher_infos():
    info.clear()
    info.goto(-420, 250)
    info.write(f"Scénario : {scenario_actuel.upper()}",
               font=("Arial", 14, "bold"))
    info.goto(-420, 220)
    if feu_actuel:
        info.write(f"Feu : {feu_actuel.getetat().upper()}",
                   font=("Arial", 14, "bold"))

def ecrire_texte(position):
    t=turtle.Turtle()
    t.hideturtle()
    t.penup()
    if position=="verticale":
        t.goto(-600,168)
        message="verticale"
    else:
        t.goto(-600,120)
        message="horizontale"
    t.pendown()
    t.write(message,font=("Arial", 17, "normal"))

def play():
    global simulation_active, simulation_pause,simulation_stop
    if simulation_stop:
        return
    simulation_active = True
    simulation_pause = False
    afficher_infos()

def pause():
    global simulation_pause,simulation_active
    simulation_pause = True
    simulation_active= True
    afficher_infos()

def stop():
    global simulation_active,simulation_stop
    simulation_active = False
    simulation_stop=True
    afficher_infos()

def init(*args):
    global tableau
    for e in args:
        if e is None:
            continue
    tableau=list(args)

def reset():
    global simulation_reset,simulation_active,simulation_pause,manuel_vertical_rouge,manuel_horizontale_rouge
    global manuel_horizontale_orange,manuel_vertical_orange,manuel_vertical_vert,manuel_horizontale_vert,scenario_actuel
    simulation_reset=True
    simulation_active = False
    simulation_pause = False
    scenario_actuel="normal"
    scenario_normal()
    tableau[0].reset()
    tableau[1].reset()
    tableau[2].reset()
    tableau[3].reset()
    tableau[4].reset()
    tableau[5].reset()
    tableau[6].reset()
    tableau[7].reset()
    tableau[8].reset()
    tableau[9].reset()
    tableau[10].reset()
    tableau[11].reset()
    tableau[12].reset()
    tableau[13].reset()
    tableau[14].reset()
    tableau[15].reset()
    tableau[16].reset()
    simulation_reset=False
    simulation_active = True
    manuel_horizontale_rouge=False
    manuel_vertical_rouge=False
    manuel_vertical_orange=False
    manuel_horizontale_orange=False
    manuel_vertical_vert = False
    manuel_horizontale_vert = False
    tableau[9].clignotant=False
    tableau[10].clignotant=False
    tableau[11].clignotant=False
    tableau[12].clignotant=False



def scenario_normal():
    voitures=[tableau[0],tableau[1],tableau[2],tableau[3],tableau[5],tableau[6],tableau[7],tableau[8],tableau[13],tableau[14],tableau[15],tableau[16],tableau[4]]
    global scenario_actuel
    scenario_actuel = "normal"
    tableau[9].reset()
    tableau[10].reset()
    tableau[11].reset()
    tableau[12].reset()
    scen=scenarios.Scenario('normal')
    scen.appliquer_au_feu(tableau[9])
    scen.appliquer_au_feu(tableau[10])
    scen.appliquer_au_feu(tableau[11])
    scen.appliquer_au_feu(tableau[12])
    scen.appliquer_au_voitures(voitures)
    afficher_infos()

def scenario_pointe():
    voitures=[tableau[0],tableau[1],tableau[2],tableau[3],tableau[4],tableau[5],tableau[6],tableau[7],tableau[8],tableau[13],tableau[14],tableau[15],tableau[16]]
    global scenario_actuel
    scenario_actuel = "pointe"
    scen=scenarios.Scenario('pointe')
    scen.appliquer_au_feu(tableau[9])
    scen.appliquer_au_feu(tableau[10])
    scen.appliquer_au_feu(tableau[11])
    scen.appliquer_au_feu(tableau[12])
    scen.appliquer_au_voitures(voitures)
    afficher_infos()

def scenario_nuit():
    voitures=[tableau[15],tableau[1],tableau[2],tableau[3],tableau[4],tableau[5],tableau[6],tableau[7],tableau[8],tableau[13],tableau[14],tableau[16],tableau[0]]
    global scenario_actuel
    scenario_actuel = "nuit"
    scen=scenarios.Scenario('nuit')
    tableau[9].clignotant=True
    tableau[10].clignotant=True
    tableau[11].clignotant=True
    tableau[12].clignotant=True
    tableau[9].compteur=0
    tableau[10].compteur=0
    tableau[11].compteur=0
    tableau[12].compteur=0
    scen.appliquer_au_feu(tableau[9])
    scen.appliquer_au_feu(tableau[10])
    scen.appliquer_au_feu(tableau[11])
    scen.appliquer_au_feu(tableau[12])
    scen.appliquer_au_voitures(voitures)
    afficher_infos()

def scenario_manuel():
    global scenario_actuel
    scenario_actuel = "manuel"
    afficher_infos()


def feu_rouge_verticale():
    global manuel_vertical_rouge
    if scenario_actuel == "manuel":
        manuel_vertical_rouge=True
        tableau[9].etat = "rouge"
        tableau[10].etat = "rouge"
        tableau[9].afficher(14.5)
        tableau[10].afficher(14.5)
        afficher_infos()

def feu_rouge_horizontale():
    global manuel_horizontale_rouge
    if scenario_actuel == "manuel":
        manuel_horizontale_rouge=True
        tableau[11].etat = "rouge"
        tableau[12].etat = "rouge"
        tableau[11].afficher()
        tableau[12].afficher()
        afficher_infos()

def feu_orange_verticale():
    global manuel_vertical_orange
    if scenario_actuel == "manuel":
        manuel_vertical_orange=True
        tableau[9].etat = "orange"
        tableau[10].etat = "orange"
        tableau[9].afficher(14.5)
        tableau[10].afficher(14.5)
        afficher_infos()
def feu_orange_horizontale():
    global manuel_horizontale_orange
    if scenario_actuel == "manuel":
        manuel_horizontale_orange=True
        tableau[11].etat = "orange"
        tableau[12].etat = "orange"
        tableau[11].afficher()
        tableau[12].afficher()
        afficher_infos()

def feu_vert_verticale():
    global manuel_vertical_vert
    if scenario_actuel == "manuel":
        manuel_vertical_vert=True
        tableau[9].etat = "vert"
        tableau[10].etat = "vert"
        tableau[9].afficher(14.5)
        tableau[10].afficher(14.5)
        tableau[2].rouler()
        tableau[3].rouler()
        tableau[4].rouler()
        tableau[6].rouler()
        tableau[8].rouler()
        tableau[13].rouler()
        tableau[14].rouler()
        afficher_infos()

def feu_vert_horizontale():
    global manuel_horizontale_vert
    if scenario_actuel == "manuel":
        manuel_horizontale_vert=True
        tableau[11].etat = "vert"
        tableau[12].etat = "vert"
        tableau[11].afficher()
        tableau[12].afficher()
        tableau[0].rouler()
        tableau[1].rouler()
        tableau[5].rouler()
        tableau[7].rouler()
        tableau[15].rouler()
        tableau[16].rouler()
        afficher_infos()

