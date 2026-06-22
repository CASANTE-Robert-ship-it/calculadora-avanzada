# =====================================================
# CALCULADORA AVANZADA
# Proyecto Final
# Python + Streamlit
# =====================================================

import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import sympy as sp
import plotly.graph_objects as go
import base64
from pathlib import Path

# =====================================================
# CONFIGURACIÓN DE LA PÁGINA
# =====================================================

st.set_page_config(
    page_title="CALCULADORA AVANZADA",
    layout="wide"
)

# =====================================================
# FONDO jhin
# =====================================================

def agregar_fondo():

    ruta = Path("assets/fondo.png")

    if ruta.exists():

        with open(ruta, "rb") as imagen:
            encoded = base64.b64encode(
                imagen.read()
            ).decode()

        st.markdown(f"""
        <style>

        .stApp {{
            background-image:
            url("data:image/png;base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}

        [data-testid="stSidebar"] {{
            background: rgba(10,10,20,0.95);
        }}

        [data-testid="stSidebar"] * {{
            color: white;
        }}

        h1 {{
            text-shadow: 0px 0px 25px cyan;
        }}

        h3 {{
            text-shadow: 0px 0px 15px magenta;
        }}

        </style>
        """,
        unsafe_allow_html=True)

agregar_fondo()

# =====================================================
# TÍTULO
# =====================================================

st.markdown("""
<div style="text-align:center;">

<h1 style="
color:#00FFFF;
font-size:60px;
">
CALCULADORA AVANZADA
</h1>

<h3 style="
color:#FF00FF;
">
Bienvenidos
</h3>

</div>
""", unsafe_allow_html=True)

# =====================================================
# MENÚ LATERAL
# =====================================================

st.sidebar.markdown("""
# 🌃 MENÚ PRINCIPAL

### Calculadora Avanzada
""")

opcion = st.sidebar.selectbox(
    "Seleccione un tema",
    [
        "📐 Geometría Analítica",
        "⚡ Regla de L'Hôpital",
        "📊 Integrales Definidas"
    ]
)

# =====================================================
# GEOMETRÍA ANALÍTICA
# =====================================================

if opcion == "📐 Geometría Analítica":

    st.header("📐 Geometría Analítica")

    operacion = st.selectbox(
        "Seleccione una operación",
        [
            "Distancia",
            "Punto Medio",
            "Pendiente",
            "Ecuación de la Recta"
        ]
    )

    x1 = st.number_input("x1", value=0.0)
    y1 = st.number_input("y1", value=0.0)

    x2 = st.number_input("x2", value=4.0)
    y2 = st.number_input("y2", value=3.0)

    if operacion == "Distancia":

        distancia = np.sqrt(
            (x2 - x1)**2 +
            (y2 - y1)**2
        )

        st.success(
            f"Distancia = {distancia:.4f}"
        )

    elif operacion == "Punto Medio":

        mx = (x1 + x2)/2
        my = (y1 + y2)/2

        st.success(
            f"Punto Medio = ({mx:.4f}, {my:.4f})"
        )

    elif operacion == "Pendiente":

        if x2 != x1:

            m = (y2-y1)/(x2-x1)

            st.success(
                f"Pendiente = {m:.4f}"
            )

        else:

            st.error("La recta es vertical")

    elif operacion == "Ecuación de la Recta":

        if x2 != x1:

            m = (y2-y1)/(x2-x1)
            b = y1 - m*x1

            st.success(
                f"y = {m:.4f}x + {b:.4f}"
            )

        else:

            st.error("La recta es vertical")

    # Gráfica 2D

    fig, ax = plt.subplots()

    ax.plot(
        [x1, x2],
        [y1, y2],
        marker="o"
    )

    ax.grid(True)

    st.pyplot(fig)

    # Gráfica 3D

    fig3d = go.Figure()

    fig3d.add_trace(
        go.Scatter3d(
            x=[x1, x2],
            y=[y1, y2],
            z=[0, 0],
            mode="lines+markers"
        )
    )

    st.plotly_chart(fig3d)

# =====================================================
# L'HÔPITAL
# =====================================================

elif opcion == "⚡ Regla de L'Hôpital":

    st.header("⚡ Regla de L'Hôpital")

    x = sp.symbols("x")

    expresion = st.text_input(
        "Ingrese la función",
        "(sin(x))/x"
    )

    punto = st.number_input(
        "Valor al que tiende x",
        value=0.0
    )

    try:

        funcion = sp.sympify(expresion)

        limite = sp.limit(
            funcion,
            x,
            punto
        )

        st.success(
            f"Límite = {limite}"
        )

        st.latex(
            sp.latex(funcion)
        )

        f = sp.lambdify(
            x,
            funcion,
            "numpy"
        )

        valores = np.linspace(
            punto-10,
            punto+10,
            1000
        )

        y = f(valores)

        fig, ax = plt.subplots()

        ax.plot(
            valores,
            y
        )

        ax.grid(True)

        st.pyplot(fig)

    except Exception as e:

        st.error(str(e))

# =====================================================
# INTEGRALES DEFINIDAS
# =====================================================

elif opcion == "📊 Integrales Definidas":

    st.header("📊 Integrales Definidas")

    x = sp.symbols("x")

    expresion = st.text_input(
        "Ingrese la función",
        "x**2"
    )

    a = st.number_input(
        "Límite inferior",
        value=0.0
    )

    b = st.number_input(
        "Límite superior",
        value=3.0
    )

    try:

        funcion = sp.sympify(expresion)

        resultado = sp.integrate(
            funcion,
            (x, a, b)
        )

        st.success(
            f"Resultado = {resultado}"
        )

        integral_indef = sp.integrate(
            funcion,
            x
        )

        st.latex(
            sp.latex(integral_indef)
        )

        f = sp.lambdify(
            x,
            funcion,
            "numpy"
        )

        valores = np.linspace(
            a-2,
            b+2,
            500
        )

        y = f(valores)

        fig, ax = plt.subplots()

        ax.plot(
            valores,
            y
        )

        ax.fill_between(
            valores,
            y,
            where=(
                (valores >= a) &
                (valores <= b)
            ),
            alpha=0.3
        )

        ax.grid(True)

        st.pyplot(fig)

        X = np.linspace(a, b, 40)
        Y = np.linspace(a, b, 40)

        X, Y = np.meshgrid(X, Y)

        Z = f(X)

        fig3d = go.Figure(
            data=[
                go.Surface(
                    x=X,
                    y=Y,
                    z=Z
                )
            ]
        )

        st.plotly_chart(fig3d)

    except Exception as e:

        st.error(str(e))

# =====================================================
# PIE DE PÁGINA
# =====================================================

st.markdown("""
---
<center>

Proyecto Final de Cálculo

Python + Streamlit

2026

</center>
""", unsafe_allow_html=True)
