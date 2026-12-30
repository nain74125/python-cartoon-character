#! /usr/bin/env python3
# -*- coding: utf-8 -*-

import turtle

def getPosition(x, y):
    turtle.setx(x)
    turtle.sety(y)
    print(x, y)

class KungFuPanda:

    def __init__(self):
        self.t = turtle.Turtle()
        t = self.t
        t.pensize(3)
        t.speed(9)
        t.ondrag(getPosition)

    def noTrace_goto(self, x, y):
        self.t.penup()
        self.t.goto(x, y)
        self.t.pendown()

    def leftEar(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#1C1C1C')
        t.begin_fill()
        t.circle(34)
        t.end_fill()

    def rightEar(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#1C1C1C')
        t.begin_fill()
        t.circle(34)
        t.end_fill()

    def leftArm(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#1C1C1C')
        t.begin_fill()
        t.circle(38)
        t.end_fill()

    def rightArm(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#1C1C1C')
        t.begin_fill()
        t.circle(38)
        t.end_fill()

    def leftFoot(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#1C1C1C')
        t.begin_fill()
        t.circle(32)
        t.end_fill()

        # Paw pad
        self.noTrace_goto(x + 14, y + 22)
        t.fillcolor('#8B7355')
        t.begin_fill()
        t.circle(12)
        t.end_fill()

    def rightFoot(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#1C1C1C')
        t.begin_fill()
        t.circle(32)
        t.end_fill()

        # Paw pad
        self.noTrace_goto(x + 14, y + 22)
        t.fillcolor('#8B7355')
        t.begin_fill()
        t.circle(12)
        t.end_fill()

    def torsoBase(self):
        t = self.t
        self.noTrace_goto(0, -73)
        t.seth(0)
        t.fillcolor('#1C1C1C')
        t.begin_fill()
        t.circle(108)
        t.end_fill()

    def belly(self):
        t = self.t
        self.noTrace_goto(0, -81)
        t.seth(0)
        t.fillcolor('#FFFFFF')
        t.begin_fill()
        t.circle(76)
        t.end_fill()

    def head(self):
        t = self.t
        self.noTrace_goto(0, 10)
        t.seth(0)
        t.fillcolor('#FFFFFF')
        t.begin_fill()
        t.circle(88)
        t.end_fill()

    def shorts(self):
        t = self.t
        self.noTrace_goto(-105, -30)
        t.seth(270)
        t.fillcolor('#8B5A2B')
        t.begin_fill()
        t.fd(50)
        t.circle(105, 180)
        t.fd(50)
        t.goto(-105, -30)
        t.end_fill()

        # Shorts trim
        self.noTrace_goto(-105, -78)
        t.pencolor('#F1C40F')
        t.seth(0)
        t.circle(105, 12)
        self.noTrace_goto(-105, -78)
        t.seth(180)
        t.circle(-105, 12)
        t.pencolor('#000000')

    def sash(self):
        t = self.t
        # Main sash band
        self.noTrace_goto(-112, -35)
        t.seth(90)
        t.fillcolor('#C0392B')
        t.begin_fill()
        t.fd(25)
        t.seth(0)
        t.fd(224)
        t.seth(270)
        t.fd(25)
        t.seth(180)
        t.fd(224)
        t.end_fill()

        # Gold trim
        self.noTrace_goto(-112, -35)
        t.pencolor('#F1C40F')
        t.seth(0)
        t.fd(224)
        self.noTrace_goto(-112, -10)
        t.seth(0)
        t.fd(224)

        # Sash hanging tails
        self.noTrace_goto(108, -25)
        t.pencolor('#000000')
        t.fillcolor('#C0392B')
        t.begin_fill()
        t.seth(-70)
        t.fd(55)
        t.left(120)
        t.fd(18)
        t.right(140)
        t.fd(50)
        t.end_fill()

    def drawPatch(self, x, y, start_angle):
        t = self.t
        self.noTrace_goto(x, y)
        t.seth(start_angle)
        t.fillcolor('#1C1C1C')
        t.begin_fill()
        a = 1.6
        for i in range(120):
            if 0 <= i < 30 or 60 <= i < 90:
                a -= 0.04
                t.lt(3)
                t.fd(a)
            else:
                a += 0.04
                t.lt(3)
                t.fd(a)
        t.end_fill()

    def leftEye(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#FFFFFF')
        t.begin_fill()
        t.circle(13)
        t.end_fill()

        self.noTrace_goto(x + 3, y + 6)
        t.fillcolor('#3B2314')
        t.begin_fill()
        t.circle(7)
        t.end_fill()

        self.noTrace_goto(x + 6, y + 13)
        t.fillcolor('#FFFFFF')
        t.begin_fill()
        t.circle(3)
        t.end_fill()

    def rightEye(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#FFFFFF')
        t.begin_fill()
        t.circle(13)
        t.end_fill()

        self.noTrace_goto(x - 3, y + 6)
        t.fillcolor('#3B2314')
        t.begin_fill()
        t.circle(7)
        t.end_fill()

        self.noTrace_goto(x - 6, y + 13)
        t.fillcolor('#FFFFFF')
        t.begin_fill()
        t.circle(3)
        t.end_fill()

    def nose(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#1C1C1C')
        t.begin_fill()
        t.circle(10)
        t.end_fill()

        # Nose highlight
        self.noTrace_goto(x + 4, y + 12)
        t.fillcolor('#555555')
        t.begin_fill()
        t.circle(3)
        t.end_fill()

    def mouth(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.pensize(3)
        t.seth(-60)
        t.circle(28, 120)

    def body(self):
        t = self.t

        # Ears
        self.leftEar(-72, 131)
        self.rightEar(72, 131)

        # Arms
        self.leftArm(-135, -58)
        self.rightArm(135, -58)

        # Feet
        self.leftFoot(-65, -222)
        self.rightFoot(65, -222)

        # Torso & Belly
        self.torsoBase()
        self.belly()

        # Head
        self.head()

        # Shorts & Sash
        self.shorts()
        self.sash()

        # Eye patches
        self.drawPatch(-48, 102, 300)
        self.drawPatch(48, 102, 60)

        # Eyes
        self.leftEye(-40, 92)
        self.rightEye(40, 92)

        # Nose & Mouth
        self.nose(-10, 72)
        self.mouth(-28, 66)

        t.hideturtle()

    def start(self):
        self.body()


def main():
    print('Painting the Kung Fu Panda... ')
    turtle.screensize(800, 600)
    turtle.title('Kung Fu Panda')
    panda = KungFuPanda()
    panda.start()
    turtle.mainloop()


if __name__ == '__main__':
    main()