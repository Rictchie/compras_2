# -*- coding: utf-8 -*-
"""
Compra Insights | Simulador de comercio electrónico
Reutiliza los modelos de clasificación y regresión de la sesión 11.
No requiere librerías adicionales ni archivos de estilo externos.
"""

from pathlib import Path
from html import escape
import math
import textwrap

import joblib
import pandas as pd
import streamlit as st


# ─────────────────────────────────────────────────────────────
# 1. CONFIGURACIÓN Y DISEÑO VISUAL
# ─────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="Compra Insights | Analítica predictiva",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="collapsed",
)

CSS = """
<style>
:root {
    --ink: #14233d;
    --muted: #526780;
    --teal: #087f8c;
    --mint: #50e3bc;
    --border: #dce6f1;
}
[data-testid="stAppViewContainer"], .stApp {
    background: radial-gradient(ellipse at 10% 0%, #d7e9ff 0%, transparent 45%),
                radial-gradient(ellipse at 100% 45%, #d7f2ee 0%, transparent 38%),
                #edf2f8;
    color: var(--ink);
}
[data-testid="stHeader"] { background: transparent; }
.block-container, [data-testid="stMainBlockContainer"] {
    max-width: 1440px;
    padding-top: 3.6rem;
    padding-bottom: 1.4rem;
    padding-left: clamp(1rem, 4vw, 4rem);
    padding-right: clamp(1rem, 4vw, 4rem);
}
[data-testid="stVerticalBlock"] { gap: 0.8rem; }
[data-testid="stHorizontalBlock"] { align-items: stretch; }
[data-testid="stForm"] {
    background: rgba(255,255,255,.96);
    border: 1px solid var(--border);
    border-radius: 23px;
    padding: 1.35rem 1.45rem 1.25rem;
    box-shadow: 0 12px 35px rgba(30,55,85,.08);
}
[data-testid="stWidgetLabel"] p {
    color: #293e59 !important;
    font-size: .86rem;
    font-weight: 650;
}
[data-testid="stNumberInput"] input,
[data-baseweb="select"] > div,
[data-baseweb="input"] > div {
    color: #14233d !important;
    background-color: #f5f8fc !important;
}
[data-testid="stNumberInput"] button { background-color: #e9eff7; color: #293e59; }
[data-testid="stRadio"] label p, [data-testid="stRadio"] label {
    color: #293e59 !important;
}
[data-testid="stSlider"] [data-testid="stTickBarMin"],
[data-testid="stSlider"] [data-testid="stTickBarMax"] {
    color: #62758b !important;
}
[data-testid="stSlider"] [role="slider"] {
    background-color: #087f8c !important;
    box-shadow: 0 0 0 4px rgba(8,127,140,.15);
}
[data-testid="stSlider"] [data-baseweb="slider"] { padding-top: .35rem; }
[data-testid="stFormSubmitButton"] button {
    background: linear-gradient(105deg, #076c86, #078f88) !important;
    border: none !important;
    color: white !important;
    min-height: 3.15rem;
    font-weight: 700;
    border-radius: 13px;
    box-shadow: 0 6px 18px rgba(8,127,140,.24);
    transition: filter .15s ease;
}
[data-testid="stFormSubmitButton"] button:hover { filter: brightness(1.12); }
[data-testid="stFormSubmitButton"] button:focus-visible {
    outline: 3px solid #5cdac5;
    outline-offset: 3px;
}
[data-testid="stFormSubmitButton"] button p { color: white !important; }
.insight-hero {
    position: relative;
    overflow: hidden;
    isolation: isolate;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1.4rem;
    background: linear-gradient(112deg, #102441 2%, #19395b 58%, #11565e 100%);
    padding: 1.65rem 2.1rem;
    border-radius: 24px;
    box-shadow: 0 12px 32px rgba(17,42,69,.20);
    color: #fff;
}
.insight-hero::before, .insight-hero::after {
    content: "";
    z-index: -1;
    position: absolute;
    border: 1px solid rgba(119,237,216,.14);
    border-radius: 50%;
    width: 260px; height: 260px; right: -50px; top: -100px;
}
.insight-hero::after { width: 340px; height: 340px; right: -85px; top: -140px; }
.brand-line {
    color: #a6e9dd; font-size: .75rem; text-transform: uppercase;
    letter-spacing: .13em; font-weight: 750; display: flex;
    align-items: center; gap: .55rem; margin-bottom: .45rem;
}
.brand-mark {
    display: inline-grid; place-items: center; width: 28px; height: 28px;
    border-radius: 8px; background: #50e3bc; color: #124050;
    font-size: 1.05rem; font-weight: 900;
}
.insight-hero h1 {
    font-size: clamp(1.8rem,3vw,2.77rem); line-height: 1.1;
    letter-spacing: -.045em; color: #fff !important; margin: 0 0 .45rem;
    padding: 0; font-weight: 780;
}
.insight-hero p { color: #d3e6f5; margin: 0; font-size: .96rem; }
.hero-meta {
    display: flex; align-items: flex-end; flex-direction: column;
    gap: .55rem; flex-shrink: 0; text-align: right;
}
.hero-tag {
    display: inline-flex; gap: .45rem; align-items: center;
    padding: .42rem .7rem; border-radius: 99px;
    background: rgba(80,227,188,.14); border: 1px solid rgba(80,227,188,.4);
    color: #bdf9e9; font-weight: 650; font-size: .72rem; white-space: nowrap;
}
.hero-dot { display: block; width: 7px; height: 7px; border-radius: 50%; background: #50e3bc; }
.hero-meta small { font-size: .72rem; color: #c3dceb; }
.form-head { margin-bottom: .1rem; }
.form-head h2, .result-head h2 {
    padding: 0; margin: 0; letter-spacing: -.027em;
    font-size: 1.34rem; font-weight: 760; color: #14233d !important;
}
.form-head p { color: #526780; font-size: .84rem; margin: .22rem 0 .2rem; }
.field-group {
    display: flex; align-items: center; gap: .55rem;
    border-bottom: 1px solid #e4edf5; padding-bottom: .5rem; margin-bottom: .15rem;
    color: #087f8c; font-weight: 740; font-size: .77rem;
    text-transform: uppercase; letter-spacing: .065em;
}
.field-group i {
    width: 8px; height: 8px; border-radius: 50%; background: #087f8c;
    display: inline-block; flex-shrink: 0;
}
.field-hint { margin-top: .15rem; color: #62758b; font-size: .74rem; }
.result-panel {
    display: flex; flex-direction: column; gap: .95rem;
    padding: 1.35rem 1.45rem 1.25rem;
    border-radius: 23px; color: #edf7ff;
    min-height: 545px;
    background: linear-gradient(156deg, #172b48 0%, #12233b 65%, #132e44 100%);
    border: 1px solid #27445e; box-shadow: 0 12px 35px rgba(21,43,70,.18);
}
.result-head { display: flex; justify-content: space-between; gap: .8rem; align-items: flex-start; }
.result-head h2 { color: #fff !important; }
.result-head p { color: #b0c5dc; margin: .2rem 0 0; font-size: .8rem; }
.status {
    padding: .34rem .62rem; border-radius: 99px; font-weight: 700;
    font-size: .69rem; white-space: nowrap; line-height: 1.45;
}
.status.wait { background: #304761; color: #d7e6f6; }
.status.yes { background: #144a43; color: #88f5d3; }
.status.no { background: #51432d; color: #ffe0a0; }
.score-row { display: flex; align-items: center; justify-content: center; gap: 1.2rem; }
.donut {
    width: 150px; height: 150px; aspect-ratio: 1;
    border-radius: 50%; position: relative; display: grid; place-items: center;
    flex: 0 0 150px; box-shadow: 0 0 24px rgba(54,205,190,.08);
}
.donut::before {
    position: absolute; content: ""; inset: 12px; border-radius: 50%;
    background: #172c46; border: 1px solid #2b415c;
}
.donut-inner { z-index: 1; text-align: center; display: grid; gap: .08rem; }
.donut-number { font-size: 1.7rem; font-weight: 800; letter-spacing: -.045em; color: #fff; }
.donut-label { font-size: .68rem; color: #b3cce1; }
.score-legend { flex: 1; min-width: 0; display: grid; gap: .85rem; }
.legend-item { display: grid; gap: .2rem; }
.legend-top { display: flex; align-items: center; justify-content: space-between; gap: .4rem; }
.legend-name { color: #c3d7e9; font-size: .79rem; display: flex; align-items: center; gap: .4rem; }
.legend-dot { width: 9px; height: 9px; border-radius: 50%; display: inline-block; flex-shrink: 0; }
.legend-value { color: #fff; font-weight: 750; font-size: 1.09rem; white-space: nowrap; font-variant-numeric: tabular-nums; }
.mini-track { background: #2d445e; height: 6px; border-radius: 99px; overflow: hidden; }
.mini-fill { height: 100%; border-radius: 99px; }
.amount-card {
    position: relative; display: flex; align-items: center; justify-content: space-between;
    gap: .7rem; padding: .95rem 1.1rem;
    border-radius: 15px; border: 1px solid #2d4f66;
    background: linear-gradient(115deg, #213953, #1c4551);
}
.amount-card .amount-label { color: #c5dbe7; font-size: .79rem; font-weight: 650; }
.amount-card .amount-value { font-size: clamp(1.6rem, 2.5vw, 2.22rem); color: #fff; font-weight: 800; line-height: 1.2; letter-spacing: -.04em; }
.amount-card .amount-note { color: #b8d1dc; font-size: .72rem; margin-top: .22rem;}
.amount-symbol { width: 42px; height: 42px; flex-shrink: 0; border-radius: 13px; display: grid; place-items: center; color: #a8f6e0; background: rgba(80,227,188,.13); font-size: 1.15rem; font-weight: 800; }
.readout { border-top: 1px solid #334b63; padding-top: .8rem; }
.readout-title { color: #b9d1e5; font-size: .73rem; font-weight: 700; letter-spacing: .055em; text-transform: uppercase; margin-bottom: .45rem; }
.readout-text { font-size: .87rem; line-height: 1.5; color: #f0f6ff; margin: 0; }
.scenario { display: flex; flex-wrap: wrap; gap: .35rem; margin-top: .55rem; }
.scenario span { color: #d4e4f1; background: #293f58; border: 1px solid #395470; border-radius: 99px; padding: .25rem .5rem; font-size: .7rem; }
.note { color: #b4cbe0; font-size: .69rem; line-height: 1.45; margin-top: auto; padding-top: .15rem; }
.footer-line {
    display: flex; justify-content: space-between; gap: .7rem; flex-wrap: wrap;
    padding: .45rem .15rem; color: #50677e; font-size: .73rem;
}
.footer-line strong { color: #274960; }
@media (max-width: 1000px) {
    .score-row { gap: .7rem; }
    .donut { width: 122px; height: 122px; flex-basis: 122px; }
    .donut-number { font-size: 1.4rem; }
    .legend-top { flex-wrap: wrap; }
}
@media (max-width: 700px) {
    .block-container, [data-testid="stMainBlockContainer"] {
        padding-top: 3.1rem; padding-left: .85rem; padding-right: .85rem;
    }
    .insight-hero { flex-direction: column; align-items: flex-start; padding: 1.25rem; gap: .9rem; }
    .hero-meta { align-items: flex-start; text-align: left; }
    [data-testid="stForm"], .result-panel { padding: 1.1rem; }
    .result-panel { min-height: auto; }
    .score-row { gap: 1.1rem; }
    .legend-top { flex-wrap: nowrap; }
}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)


def render_html(content):
    """Inserta una sección visual sin generar bloques de código Markdown."""
    st.markdown(textwrap.dedent(content).strip(), unsafe_allow_html=True)


render_html("""
<div class="insight-hero">
  <div>
    <div class="brand-line"><span class="brand-mark">↗</span> Compra Insights</div>
    <h1>Inteligencia predictiva de compras</h1>
    <p>Explora un perfil de cliente y estima su intención y monto de compra.</p>
  </div>
  <div class="hero-meta">
    <span class="hero-tag"><span class="hero-dot"></span> Datos simulados</span>
    <small>Clasificación + regresión · Comercio electrónico</small>
  </div>
