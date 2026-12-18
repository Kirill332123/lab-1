"""Сравнение с рисунком. Вариант № 1."""
import turtle


def draw(t):
    state = "INIT"
    turn = 0
    steps = 0
    while state != "STOP":
        x = round(t.xcor() / 10)
        y = round(t.ycor() / 10)
        # Условие остановки проверяем до шага.
        if state == "RIGHT" and (x >= 7 and turn == 5):
            t.setheading(90)
            state = "STOP"
            continue
        if state == "INIT" and (True):
            t.setheading(180)
            state = "LEFT"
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
            turn = turn + 1
            t.setheading(180)
            state = "LEFT"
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
    screen.title("Сравнение с рисунком — вариант № 1")
    robot = turtle.Turtle(shape="classic")
    robot.speed(0)
    result = draw(robot)
    print("Шагов, x, y, turn =", result)
    screen.mainloop()
