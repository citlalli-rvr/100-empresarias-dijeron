import streamlit as st

# --- CONFIGURACIÓN DE PÁGINA ---
st.set_page_config(page_title="100 Empresarias Dijeron", page_icon="💰", layout="centered")

# --- ESTILOS PERSONALIZADOS (CSS) ---
st.markdown(f"""
    <style>
    /* Fondo de la aplicación */
    .stApp {{
        background-color: #90c08a;
    }}
    
    /* Estilo para los contenedores de respuestas */
    .answer-box {{
        background-color: #0e7635; /* Fondo 2 */
        color: #ffffff;
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        font-weight: bold;
        font-size: 20px;
        margin-bottom: 10px;
        border: 2px solid #f7f0e3;
    }}

    .question-header {{
        background-color: #f75791; /* Fondo 1 */
        color: #ffffff;
        padding: 15px;
        border-radius: 10px;
        text-align: center;
        font-size: 24px;
        margin-bottom: 25px;
    }}
    </style>
    """, unsafe_allow_html=True)

# --- LÓGICA DE DATOS (SITUACIONES) ---
# Aquí puedes agregar más preguntas siguiendo el formato
situaciones = {
    "Situación 1: Recibes un ingreso extra inesperado. ¿Qué haces primero?": [
        {"opcion": "Ahorrar un porcentaje para emergencias", "puntos": 45},
        {"opcion": "Pagar deudas con intereses altos", "puntos": 30},
        {"opcion": "Reinvertir en mi negocio", "puntos": 15},
        {"opcion": "Separar el IVA/Impuestos", "puntos": 7},
        {"opcion": "Darse un pequeño gusto planeado", "puntos": 3},
    ],
    "Situación 2: Un cliente se retrasa con un pago importante. ¿Cómo reaccionas?": [
        {"opcion": "Usar el fondo de emergencia", "puntos": 40},
        {"opcion": "Negociar prórroga con proveedores", "puntos": 25},
        {"opcion": "Revisar y ajustar el flujo de caja", "puntos": 20},
        {"opcion": "Enviar recordatorio formal de cobro", "puntos": 10},
        {"opcion": "Ofrecer descuento por pronto pago futuro", "puntos": 5},
    ],
    "Situación 3: Tienes que decidir entre invertir en marketing o en tecnología. ¿Qué haces?": [
        {"opcion": "Invertir en marketing", "puntos": 35},
        {"opcion": "Invertir en tecnología", "puntos": 25},
        {"opcion": "Hacer una combinación equilibrada", "puntos": 20},
        {"opcion": "Revisar el ROI de ambas opciones", "puntos": 15},
        {"opcion": "Consultar con expertos", "puntos": 5},
    ]
}


# --- INTERFAZ PRINCIPAL ---
def main():
    # Mostrar GIF principal
    st.image("100 empresarias dijeron.gif", use_column_width=True)
    
    st.markdown("---")

    # Selector de situación (para la moderadora)
    pregunta_actual = st.selectbox("Selecciona la situación financiera:", list(situaciones.keys()))
    
    st.markdown(f'<div class="question-header">{pregunta_actual}</div>', unsafe_allow_html=True)

    # Inicializar el estado de las respuestas si no existe
    if 'revealed' not in st.session_state or st.session_state.get('last_q') != pregunta_actual:
        st.session_state['revealed'] = [False] * 5
        st.session_state['last_q'] = pregunta_actual

    # Mostrar las 5 respuestas
    respuestas = situaciones[pregunta_actual]
    
    cols = st.columns(1) # Una sola columna para que parezca el tablero del show

    for i, resp in enumerate(respuestas):
        with cols[0]:
            if st.session_state['revealed'][i]:
                # Respuesta revelada
                st.markdown(f'<div class="answer-box" style="background-color: #f75791;">{resp["opcion"]} - {resp["puntos"]} pts</div>', unsafe_allow_html=True)
            else:
                # Botón para revelar
                if st.button(f"Revelar opción {i+1}", key=f"btn_{i}"):
                    st.session_state['revealed'][i] = True
                    st.rerun()

    # Botón para reiniciar el tablero
    if st.button("Reiniciar Tablero"):
        st.session_state['revealed'] = [False] * 5
        st.rerun()

    # --- PIE DE PÁGINA ---
    st.markdown("---")
    st.info("Dinámica: Fomenta el análisis crítico y la confianza financiera entre emprendedoras.")

if __name__ == "__main__":
    main()