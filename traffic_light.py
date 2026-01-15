import turtle
t=turtle.Turtle()
class Feu:
    def __init__(self,x,y,angle,position,etat):
        self.x=x
        self.y=y
        self.position=position
        self.etat=etat
        self.angle=angle
        self.cadre()
        self.afficher(0)

    def cadre(self):
        t.color("black")
        t.penup()
        t.goto(self.x,self.y)
        t.pendown()
        t.pensize(2)
        t.setheading(self.angle)
        for i in range(2):
            t.circle(80,90)
            t.circle(10,90)

    def cercle(self,z,couleur,val):
        if self.position == "verticale":
            t.hideturtle()
            t.penup()
            t.goto(self.x-val,z)
            t.pendown()
            t.color(couleur)
            t.begin_fill()
            t.circle(10)
            t.end_fill()
        else:
            t.penup()
            t.goto(z, self.y)
            t.pendown()
            t.color(couleur)
            t.begin_fill()
            t.circle(10)
            t.end_fill()


    def afficher(self,val = 0):
        if self.position=="verticale":
            self.cercle(self.y + 80 , "grey",val)
            self.cercle(self.y + 45 , "grey" , val)
            self.cercle(self.y + 10 , "grey", val)
            if self.etat == "rouge":
                self.cercle(self.y + 80 , "red", val)
            elif self.etat == "orange":
                self.cercle(self.y + 45 , "orange", val)
            elif self.etat == "vert":
                self.cercle(self.y + 10 , "green", val)
        else:
            self.cercle(self.x + 82, "grey",0)
            self.cercle(self.x + 47, "grey",0)
            self.cercle(self.x + 12, "grey",0)
            if self.etat == "rouge":
                self.cercle(self.x + 82, "red",0)
            elif self.etat == "orange":
                self.cercle(self.x + 47, "orange",0)
            elif self.etat == "vert":
                self.cercle(self.x + 12, "green",0)

    def changer(self):
        if self.position == "verticale":
            if self.etat == "rouge":
                self.etat = "vert"
                turtle.ontimer(self.changer, 9000)
            elif self.etat == "vert":
                self.etat = "orange"
                turtle.ontimer(self.changer, 2000)
            else:
                self.etat = "rouge"
                turtle.ontimer(self.changer, 11000)
        else:
            if self.etat == "rouge":
                self.etat = "vert"
                turtle.ontimer(self.changer, 9000)
            elif self.etat == "vert":
                self.etat = "orange"
                turtle.ontimer(self.changer, 2000)
            else:
                self.etat = "rouge"
                turtle.ontimer(self.changer, 11000)
        self.afficher(14.5)
        turtle.update()

def feux_complete():
    feu1 =Feu(100, -230, 45, "verticale", "rouge")
    feu2 =Feu(-135, 70, 45, "verticale", "rouge")
    feu3 =Feu(70, 90, 315, "horizontale", "orange")
    feu4 =Feu(-230, -150, 315, "horizontale", "orange")
    feu1.changer()
    feu2.changer()
    feu3.changer()
    feu4.changer()
