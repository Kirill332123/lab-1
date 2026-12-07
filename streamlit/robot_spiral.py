import turtle


def draw(t, cell=22):
    state = 'INIT'
    turn = 0
    while state != 'STOP':
        x = round(t.xcor() / cell)
        y = round(t.ycor() / cell)
        if state == 'INIT' and (True):
            t.setheading(180)
            state = 'LEFT'
            continue
        if state == 'LEFT' and (x <= -2 - turn):
            t.setheading(270)
            state = 'DOWN'
            continue
        if state == 'DOWN' and (y <= -2 - turn):
            t.setheading(0)
            state = 'RIGHT'
            continue
        if state == 'RIGHT' and (x >= 7 and turn == 5):
            t.setheading(90)
            state = 'STOP'
            continue
        if state == 'RIGHT' and (x >= 2 + turn and turn < 5):
            t.setheading(90)
            state = 'UP'
            continue
        if state == 'UP' and (y >= 2 + turn):
            turn += 1
            t.setheading(180)
            state = 'LEFT'
            continue
        if state in ('LEFT', 'DOWN', 'RIGHT', 'UP'):
            t.forward(cell)


if __name__ == '__main__':
    screen = turtle.Screen()
    screen.setup(500, 500)
    robot = turtle.Turtle(shape='classic')
    robot.speed(0)
    draw(robot)
    turtle.done()
