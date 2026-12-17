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
        self.pero.setpos(-min(Pyramida.ROZL_X,Pyramida.ROZL_Y)//2,-min(Pyramida.ROZL_X,Pyramida.ROZL_Y)//2)
        self.pero.down()
        
    def kresli_stvorec(self):
        for _ in range(5):
            self.pero.fd(self.strana_stvorca)
            self.pero.left(90)
        self.pero.right(90)
        
    def kresli_riadok(self,kolko:int):
        for _ in range(kolko):
            self.kresli_stvorec()
        self.pero.bk(self.strana_stvorca*kolko)
        self.pero.lt(90)
        self.pero.fd(self.strana_stvorca)
        self.pero.rt(90)
        self.pero.fd(self.strana_stvorca//2)
        
    def kresli_pyramidu(self):
        for k in range(self.pocet_stvorcov,0,-1):
            self.kresli_riadok(k)
        self.tabula.update()
        
if __name__ == "__main__":
    p = Pyramida(8)
    p.kresli_pyramidu()
    turtle.done()
            