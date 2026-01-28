import turtle
import gui
t=turtle.Turtle()
class Feu:
    def __init__(self,x,y,angle,position,etat):
        self.x=x
        self.y=y
        self.position=position
        self.angle=angle
        self.durees={"vert":10000,"orange":4000,"rouge":14000}
        self.mode_manuel=False
        self.clignotant=False
        if self.position=="verticale":
            self.etat_initial="vert"
        else:
            self.etat_initial="rouge"
        self.etat=self.etat_initial
        self.compteur = self.durees[self.etat]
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
        if gui.manuel_vertical_vert and self.position == "verticale":
            turtle.ontimer(self.changer,100)
            return
        if gui.manuel_horizontale_vert and self.position == "horizontale":
            turtle.ontimer(self.changer,100)
            return
        if gui.manuel_vertical_rouge and self.position == "verticale":
            turtle.ontimer(self.changer,100)
            return
        if gui.manuel_vertical_orange and self.position == "verticale":
            turtle.ontimer(self.changer,100)
            return
        if gui.manuel_horizontale_orange and self.position == "horizontale":
            turtle.ontimer(self.changer,100)
            return
        if gui.manuel_horizontale_rouge and self.position == "horizontale":
            turtle.ontimer(self.changer,100)
            return
        if gui.simulation_reset:
            turtle.ontimer(self.changer, 100)
            return
        if gui.simulation_stop:
            turtle.ontimer(self.changer, 100)
            return
        if self.mode_manuel:
            return
        if not gui.simulation_active:
            return
        if gui.simulation_active and gui.simulation_pause:
            turtle.ontimer(self.changer, 200)
            return
        if gui.simulation_reset or gui.simulation_stop:
            turtle.ontimer(self.changer, 200)
            return
        self.compteur -= 100
        if self.compteur <= 0:
            if self.position == "verticale":
                if self.clignotant:
                    if self.etat != "orange":
                        self.etat = "orange"
                    else:
                        self.etat = "grey"
                    self.compteur = 500
                    self.afficher(14.5)
                    turtle.update()
                    turtle.ontimer(self.changer, 100)
                    return
                if self.etat == "rouge":
                    self.etat = "vert"
                elif self.etat == "vert":
                    self.etat = "orange"
                else:
                    self.etat = "rouge"
                self.compteur = self.durees[self.etat]
                self.afficher(14.5)
            else:
                if self.clignotant:
                    if self.etat != "orange":
                        self.etat = "orange"
                    else:
                        self.etat = "grey"
                    self.compteur = 500
                    self.afficher()
                    turtle.update()
                    turtle.ontimer(self.changer, 100)
                    return
                if self.etat == "rouge":
                    self.etat = "vert"
                elif self.etat == "vert":
                    self.etat = "orange"
                else:
                    self.etat = "rouge"
                self.compteur = self.durees[self.etat]
                self.afficher(0)
            turtle.update()
        turtle.ontimer(self.changer, 100)

    def getetat(self):
        return self.etat

    def reset(self):
        gui.simulation_reset=True
        self.etat=self.etat_initial
        self.compteur = self.durees[self.etat]
        self.clignotant = False
        self.mode_manuel = False
        if self.position=="verticale":
            self.afficher(14.5)
        else:
            self.afficher()
        turtle.update()
        gui.simulation_reset = False
        gui.simulation_stop= False






