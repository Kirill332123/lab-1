from pathlib import Path
import streamlit as st
from robot_model import generate_code

st.set_page_config(layout="wide")
st.title("Моделирование траектории робота")
st.subheader("Визуализация модели")
figures = Path(__file__).resolve().parents[1] / "figures"
st.image(str(figures / "robot-ontology.png"), width=960)
st.subheader("Генерация кода на основе модели")
code = generate_code()
st.download_button("Скачать программу Turtle", code, "robot_spiral.py", "text/x-python")
st.code(code, language="python")
