import turtle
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


    def arreter(self,voiture_devant=None,espacement=160):
        if self.position=="horizontale":
            if self.sens=="droite":
                position_depart = self.x_initial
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
                    self.t.goto(self.x, self.y)
            else:
                position_depart = self.x_initial
                if self.x < 95:
                    self.mobile = True
                else:
                    if 135 - self.x >= 0:
                        self.mobile = False
                if voiture_devant:
                    distance = voiture_devant.x - self.x -50
                    if 0 > distance > -espacement:
                        self.mobile = False
                if self.x < -700:
                    self.x = position_depart
                    self.t.goto(self.x, self.y)
        else:
            if self.sens=="haut":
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
                    self.t.goto(self.x, self.y)
            else:
                position_depart = self.y_initial
                if self.y > 130:
                    self.mobile = True
                else:
                    if 95 - self.y >= -300:
                        self.mobile = False
                if voiture_devant:
                    distance = voiture_devant.y - self.y - 35
                    if 0 > distance > -espacement:
                        self.mobile = False
                if self.y < -300:
                    self.y = position_depart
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
        self.deplacer=8
        self.rouler()

    def afficher(self):
        """Affiche la voiture"""
        self.t.showturtle()
        self.mobile = True

    def cacher(self):
        """Cache la voiture et la rend immobile"""
        self.t.hideturtle()
        self.mobile = False
