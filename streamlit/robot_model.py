"""Спираль из методических указаний и отдельная реконструкция линии PNG."""
STATES = dict(INIT="Начальное", UP="Движение вверх", LEFT="Движение влево",
              DOWN="Движение вниз", RIGHT="Движение вправо", STOP="Остановка")
ACTIONS = {"Разворот вверх": "t.setheading(90)", "Разворот влево": "t.setheading(180)",
           "Разворот вниз": "t.setheading(270)", "Разворот вправо": "t.setheading(0)",
           "Начало нового витка": "turn = turn + 1"}
MOVING = ("UP", "LEFT", "DOWN", "RIGHT")
PROCESS = "t.forward(10)"
UP, LEFT, DOWN, RIGHT, NEXT = ACTIONS
# Целевая модель для каждой из двух постановок.
METHOD = [
    ("INIT", "UP", "True", [UP]),
    ("UP", "LEFT", "y >= turn", [LEFT]),
    ("LEFT", "DOWN", "x <= -turn", [DOWN]),
    ("DOWN", "RIGHT", "y <= -turn", [RIGHT]),
    ("RIGHT", "UP", "x >= turn", [UP, NEXT]),
    ("UP", "STOP", "turn > num_turns", []),
]
PICTURE = [
    ("INIT", "LEFT", "True", [LEFT]),
    ("LEFT", "DOWN", "x <= -2 - turn", [DOWN]),
    ("DOWN", "RIGHT", "y <= -2 - turn", [RIGHT]),
    ("RIGHT", "UP", "x >= 2 + turn and turn < 5", [UP]),
    ("UP", "LEFT", "y >= 2 + turn", [NEXT, LEFT]),
    ("RIGHT", "STOP", "x >= 7 and turn == 5", [UP]),
]

def catalog(pattern):
    cond_names = ["Условие всегда истинно"] + [
        STATES[src] + " завершено" for src, *_ in pattern[1:5]] + ["Циклы завершены"]
    return {"Состояние": {k:v for k,v in STATES.items()},
            "Условие перехода": {row[2]: n for row,n in zip(pattern,cond_names)},
            "Действие": {v:k for k,v in ACTIONS.items()},
            "Процесс": {PROCESS:"Перемещение"}}

def create_transitions(links):
    return {(a,b): (None, []) for a,b in links}

def validate(rows, pattern):
    if len(rows) != len(pattern):
        raise ValueError("Нужно создать все шесть переходов.")
    for src, dst, cond, acts in pattern:
        if (src,dst,cond,acts) not in rows:
            raise ValueError(f"{src} → {dst}. Требуется условие {cond} и действия "
                             + (", ".join(acts) or "без вызовов") + ".")
    return rows

def generate_code(rows, picture=False, num_turns=7):
    validate(rows, PICTURE if picture else METHOD)
    if type(num_turns) is not int or not 1 <= num_turns <= 15:
        raise ValueError("Задайте от 1 до 15 витков.")
    head = "Сравнение с рисунком" if picture else "Спираль по методическим указаниям"
    lines = [f'"""{head}. Вариант № 1."""', 'import turtle', '', '', 'def draw(t):',
             '    state = "INIT"', '    turn = ' + ('0' if picture else '1')]
    if not picture:
        lines.append(f'    num_turns = {num_turns}')
    lines += ['    steps = 0', '    while state != "STOP":',
              '        x = round(t.xcor() / 10)', '        y = round(t.ycor() / 10)',
              '        # Условие остановки проверяем до шага.']
    for src, dst, condition, actions in sorted(rows,key=lambda r:r[1]!='STOP'):
        lines.append(f'        if state == "{src}" and ({condition}):')
        lines.extend('            ' + ACTIONS[action] for action in actions)
        lines.extend([f'            state = "{dst}"', '            continue'])
    lines.extend([f'        if state in {MOVING!r}:', '            ' + PROCESS,
                  '            steps += 1', '        else:',
                  '            raise RuntimeError("Нет перехода из " + state)',
                  '    return steps, x, y, turn', '', '', 'if __name__ == "__main__":',
                  '    screen = turtle.Screen()', '    screen.setup(420, 400)',
                  f'    screen.title("{head} — вариант № 1")',
                  '    robot = turtle.Turtle(shape="classic")', '    robot.speed(0)',
                  '    result = draw(robot)', '    print("Шагов, x, y, turn =", result)',
                  '    screen.mainloop()', ''])
    return '\n'.join(lines)
