import turtle
import gui
turtle.tracer(0)
class Voiture:
    def __init__(self,x,y,image,position,sens):
        self.t=turtle.Turtle()
        self.t.shape(image)
        self.t.penup()
        self.x=x
        self.y=y
        self.x_initial=x
        self.y_initial=y
        self.position=position
        self.sens=sens
        self.mobile=True
        self.deplacer=8
        self.t.goto(self.x,self.y)

    def deplacement(self):
        self.t.penup()
        if gui.simulation_pause or gui.simulation_reset:
            return
        if self.mobile:
            if self.position=="horizontale":
                if self.sens=="droite":
                    self.x=self.x+self.deplacer
                    self.t.goto(self.x,self.y)
                else:
                    self.x = self.x - self.deplacer
                    self.t.goto(self.x, self.y)
            else:
                if self.sens=="haut":
                    self.y = self.y + self.deplacer
                    self.t.goto(self.x, self.y)
                else:
                    self.y = self.y - self.deplacer
                    self.t.goto(self.x, self.y)


    def arreter(self,voiture_devant=None,espacement=180):
        if self.position=="horizontale":
            if self.sens=="droite":
                if self.x > -95:
                    self.mobile = True
                else:
                    if -210-self.x <= 0:
                        self.mobile = False
                if voiture_devant:
                    distance = voiture_devant.x - self.x
                    if 0 < distance  < espacement:
                         self.mobile = False
            else:
                if self.x < 95:
                    self.mobile = True
                else:
                    if 135 - self.x >= 0:
                        self.mobile = False
                if voiture_devant:
                    distance = voiture_devant.x - self.x -50
                    if 0 > distance > -espacement:
                        self.mobile = False
        else:
            if self.sens=="haut":
                if voiture_devant:
                    distance = voiture_devant.y - self.y
                    if 0 < distance < espacement-50:
                        self.mobile = False
                    else:
                        self.mobile=True
                if -200 <= self.y <=-162:
                    self.mobile = False
                else:
                    if  self.y>-162:
                        self.mobile = True
            else:
                if voiture_devant:
                    distance = self.y - voiture_devant.y
                    if distance < espacement-50:
                        self.mobile = False
                    else:
                        self.mobile=True
                if 82 <= self.y<= 140:
                    self.mobile = False
                else:
                    if self.y < 52:
                        self.mobile = True

    def recreer_voiture(self):
        if self.position=="horizontale":
            position_depart = self.x_initial
            if self.sens=="droite":
                if self.x > 700:
                    self.x = position_depart-240
                    if gui.scenario_actuel=="pointe":
                        self.x=self.x-100
                    self.t.goto(self.x, self.y)
            else:
                if self.x < -700:
                    self.x = position_depart+240
                    if gui.scenario_actuel=="pointe":
                        self.x=self.x+100
                    self.t.goto(self.x, self.y)

        else:
            position_depart = self.y_initial
            if self.sens=="haut":
                if self.y > 400:
                    self.y = position_depart
                    if gui.scenario_actuel=="pointe":
                        self.y=self.y-300
                    self.t.goto(self.x, self.y)
            else:
                if self.y < -300:
                    self.y = position_depart+75
                    if gui.scenario_actuel=="pointe":
                        self.y=self.y+100
                    self.t.goto(self.x, self.y)


    def rouler(self):
      self.mobile=True

    def reset(self):
        self.mobile=False
        self.x = self.x_initial
        self.y = self.y_initial
        self.t.penup()
        self.t.goto(self.x, self.y)
        self.mobile = True
        self.deplacer=7
        self.rouler()
    def afficher(self):
        self.t.showturtle()
        self.mobile = True
    def cacher(self):
        self.t.hideturtle()
        self.mobile=False
