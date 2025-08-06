import turtle


# BWA BWO BWA! BWA BWAHAHAHAH, BWA BWA BWA
sc = turtle.Screen()
sc.bgcolor("black")
sc.setup(500, 00)
turtle.title("Watch a Turtle draw smth lmao")
T = turtle.Turtle()
T.pencolor("Blue")

# BWA BWA BWA BWA BWA BWA, BWA BWA BWA!
T.forward(100)

S = 2
for i in range(2):
    T.left(120)
    T.forward(100)

T.penup()
T.right(150)
T.forward(50)

T.pendown()
T.right(90)
T.forward(100)

for i in range(2):
    T.right(120)
    T.forward(100)

turtle.done()