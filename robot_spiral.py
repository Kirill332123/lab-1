"""Расходящаяся спираль, вариант № 1. Запуск: python robot_spiral.py"""
import turtle


def draw(t):
    """Нарисовать траекторию варианта № 1 из начала координат."""
    state = "INIT"
    turn = 0
    while state != "STOP":
        x = round(t.xcor() / 10)
        y = round(t.ycor() / 10)
        if state == "INIT" and (True):
            t.setheading(180)
            state = "LEFT"
            continue
        if state == "RIGHT" and (x >= 7 and turn == 5):
            t.setheading(90)
            state = "STOP"
            continue
        if state == "LEFT" and (x <= -2 - turn):
            t.setheading(270)
            state = "DOWN"
            continue
        if state == "DOWN" and (y <= -2 - turn):
            t.setheading(0)
            state = "RIGHT"
            continue
        if state == "RIGHT" and (x >= 2 + turn and turn < 5):
            t.setheading(90)
            state = "UP"
            continue
        if state == "UP" and (y >= 2 + turn):
            turn += 1
            t.setheading(180)
            state = "LEFT"
            continue
        if state in ('UP', 'LEFT', 'DOWN', 'RIGHT'):
            t.forward(10)


if __name__ == "__main__":
    screen = turtle.Screen()
    screen.setup(420, 400)
    screen.title("Траектория робота — вариант № 1")
    robot = turtle.Turtle(shape="classic")
    robot.speed(0)
    draw(robot)
    screen.mainloop()
