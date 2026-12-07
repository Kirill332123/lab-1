"""Объекты и связи онтологической модели варианта №1."""
STATES = {"INIT":"Начальное", "LEFT":"Влево", "DOWN":"Вниз", "RIGHT":"Вправо", "UP":"Вверх", "STOP":"Остановка"}
# Из какого состояния, в какое, при каком условии и с какими действиями.
TRANSITIONS = [
    ("INIT", "LEFT", "True", ("t.setheading(180)",)),
    ("LEFT", "DOWN", "x <= -2 - turn", ("t.setheading(270)",)),
    ("DOWN", "RIGHT", "y <= -2 - turn", ("t.setheading(0)",)),
    ("RIGHT", "STOP", "x >= 7 and turn == 5", ("t.setheading(90)",)),
    ("RIGHT", "UP", "x >= 2 + turn and turn < 5", ("t.setheading(90)",)),
    ("UP", "LEFT", "y >= 2 + turn", ("turn += 1", "t.setheading(180)")),
]
PROCESS = "t.forward(cell)"
MOVING = ("LEFT", "DOWN", "RIGHT", "UP")

def generate_code():
    lines = ["import turtle", "", "", "def draw(t, cell=22):", "    state = 'INIT'", "    turn = 0",
             "    while state != 'STOP':", "        x = round(t.xcor() / cell)", "        y = round(t.ycor() / cell)"]
    for src, dst, condition, actions in TRANSITIONS:
        lines.append(f"        if state == {src!r} and ({condition}):")
        lines.extend("            " + a for a in actions)
        lines.extend([f"            state = {dst!r}", "            continue"])
    lines.extend([f"        if state in {MOVING!r}:", "            " + PROCESS,
                  "", "", "if __name__ == '__main__':", "    screen = turtle.Screen()", "    screen.setup(500, 500)",
                  "    robot = turtle.Turtle(shape='classic')", "    robot.speed(0)", "    draw(robot)", "    turtle.done()", ""])
    return "\n".join(lines)
