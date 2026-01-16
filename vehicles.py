import time
import turtle
turtle.tracer(0)
screen = turtle.Screen()
screen.addshape("images/voiturerenault.gif")
class Voiture:
    def __init__(self,x,y):
        self.t=turtle.Turtle()
        self.t.shape("images/voiturerenault.gif")
        self.t.penup()
        self.x=x
        self.y=y
        self.mobile=True
        self.deplacer=5
        self.t.goto(self.x,self.y)
        self.deplacement()
    def deplacement(self):
        self.t.penup()
        if self.mobile:
            self.x=self.x+self.deplacer
            self.t.goto(self.x,self.y)

    # def arreter(self, voiture_devant=None, espacement=80):
    #     if self.x < -95:
    #         self.mobile = False
    #     if voiture_devant and (voiture_devant.x - self.x) < espacement:
    #         self.mobile = False
    #     self.mobile = True

    def arreter(self,voiture_devant=None,espacement=160):
        if self.x > -95:
            self.mobile = True
        else:
            if -210-self.x <= 0:
                self.mobile = False
        if voiture_devant and (voiture_devant.x - self.x) < espacement:
            self.mobile = False
    def rouler(self):
        self.mobile=True