</div>
""")


# ─────────────────────────────────────────────────────────────
# 2. MODELOS Y PREDICCIÓN
# ─────────────────────────────────────────────────────────────

@st.cache_resource(show_spinner=False)
def cargar_modelos():
    # Los dos archivos deben estar junto a app.py.
    carpeta = Path(__file__).resolve().parent
    return (
        joblib.load(carpeta / "clasificador.joblib"),
        joblib.load(carpeta / "regresor.joblib"),
    )


def predecir(nuevo):
    clasificador, regresor = cargar_modelos()
    clase = clasificador.predict(nuevo)[0]

    # Busca la clase positiva por su etiqueta, no por su posición.
    indice_positivo = list(clasificador.classes_).index(1)
    prob = float(clasificador.predict_proba(nuevo)[0, indice_positivo])
    monto = float(regresor.predict(nuevo)[0])

    if not math.isfinite(prob) or not 0.0 <= prob <= 1.0:
        raise ValueError("El clasificador devolvió una probabilidad inválida.")
    if not math.isfinite(monto):
        raise ValueError("El regresor devolvió un monto inválido.")
    if clase not in (0, 1):
        raise ValueError("La clase predicha no corresponde a 0 o 1.")

    return {
        "clase": int(clase),
        "prob": prob,
        "monto": monto,
        "perfil": nuevo.iloc[0].to_dict(),
    }


# ─────────────────────────────────────────────────────────────
# 3. FORMULARIO: MISMAS VARIABLES Y RANGOS DEL MODELO ORIGINAL
# ─────────────────────────────────────────────────────────────

izquierda, derecha = st.columns([1.17, 1], gap="large")
with izquierda:
    with st.form("perfil_cliente", clear_on_submit=False):
        render_html("""
        <div class="form-head">
          <h2>Perfil del cliente</h2>
          <p>Configura las características para simular un escenario.</p>
        </div>
        """)

        col1, col2 = st.columns(2, gap="medium")

        with col1:
            render_html('<div class="field-group"><i></i> Perfil y valor</div>')
            edad = st.slider("Edad (años)", 18, 69, 35)
            ingresos = st.number_input(
                "Ingresos (S/)", 619.0, 13755.0, 3500.0, step=100.0
            )
            antiguedad = st.slider("Antigüedad (meses)", 1, 60, 24)
            compras = st.slider("Compras históricas", 0, 12, 8)
            gasto = st.number_input(
                "Gasto histórico (S/)", 28.74, 1111.61, 220.0, step=10.0
            )

        with col2:
            render_html('<div class="field-group"><i></i> Actividad y preferencias</div>')
            visitas = st.slider("Visitas históricas", 2, 23, 16)
            satisfaccion = st.slider("Satisfacción (1–5)", 1, 5, 4)
            membresia = st.selectbox(
                "Membresía", ["Basica", "Premium"], index=1,
                format_func=lambda x: "Básica" if x == "Basica" else x,
            )
            region = st.selectbox("Región", ["Costa", "Sierra", "Selva"])
            canal = st.radio("Canal de compra", ["App", "Web"], horizontal=True)

        enviar = st.form_submit_button(
            "Calcular predicción  →", type="primary", use_container_width=True
        )
        render_html('<div class="field-hint">Puedes modificar el perfil y calcular una nueva predicción en cualquier momento.</div>')


# ─────────────────────────────────────────────────────────────
# 4. EJECUCIÓN Y CONSERVACIÓN DEL ÚLTIMO RESULTADO
# ─────────────────────────────────────────────────────────────

if "compra_resultado" not in st.session_state:
    st.session_state["compra_resultado"] = None

if enviar:
    # Conserva exactamente los nombres de las variables del entrenamiento.
    nuevo = pd.DataFrame({
        "Edad": [edad],
        "Ingresos": [ingresos],
        "Antiguedad": [antiguedad],
        "Compras": [compras],
        "Gasto_Historico": [gasto],
        "Visitas": [visitas],
        "Satisfaccion": [satisfaccion],
        "Membresia": [membresia],
        "Region": [region],
        "Canal": [canal],
    })

    st.session_state["compra_resultado"] = None
    with derecha:
        try:
            with st.spinner("Analizando el perfil del cliente…"):
                st.session_state["compra_resultado"] = predecir(nuevo)
        except FileNotFoundError:
            st.error("No se encontraron los modelos. Coloca clasificador.joblib y regresor.joblib junto a app.py.")
        except Exception as error:
            st.error("No fue posible calcular la predicción. Verifica las versiones de las librerías y los modelos.")
            with st.expander("Detalle técnico"):
                st.code(f"{type(error).__name__}: {error}", language="text")


# ─────────────────────────────────────────────────────────────
# 5. DASHBOARD DE RESULTADOS
# ─────────────────────────────────────────────────────────────

resultado = st.session_state["compra_resultado"]

if resultado is None:
    # Estado inicial: no se muestran datos ficticios ni probabilidades inventadas.
    estado = "Pendiente"
    clase_css = "wait"
    subtitulo = "Completa el perfil y calcula una predicción"
    prob_texto = no_texto = "—"
    prob_ancho = no_ancho = 0
    fondo_dona = "#334963"
    monto_texto = "S/ —"
    lectura = "Los resultados del clasificador y del regresor aparecerán aquí al calcular la predicción."
    chips = ""
else:
    clase = resultado["clase"]
    prob = resultado["prob"] * 100
    no_compra = 100 - prob
    monto = resultado["monto"]
    perfil = resultado["perfil"]
    estado = "Sí compra" if clase == 1 else "No compra"
    clase_css = "yes" if clase == 1 else "no"
    subtitulo = "Último escenario calculado"
    prob_texto = f"{prob:.1f}%"
    no_texto = f"{no_compra:.1f}%"
    prob_ancho = prob
    no_ancho = no_compra
    monto_texto = f"S/ {monto:,.2f}"
    fondo_dona = f"conic-gradient(#50e3bc 0% {prob:.6f}%, #7594ce {prob:.6f}% 100%)"
    if clase == 1:
        lectura = "El clasificador predice que el cliente realizará una compra. El monto muestra la estimación del regresor si se concreta."
    else:
        lectura = "El clasificador predice que el cliente no comprará. El monto sigue siendo una estimación condicional, no un ingreso esperado."

    # Los valores de texto se escapan antes de insertarlos en el HTML.
    membresia_txt = "Básica" if perfil["Membresia"] == "Basica" else str(perfil["Membresia"])
    etiquetas = [
        f'{int(perfil["Edad"])} años',
        membresia_txt,
        str(perfil["Region"]),
        str(perfil["Canal"]),
        f'{int(perfil["Satisfaccion"])}/5 satisfacción',
    ]
    chips = '<div class="scenario">' + "".join(
        f"<span>{escape(etiqueta)}</span>" for etiqueta in etiquetas
    ) + "</div>"


with derecha:
    render_html(f"""
    <section class="result-panel" aria-label="Resultados de predicción">
      <div class="result-head">
        <div>
          <h2>Resultados de predicción</h2>
          <p>{subtitulo}</p>
        </div>
        <span class="status {clase_css}">{estado}</span>
      </div>
      <div class="score-row">
        <div class="donut" style="background:{fondo_dona}" role="img"
             aria-label="Probabilidad de compra: {prob_texto}; probabilidad de no compra: {no_texto}">
          <div class="donut-inner">
            <span class="donut-number">{prob_texto}</span>
            <span class="donut-label">Prob. de compra</span>
          </div>
        </div>
        <div class="score-legend">
          <div class="legend-item">
            <div class="legend-top">
              <span class="legend-name"><span class="legend-dot" style="background:#50e3bc"></span> Compra</span>
              <span class="legend-value">{prob_texto}</span>
            </div>
            <div class="mini-track"><div class="mini-fill" style="width:{prob_ancho:.6f}%;background:#50e3bc"></div></div>
          </div>
          <div class="legend-item">
            <div class="legend-top">
              <span class="legend-name"><span class="legend-dot" style="background:#7594ce"></span> No compra</span>
              <span class="legend-value">{no_texto}</span>
            </div>
            <div class="mini-track"><div class="mini-fill" style="width:{no_ancho:.6f}%;background:#7594ce"></div></div>
          </div>
        </div>
      </div>
      <div class="amount-card">
        <div>
          <div class="amount-label">Monto estimado si compra</div>
          <div class="amount-value">{monto_texto}</div>
          <div class="amount-note">Predicción del modelo de regresión</div>
        </div>
        <div class="amount-symbol">S/</div>
      </div>
      <div class="readout">
        <div class="readout-title">Interpretación del escenario</div>
        <p class="readout-text">{lectura}</p>
        {chips}
      </div>
      <div class="note">Probabilidades no calibradas. El monto es condicional a que ocurra la compra. Aplicación educativa con datos simulados.</div>
    </section>
    """)


render_html("""
<div class="footer-line">
  <span><strong>Compra Insights</strong> · Ciencia de datos aplicada</span>
  <span>Modelos entrenados previamente · Streamlit</span>
</div>
""")
