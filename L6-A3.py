import turtle
# ROW ROW FIGHT THE POWA!
# DO THE IMPOSSIBLE SEE THE INVISIBLE, ROW ROW FIGHT THE POWA
# TOUCH THE UNTOUCHABLE, DEFEAT THE UNDEFEATABLE
# BWA BWO BWA! BWA BWAHAHAHAH, BWA BWA BWA
T = turtle.Turtle()
S = turtle.Screen()
S.setup(500, 500)
turtle.title("Watch a Turtle draw smth lmao")
colours = ["Red", "Purple", "Blue", "Green", "Orange", "Yellow"]
S.bgcolor("black")
T.speed("fastest")
T.hideturtle()

# BWA BWA BWA BWA BWA BWA, BWA BWA BWA!
while True:
    for x in range(500):
        T.pencolor(colours[x%len(colours)])
        T.width(x/100 + 1)
        T.forward(x)
        T.left(59)
    T.right(239)

    for x in range(500, 0,-1):
        T.pencolor("black")
        T.width(x/100 + 7)
        T.forward(x)
        T.right(59)
