import turtle
t=turtle.Turtle()
class Feu:
    def __init__(self,x,y,angle):
        self.x=x
        self.y=y
        self.angle=angle
        self.cadre()

    def cadre(self):
        t.penup()
        t.goto(self.x,self.y)
        t.pendown()
        t.setheading(self.angle)
        for i in range(2):
            t.circle(80,90)
            t.circle(10,90)

