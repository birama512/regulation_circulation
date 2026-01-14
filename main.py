import turtle
turtle.tracer(0)
from turtle_scene import route_complete
import traffic_light
route_complete()
feu1=traffic_light.Feu(100,-230,45,"verticale","rouge")
feu2=traffic_light.Feu(-135,70,45,"verticale","rouge")
feu3=traffic_light.Feu(70,90,315,"horizontale","orange")
feu4=traffic_light.Feu(-230,-150,315,"horizontale","orange")

feu1.changer()
feu2.changer()
feu3.changer()
feu4.changer()
turtle.update()
turtle.done()