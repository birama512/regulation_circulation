import turtle
from vehicles import Voiture
from turtle_scene import route_complete
import traffic_light
turtle.tracer(0)
screen = turtle.Screen()
screen.setup(1.0, 1.0)
route_complete()
screen.addshape("images/voiturerenault.gif")
screen.addshape("images/voiture4.gif")
screen.addshape("images/VV.gif")
screen.addshape("images/VG.gif")
voiture1=Voiture(-650,-70,"images/voiturerenault.gif","horizontale","droite")
voiture2=Voiture(-300,-70,"images/voiturerenault.gif","horizontale","droite")
voiture3=Voiture(15,-350,"images/voiture4.gif","verticale","haut")
voiture4=Voiture(15,-460,"images/voiture4.gif","verticale","haut")
voiture5 = Voiture(15,-620,"images/voiture4.gif","verticale","haut")
voiture6=Voiture(450,20,"images/VG.gif","horizontale","gauche")
voiture7=Voiture(-70,250,"images/VV.gif","veticale","bas")
voiture8=Voiture(600,20,"images/VG.gif","horizontale","gauche")
voiture9=Voiture(-70,375,"images/VV.gif","veticale","bas")
def fonction():
    if traffic_light.feu4.getetat()=="rouge":
        voiture1.arreter(voiture2)
        voiture2.arreter()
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
    turtle.update()
    turtle.ontimer(fonction,50)
fonction()
turtle.update()
turtle.done()