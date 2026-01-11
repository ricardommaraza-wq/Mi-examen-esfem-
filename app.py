import streamlit as st
import json
import time
import random

st.set_page_config(page_title="Simulacro ESFEM", layout="centered")

# Cargar preguntas
try:
    with open("preguntas.json", "r", encoding="utf-8") as f:
        banco = json.load(f)
except:
    st.error("Error: No se encontró el archivo preguntas.json o está vacío.")
    st.stop()

if 'examen' not in st.session_state:
    # Verificamos que haya preguntas en cada categoría
    if len(banco["comprension"]) >= 25 and len(banco["logica"]) >= 25 and len(banco["general"]) >= 25:
        c = random.sample(banco["comprension"], 25)
        l = random.sample(banco["logica"], 25)
        g = random.sample(banco["general"], 25)
        st.session_state.examen = c + l + g
        random.shuffle(st.session_state.examen)
    else:
        st.warning("Usando todas las preguntas disponibles (menos de 75 encontradas).")
        st.session_state.examen = banco["comprension"] + banco["logica"] + banco["general"]
        random.shuffle(st.session_state.examen)
        
    st.session_state.indice = 0
    st.session_state.puntos = 0
    st.session_state.inicio = time.time()

# Temporizador 1:20:00
restante = (80 * 60) - (time.time() - st.session_state.inicio)
if restante <= 0:
    st.error("¡TIEMPO AGOTADO!")
    st.stop()

mins, secs = divmod(int(restante), 60)
st.sidebar.header(f"⏳ Tiempo: {mins:02d}:{secs:02d}")
st.sidebar.write(f"Progreso: {st.session_state.indice}/75")

if st.session_state.indice < len(st.session_state.examen):
    item = st.session_state.examen[st.session_state.indice]
    st.subheader(f"Pregunta {st.session_state.indice + 1}")
    st.write(item["p"])
    
    for op in item["o"]:
        if st.button(op, use_container_width=True):
            if op == item["c"]:
                st.toast("Correcto ✅")
                st.session_state.puntos += 1
            else:
                st.toast(f"Incorrecto ❌")
            time.sleep(0.5)
            st.session_state.indice += 1
            st.rerun()
else:
    st.balloons()
    st.success(f"### ¡Examen Finalizado!\nPuntaje: {st.session_state.puntos} de {len(st.session_state.examen)}")
    if st.button("Reiniciar Simulacro"):
        del st.session_state.examen
        st.rerun()
