import turtle
class Pyramida:
    ROZL_X = 1024 #nemaju self,suto premenne ktore paatria triede a nie objektu
    ROZL_Y = 768 #vsetky objekty ich zdielaju medzi sebou
    
    def __init__(self,pocet:int):
        self.tabula = turtle.Screen()
        self.tabula.title("Siet z ostvorcov")
        self.tabula.screensize(Pyramida.ROZL_X,Pyramida.ROZL_Y)
        self.tabula.setup(Pyramida.ROZL_X+100,Pyramida.ROZL_Y+100)
        self.pero = turtle.Turtle()
        self.pero.color("green")
        self.pero.pensize(5)
        self.pocet_stvorcov = pocet
        self.strana_stvorca = min(Pyramida.ROZL_X,Pyramida.ROZL_Y)//self.pocet_stvorcov
        self.tabula.tracer(0)
        self.pero.up()
        self.pero.setpos(-Pyramida.ROZL_Y//2,-Pyramida.ROZL_Y//2)
        self.pero.down()