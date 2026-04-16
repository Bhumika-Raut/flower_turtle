import turtle as tur
import colorsys as cs

tur.setup(800, 800)
tur.speed(0)
tur.width(2)
tur.bgcolor("black")
tur.tracer(0) # Turns off auto-update to prevent lag and increase drawing speed

for j in range(25):
    for i in range(15):
        tur.color(cs.hsv_to_rgb(i/15, j/25, 1))
        tur.right(90)
        tur.circle(200 - j*8, 90)
        tur.left(90)
        tur.circle(200 - j*8, 90)
        tur.right(180)
        tur.circle(40, 24)
        tur.update() # Refresh screen after each petal so the animation can be seen gracefully

tur.hideturtle()
tur.update() # Ensures final render is drawn
tur.done()
