"""Запуск из корня проекта командой python -m streamlit run streamlit/robot.py"""
import streamlit as st
from robot_model import (METHOD, PICTURE, MOVING, ACTIONS, PROCESS, catalog,
                         create_transitions, generate_code, validate)
from graph import render

st.set_page_config(page_title="Модель робота",layout="wide")
st.title("Траектория робота · вариант № 1")
mode = st.radio("Источник траектории", ["Методические указания", "Рисунок для сравнения"], horizontal=True)
pic = mode.startswith("Рисунок")
pattern = PICTURE if pic else METHOD
options = catalog(pattern)
pairs = [(a,b) for a,b,_,_ in pattern]
ss = st.session_state

def reset(full):
    ss.mode_now = mode
    ss.objects = {k:set(v) if full else set() for k,v in options.items()}
    ss.links = list(pairs) if full else []
    ss.moving = list(MOVING) if full else []
    ss.trans = {(a,b):(c,v[:]) for a,b,c,v in pattern} if full else {}
    ss.rev = ss.get("rev",0)+1
    ss.pop("source",None)

if ss.get("mode_now") != mode:
    reset(True)
if pic:
    st.info("Только для сопоставления с PNG. Старт влево, стрелка обозначает курс вверх.")
    limit = 7
else:
    limit = st.number_input("Число витков (num_turns)",1,15,7)
    st.caption("Начало в (0, 0), turn = 1. Условия проверяются перед перемещением.")
a,b = st.columns(2)
a.button("Удалить модель",on_click=reset,args=(False,))
b.button("Загрузить готовую модель",on_click=reset,args=(True,))
st.subheader("1. Создание объектов")
st.caption("Выберите объект из словаря варианта. Можно создать объекты по одному или сразу добавить недостающие.")
kind = st.selectbox("Класс объекта",list(options))
pick = st.selectbox("Имя и кодовое имя",options[kind].keys(),
                    format_func=lambda k: options[kind][k] + " · " + k)
a,b=st.columns(2)
if a.button("Создать объект"):
    ss.objects[kind].add(pick)
if b.button("Добавить все объекты"):
    ss.objects = {k:set(v) for k,v in options.items()}
st.write(" · ".join(f"{k} — {len(v)}" for k,v in ss.objects.items()))
with st.expander("Состав модели"):
    st.table([{"Класс":k,"Имя":v[key],"Код":key} for k,v in options.items() for key in v if key in ss.objects[k]])
st.subheader("2. Создание связей")
states=ss.objects["Состояние"]
a,b=st.columns(2)
variants=[pair for pair in pairs if set(pair)<=states]
link=a.selectbox("Переходить в",variants,format_func=lambda x:" → ".join(x))
if a.button("Создать связь состояний",disabled=not variants) and link not in ss.links:
    ss.links.append(link)
mov=[s for s in MOVING if s in states and PROCESS in ss.objects["Процесс"]]
state=b.selectbox("Выполнять в",mov,format_func=lambda x:x+" → Перемещение")
if b.button("Связать с процессом",disabled=not mov) and state not in ss.moving:
    ss.moving.append(state)
if st.button("Добавить все доступные связи"):
    ss.links,ss.moving=variants,mov
st.write("Переходить в — "+(", ".join(" → ".join(x) for x in ss.links) or "нет связей"))
st.write("Перемещение — "+(", ".join(ss.moving) or "нет связей"))
st.subheader("3. Правила")
if st.button("Запустить правила",disabled=not ss.links):
    ss.trans=create_transitions(ss.links)
    ss.rev+=1
st.write("Объектов «Переход» создано —",len(ss.trans))
if set(ss.links)!=set(pairs) or set(ss.moving)!=set(MOVING) or set(ss.trans)!=set(pairs):
    st.info("Создайте шесть связей состояний и четыре связи с процессом. Затем запустите правила.")
    st.stop()
st.subheader("4. Условия и действия")
if any(ss.objects[k]!=set(v) for k,v in options.items()):
    st.warning("Создайте все условия и действия в разделе 1.")
    st.stop()
st.caption("Действия выполняются в порядке выбора. Для перехода UP → STOP по методичке список пуст.")
if st.button("Заполнить по выбранному источнику"):
    reset(True)
    st.rerun()
rows=[]
for a,b in pairs:
    cond,acts=ss.trans[a,b]
    key=f"{ss.rev}_{a}_{b}"
    c1,c2,c3=st.columns([1,2,3])
    c1.write(a+" → "+b)
    opts=list(options["Условие перехода"])
    v=c2.selectbox("Быть условием перехода",opts,index=opts.index(cond) if cond else None,key="c"+key)
    w=c3.multiselect("Вызывать",list(ACTIONS),default=acts,key="a"+key)
    rows.append((a,b,v,w))
try:
    validate(rows, pattern)
except ValueError as err:
    st.warning(str(err))
    st.stop()
st.subheader("5. Визуализация модели")
svg=render(rows)
st.image(svg,width="stretch")
st.download_button("Скачать схему",svg,"model.svg","image/svg+xml")
st.subheader("Генерация кода на основе модели")
if st.button("Сгенерировать код"):
    ss.source=(limit,generate_code(rows,pic,limit))
if ss.get("source") and ss.source[0]==limit:
    code=ss.source[1]
    st.code(code,language="python")
    st.download_button("Скачать программу Turtle",code,
                       "robot_picture.py" if pic else "robot_spiral.py","text/x-python")
