import turtle

screen = turtle.Screen()
screen.title("علم فلسطين")
screen.bgcolor("white")
screen.setup(width=400, height=200)
turtle.pen.speed (5)
turtle.penup()

def draw_rectangle(color, x, y, width, height):
    turtle.pen.goto(x, y)
    turtle.pen.pendown()
    turtle.pen.fillcolor(color)
    turtle.pen.begin_fill()
    for _ in range(2):
        turtle.pen.forward(width)
        turtle.pen.right(90)
        turtle.pen.forward(height)
        turtle.pen.right(90)
    turtle.pen.end_fill()
    turtle.pen.penup()

    stripe_height = height / 3
    draw_rectangle("black", x, y,-width// 2 , height // 2, width, stripe_height)
    
    draw_rectangle("white", x, y,-width// 2 , height // 2, width, stripe_height)
    
    draw_rectangle("green", x, y,-width// 2 , height // 2 - 2 * stripe_height, width, stripe_height)

    turtle.pen.goto(x - width // 2, y + height // 2)
    turtle.pen.penup ()
    turtle.pen.color ("red")
    turtle.penbegin_fill ()
    turtle.pen.goto(x - width // 2, y - height // 2 )
    turtle.pen.goto(x - width // 2, y + width/ 2 , 0)
    turtle.pen.goto(x - width // 2, y height // 2)
    turtle.pen.end_fill()

    turtle.pen.hideturtle()
turtle.done()