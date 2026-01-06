from turtle import *
speed(0)
def d():
    for i in range(4):
        fd(40)
        rt(90)
    fd(40)
for i in range(8):
    up()
    goto(0,40*i)
    down()
    
    for j in range(8):
        if(i+j)%2==0  :
            c=("black")
        else:
            c=("white")
        fillcolor(c)
        begin_fill()
        d()
        end_fill()
hideturtle()
done()
        