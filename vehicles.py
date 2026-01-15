import time
import turtle
t=turtle.Turtle()
turtle.tracer(0)
class Voiture:
    def __init__(self,x,y,couleur):
        self.x=x
        self.y=y
        self.deplacement(couleur)
    def deplacement(self,couleur):
        x_pos = -650
        while x_pos < 600:
            self.dessiner_voiture(x_pos, -75,couleur)
            turtle.update()
            time.sleep(0.05)
            x_pos += 5
    def dessiner_voiture(self,x,y,couleur="red"):
        t.clear()
        t.penup()
        t.goto(x,y)
        t.pendown()
        t.color(couleur)
        t.begin_fill()
        for i in range(2):
            t.forward(60)
            t.left(90)
            t.forward(30)
            t.left(90)
        t.end_fill()

        t.penup()
        t.goto(x + 10,y - 10)
        t.pendown()
        t.color("black")
        t.begin_fill()
        t.circle(10)
        t.end_fill()

        t.penup()
        t.goto(x + 50,y - 10)
        t.pendown()
        t.begin_fill()
        t.circle(10)
        t.end_fill()

