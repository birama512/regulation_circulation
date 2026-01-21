import turtle
from database import display_logs, format_logs_for_display, reset_database, delete_database
from logger import log_event
screen = turtle.Screen()
turtle.tracer(0)
screen.setup(600, 400)
simulation_active = True
simulation_pause = False
scenario_actuel = "normal"
feu_actuel = None
info = turtle.Turtle()
info.hideturtle()
info.penup()
logs_display = turtle.Turtle()
logs_display.hideturtle()
logs_display.penup()
boutons=[]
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

def play():
    global simulation_active, simulation_pause
    simulation_active = True
    simulation_pause = False
    log_event("simulation", "play")
    afficher_infos()

def pause():
    global simulation_pause,simulation_active
    simulation_pause = True
    simulation_active= True
    log_event("simulation", "pause")
    afficher_infos()

def stop():
    global simulation_active
    simulation_active = False
    log_event("simulation", "stop")
    afficher_infos()

def reset():
    global simulation_active, simulation_pause
    simulation_active = False
    simulation_pause = False
    log_event("simulation", "reset")
    scenario_normal()
    afficher_infos()

def scenario_normal():
    global scenario_actuel
    scenario_actuel = "normal"
    log_event("scenario", "changement", scenario="normal")
    afficher_infos()

def scenario_pointe():
    global scenario_actuel
    scenario_actuel = "pointe"
    log_event("scenario", "changement", scenario="pointe")
    afficher_infos()

def scenario_nuit():
    global scenario_actuel
    scenario_actuel = "nuit"
    log_event("scenario", "changement", scenario="nuit")
    afficher_infos()

def scenario_manuel():
    global scenario_actuel
    scenario_actuel = "manuel"
    log_event("scenario", "changement", scenario="manuel")
    afficher_infos()


def feu_rouge():
    if scenario_actuel == "manuel" and feu_actuel:
        feu_actuel.etat = "rouge"
        feu_actuel.afficher()
        afficher_infos()

def feu_orange():
    if scenario_actuel == "manuel" and feu_actuel:
        feu_actuel.etat = "orange"
        feu_actuel.afficher()
        afficher_infos()

def feu_vert():
    if scenario_actuel == "manuel" and feu_actuel:
        feu_actuel.etat = "vert"
        feu_actuel.afficher()
        afficher_infos()

def afficher_logs_gui():
    """Affiche les logs directement dans l'interface GUI"""
    logs_display.clear()
    logs_display.goto(-300, 150)
    logs_display.color("black")
    text = format_logs_for_display()
    logs_display.write(text, font=("Arial", 10, "normal"))

def afficher_logs_console():
    """Affiche les logs dans la console"""
    display_logs()

def reinitialiser_base_donnees():
    """Réinitialise la base de données"""
    reset_database()
    log_event("database", "reset")
    logs_display.clear()
    afficher_infos()

def supprimer_base_donnees():
    """Supprime complètement la base de données"""
    delete_database()
    log_event("database", "suppression")
    logs_display.clear()
    afficher_infos()
