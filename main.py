import turtle
from vehicles import Voiture
from turtle_scene import route_complete
from traffic_light import feux_complete
import vehicles
turtle.tracer(0)
screen = turtle.Screen()
screen.setup(1.0, 1.0)
route_complete()
feux_complete()
voiture1=Voiture(-50,-50,"green")
turtle.update()
turtle.done()