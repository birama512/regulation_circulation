import turtle
from vehicles import Voiture
from turtle_scene import route_complete
import traffic_light
turtle.tracer(0)
screen = turtle.Screen()
screen.setup(1.0, 1.0)
route_complete()
voiture1=Voiture(-650,-70)
voiture2=Voiture(-300,-70)
def fonction():
    if traffic_light.feu3.getetat()=="rouge":
        voiture1.arreter(voiture2)
        voiture2.arreter()
    else:
        voiture1.rouler()
        voiture2.rouler()
    voiture1.deplacement()
    voiture2.deplacement()
    turtle.update()
    turtle.ontimer(fonction,50)
fonction()
turtle.update()
turtle.done()