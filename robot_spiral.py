"""Спираль по методическим указаниям. Вариант № 1."""
import turtle


def draw(t):
    state = "INIT"
    turn = 1
    num_turns = 7
    steps = 0
    while state != "STOP":
        x = round(t.xcor() / 10)
        y = round(t.ycor() / 10)
        # Условие остановки проверяем до шага.
        if state == "UP" and (turn > num_turns):
            state = "STOP"
            continue
        if state == "INIT" and (True):
            t.setheading(90)
            state = "UP"
            continue
        if state == "UP" and (y >= turn):
            t.setheading(180)
            state = "LEFT"
            continue
        if state == "LEFT" and (x <= -turn):
            t.setheading(270)
            state = "DOWN"
            continue
        if state == "DOWN" and (y <= -turn):
            t.setheading(0)
            state = "RIGHT"
            continue
        if state == "RIGHT" and (x >= turn):
            t.setheading(90)
            turn = turn + 1
            state = "UP"
            continue
        if state in ('UP', 'LEFT', 'DOWN', 'RIGHT'):
            t.forward(10)
            steps += 1
        else:
            raise RuntimeError("Нет перехода из " + state)
    return steps, x, y, turn


if __name__ == "__main__":
    screen = turtle.Screen()
    screen.setup(420, 400)
    screen.title("Спираль по методическим указаниям — вариант № 1")
    robot = turtle.Turtle(shape="classic")
    robot.speed(0)
    result = draw(robot)
    print("Шагов, x, y, turn =", result)
    screen.mainloop()
