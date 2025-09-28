# Snake Xania game
import turtle,time,random
delay=0.1
window=turtle.Screen()
window.title('SNAKE XANIA GAME')
window.bgcolor('sky blue')
window.setup(width=600,height=600)
window.tracer(0)
# Create Snake Head
head=turtle.Turtle()
head.speed(0)
head.shape('square')
head.color('black')
head.goto(0,0)
head.penup()
head.direction='stop'
# Set Up Food
food=turtle.Turtle()
food.speed(0)
food.shape('circle')
food.color('red')
food.penup()
food.goto(random.randint(-290,290),random.randint(-290,290))
# Score
score=0
pen=turtle.Turtle()
pen.speed(0)
pen.color('yellow')
pen.penup()
pen.goto(160,250)
pen.shape('square')
#----
def Up():
    if head.direction != 'down':
        head.direction = 'up'
def Down():
    if head.direction != 'up':
        head.direction = 'down'
def Right():
    if head.direction != 'left':
        head.direction = 'right'
def Left():
    if head.direction != 'right':
        head.direction = 'left'
window.listen()
window.onkeypress(Up,'Up')
window.onkeypress(Down,'Down')
window.onkeypress(Right,'Right')
window.onkeypress(Left,'Left')
body=[]
def Move():
    if head.direction == 'up':
        y=head.ycor()
        head.sety(y+20)
    if head.direction == 'down':
        y=head.ycor()
        head.sety(y-20)
    if head.direction == 'right':
        x=head.xcor()
        head.setx(x+20)
    if head.direction == 'left':
        x=head.xcor()
        head.setx(x-20)
while True:
    window.update()
    pen.hideturtle()
    # Border Collision
    if head.xcor()>290 or head.ycor()>290 or head.xcor()<-290 or head.ycor()<-290:
        time.sleep(2)
        head.direction='stop'
        head.goto(0,0)
        for i in body:
            i.goto(1000,1000)
        body.clear()
        score=0
        delay=0.1
        pen.clear()
        pen.write(f'SCORE:{score}',align='center',font=('courier',24,'bold'))
    # ----------------
    # Growing Body
    if head.distance(food)<20:
        food.goto(random.randint(-290,290),random.randint(-290,290))
        new_body=turtle.Turtle()
        new_body.speed(0)
        new_body.shape('square')
        new_body.color('white')
        new_body.penup()
        body.append(new_body)
        score+=1
        delay-=0.01
        pen.clear()
        pen.write(f'SCORE:{score}',align='center',font=('courier',24,'bold'))
    for i in range(len(body)-1,0,-1):
        x=body[i-1].xcor()
        y=body[i-1].ycor()
        body[i].goto(x,y)
    if len(body)>0:
        y=head.ycor()
        x=head.xcor()
        body[0].goto(x,y)
    Move()
    # Body Collision
    for i in body:
        if i.distance(head)<20:
            time.sleep(2)
            head.direction='stop'
            head.goto(0,0)
            for i in body:
                i.goto(1000,1000)
            body.clear()
            score=0
            delay=0.1
            pen.clear()
            pen.write(f'SCORE:{score}',align='center',font=('courier',24,'bold'))
    # --------------
    time.sleep(delay)
    





















    
