import time
import turtle
turtle.tracer(0)
screen = turtle.Screen()
class Voiture:
    def __init__(self,x,y,image,position):
        self.t=turtle.Turtle()
        self.t.shape(image)
        self.t.penup()
        self.x=x
        self.y=y
        self.y_initial=y
        self.position=position
        self.mobile=True
        self.deplacer=5
        self.t.goto(self.x,self.y)

    def deplacement(self):
        self.t.penup()
        if self.mobile:
            if self.position=="horizontale":
                self.x=self.x+self.deplacer
                self.t.goto(self.x,self.y)
            else:
                self.y = self.y + self.deplacer
                self.t.goto(self.x, self.y)


    def arreter(self,voiture_devant=None,espacement=160):
        if self.position=="horizontale":
            position_depart = -650
            if self.x > -95:
                self.mobile = True
            else:
                if -210-self.x <= 0:
                    self.mobile = False
            if voiture_devant:
                distance = voiture_devant.x - self.x
                if 0 < distance  < espacement:
                     self.mobile = False
            if self.x > 700:
                self.x = position_depart
        else:
            position_depart = self.y_initial
            if self.y > -95:
                self.mobile = True
            else:
                if -190 - self.y <= 0:
                    self.mobile = False
            if voiture_devant:
                distance = voiture_devant.y - self.y
                if 0 < distance < espacement:
                    self.mobile = False
            if self.y > 300:
                self.y = position_depart

    def rouler(self):
      self.mobile=True
