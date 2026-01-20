import turtle
from vehicles import Voiture
from turtle_scene import route_complete
import traffic_light
import gui
turtle.tracer(0)
screen = turtle.Screen()
screen.setup(1.0, 1.0)
route_complete()
screen.addshape("images/voiturerenault.gif")
screen.addshape("images/voiture4.gif")
screen.addshape("images/VV.gif")
screen.addshape("images/VG.gif")
voiture1=Voiture(-450,-70,"images/voiturerenault.gif","horizontale","droite")
voiture2=Voiture(-650,-70,"images/voiturerenault.gif","horizontale","droite")
voiture3=Voiture(15,-350,"images/voiture4.gif","verticale","haut")
voiture4=Voiture(15,-460,"images/voiture4.gif","verticale","haut")
voiture5 = Voiture(15,-570,"images/voiture4.gif","verticale","haut")
voiture6=Voiture(450,20,"images/VG.gif","horizontale","gauche")
voiture7=Voiture(-70,250,"images/VV.gif","verticale","bas")
voiture8=Voiture(600,20,"images/VG.gif","horizontale","gauche")
voiture9=Voiture(-70,375,"images/VV.gif","verticale","bas")
def fonction():
    if gui.simulation_active and not gui.simulation_pause:
        if traffic_light.feu4.getetat()=="rouge":
            voiture1.arreter()
            voiture2.arreter(voiture1)
        else:
            voiture1.rouler()
            voiture2.rouler()
        if traffic_light.feu1.getetat()=="rouge":
            voiture3.arreter()
            voiture4.arreter(voiture3)
            voiture5.arreter(voiture4)
        else:
            voiture3.rouler()
            voiture4.rouler()
            voiture5.rouler()
        if traffic_light.feu3.getetat() == "rouge":
            voiture6.arreter()
            voiture8.arreter(voiture6)
        else:
            voiture6.rouler()
            voiture8.rouler()
        if traffic_light.feu2.getetat() == "rouge":
            voiture7.arreter()
            voiture9.arreter(voiture7)
        else:
            voiture7.rouler()
            voiture9.rouler()
        voiture1.deplacement()
        voiture2.deplacement()
        voiture3.deplacement()
        voiture4.deplacement()
        voiture5.deplacement()
        voiture6.deplacement()
        voiture7.deplacement()
        voiture8.deplacement()
        voiture9.deplacement()
    elif gui.simulation_pause:
        voiture1.mobile=False
        voiture2.mobile=False
        voiture3.mobile=False
        voiture4.mobile=False
        voiture5.mobile=False
        voiture6.mobile=False
        voiture7.mobile=False
        voiture8.mobile=False
        voiture9.mobile=False
    turtle.update()
    turtle.ontimer(fonction,50)
fonction()
B1 = gui.Bouton(-600, 275, "green", "Démarrer", "▶", 40,gui.play)
B2 = gui.Bouton(-550, 290, "red", "Pause", "⏸", 22,gui.pause)
B3 = gui.Bouton(-500, 290, "red", "Stop", "❌", 22,gui.stop)
B4 = gui.Bouton(-450, 290, "orange", "Réinitialiser", "🔄", 30,gui.reset)
B5 = gui.Bouton(-600, 218, "gray", "Normal", "N", 30,gui.scenario_normal)
B6 = gui.Bouton(-550, 220, "gray", "Pointe", "P", 22,gui.scenario_pointe)
B7 = gui.Bouton(-500, 220, "gray", "Nuit", "n", 22,gui.scenario_nuit)
B8 = gui.Bouton(-450, 220, "gray", "Manuel", "M", 24,gui.scenario_manuel)
B9 = gui.Bouton(-600, 165, "red", "feu_rouge","🔴",22,gui.feu_rouge)
B10= gui.Bouton(-550, 165, "orange", "feu_orange","🟠",22,gui.feu_orange)
B11= gui.Bouton(-500, 165, "green", "feu_vert","🟢",22,gui.feu_vert)
turtle.update()
turtle.done()