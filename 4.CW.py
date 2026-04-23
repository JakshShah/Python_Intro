##import turtle
##julia = turtle.Turtle()
##julia.pensize(5)
##julia.fillcolor("pink")
##julia.pencolor("black") 
##julia.begin_fill() 
##julia.circle(100) 
##julia.end_fill()


import turtle
t = turtle.Turtle()
t.write("(0,0)")
t.penup()
t.goto(-300,0) 
t.write("(-300,0)")
t.pendown()
t.goto(300,0)
t.write("(300,0)")
t.penup()
t.goto(0,-300)
t.write("(0,-300)")
t.pendown()
t.goto(0,300)
t.write("(0,300)")
t.penup()

t.shape('turtle')

t.color('red')
t.goto(200,200)
t.write("(200,200)")
t.stamp()

t.color('blue')
t.goto(250,-250)
t.write("(250,-250)")
t.stamp()

t.color('green')
t.goto(0,-100)
t.write("(0,-100)")
t.stamp()


t.color('pink')
t.goto(-50,200)
t.write("-50,200")
t.stamp()

t.color('orange')
t.goto(-200,-100)
t.write("-200,-100")
t.stamp()

t.color('yellow')
t.goto(0,100)
##t.write("0,100")
t.stamp()
t.color('purple')
t.goto(-200,100)
t.write("-200,100")
t.stamp()

t.color('brown')
t.goto(-300,300)
##t.write("-300,300")
t.stamp()


t.color('aqua')
t.goto(0,-20010)
##t.write("-300,300")
t.stamp()

####0,300
##-300,300
##0,

