"""
NICOLAS SOTOMAYOR | PERFORMANCE DASHBOARD

Dashboard deportivo desarrollado con:
- Python
- Streamlit
- Plotly
- Pandas
- Turso Database

Vista publica de seguimiento individual.
"""

import asyncio
import html

import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from database import (
    obtener_partidos,
    registrar_partido,
    actualizar_partido,
    eliminar_partido,
)
from datetime import date

import base64
from pathlib import Path

# ============================================================
# 1. CONFIGURACION GENERAL
# ============================================================

st.set_page_config(
    page_title="Nicolas Sotomayor | Performance",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ============================================================
# 2. PALETA DE COLORES
# ============================================================

AZUL_NOCHE = "#0B132B"
AZUL_TARJETA = "#1C2541"
AMARILLO = "#FCD116"
ROJO = "#D90429"
BLANCO = "#FFFFFF"
GRIS = "#E0E1DD"


# ============================================================
# 3. ESTILOS CSS
# ============================================================

st.markdown(
    """
    <style>

    /* Fondo principal */

    .stApp {
        background-color: #0B132B;
        color: #FFFFFF;
    }

    /* Contenedor principal */

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1450px;
    }

    /* Tipografia */

    h1, h2, h3 {
        color: #FFFFFF !important;
        font-weight: 800 !important;
    }

    p {
        color: #E0E1DD;
    }

    /* Encabezado deportivo */

    .player-header {
        background:
            linear-gradient(
                120deg,
                #1C2541 0%,
                #0B132B 100%
            );

        border: 1px solid #354366;
        border-left: 6px solid #FCD116;

        border-radius: 18px;
        padding: 30px;
        margin-bottom: 28px;
    }

    .player-name {
        font-size: clamp(28px, 4vw, 46px);
        font-weight: 900;
        color: #FFFFFF;
        letter-spacing: 1px;
        line-height: 1.15;
    }

    .player-position {
        color: #FCD116;
        font-size: 17px;
        font-weight: 700;
        margin-top: 10px;
    }

    .player-team {
        color: #E0E1DD;
        font-size: 15px;
        margin-top: 8px;
    }

    .player-number {
        color: #FCD116;
        font-size: 64px;
        font-weight: 900;
        line-height: 1;
    }

    /* Tarjetas KPI */

    .kpi-card {
        background: #1C2541;

        border: 1px solid #354366;
        border-top: 3px solid #FCD116;

        border-radius: 14px;

        padding: 22px 14px;
        text-align: center;

        min-height: 140px;

        margin-bottom: 12px;
    }

    .kpi-label {
        color: #E0E1DD;
        font-size: 13px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.6px;
    }

    .kpi-value {
        color: #FCD116;
        font-size: clamp(25px, 3vw, 38px);
        font-weight: 900;
        margin-top: 12px;
    }

    /* Titulos de secciones */

    .section-title {
        color: #FFFFFF;

        font-size: 22px;
        font-weight: 800;

        border-left: 4px solid #D90429;

        padding-left: 12px;
        margin-top: 30px;
        margin-bottom: 20px;
    }

    /* Paneles */

    .dashboard-panel {
        background: #1C2541;

        border: 1px solid #354366;
        border-radius: 14px;

        padding: 18px;
    }

    /* Selectores */

    div[data-baseweb="select"] > div {
        background-color: #1C2541;
        color: #FFFFFF;
        border-color: #465577;
    }

    /* Tabla */

    div[data-testid="stDataFrame"] {
        border: 1px solid #354366;
        border-radius: 12px;
    }

    /* Pie de pagina */

    .footer {
        text-align: center;
        color: #E0E1DD;
        font-size: 12px;
        margin-top: 45px;
        padding-top: 20px;
        border-top: 1px solid #354366;
    }

    @media (max-width: 640px) {

        .block-container {
            padding-left: 1rem;
            padding-right: 1rem;
        }

        .player-header {
            padding: 20px;
        }

        .player-number {
            font-size: 46px;
        }

        .kpi-card {
            min-height: 120px;
        }

    }

   /* =====================================================
   NICOLAS SOTOMAYOR - MOBILE PREMIUM HERO
   ===================================================== */

@media (max-width: 768px) {

    .hero-premium {
        display: flex !important;
        flex-direction: column !important;
        position: relative !important;
        min-height: 580px !important;
        overflow: hidden !important;
        background: #0B132B !important;
    }

    .hero-image {
        position: absolute !important;
        inset: 0 !important;
        width: 100% !important;
        height: 100% !important;
        min-height: 0 !important;
        overflow: hidden !important;
        z-index: 1 !important;
    }

    .hero-image img {
        width: 100% !important;
        height: 100% !important;
        min-height: 0 !important;
        object-fit: cover !important;
        object-position: center 35% !important;
        display: block !important;
    }

    .hero-image::after {
        content: "";
        position: absolute;
        inset: 0;
        background: linear-gradient(
            180deg,
            rgba(11,19,43,0.10) 0%,
            rgba(11,19,43,0.15) 30%,
            rgba(11,19,43,0.65) 60%,
            rgba(11,19,43,0.98) 100%
        );
        pointer-events: none;
    }

    .hero-content {
        position: relative !important;
        z-index: 2 !important;
        flex: 0 0 auto !important;
        width: 100% !important;
        box-sizing: border-box !important;
        min-width: 0 !important;
        min-height: 580px !important;
        padding: 300px 22px 28px !important;
        justify-content: flex-end !important;
        background: transparent !important;
    }

    .hero-player-name {
        font-size: clamp(30px, 9vw, 42px) !important;
        line-height: 1.05 !important;
        text-shadow: 0 3px 14px rgba(0,0,0,0.6);
    }

    .hero-content > div {
        max-width: 100%;
    }

    }

    /* =====================================================
   THE JOURNEY - TRAYECTORIA DEPORTIVA
   ===================================================== */

.journey-heading {
    text-align: center;
    margin: 55px 0 30px;
}

.journey-eyebrow {
    color: #FCD116;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 3px;
}

.journey-title {
    color: #FFFFFF;
    font-size: clamp(28px, 4vw, 42px);
    font-weight: 900;
    margin-top: 10px;
}

.journey-subtitle {
    color: #E0E1DD;
    font-size: 14px;
    margin-top: 12px;
}

.journey-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 20px;
    margin-bottom: 40px;
}

.journey-card {
    background: #1C2541;
    border: 1px solid #354366;
    border-top: 4px solid #D90429;
    border-radius: 16px;
    padding: 26px;
    min-width: 0;
    transition: transform 0.25s ease;
}

.journey-card:hover {
    transform: translateY(-5px);
}

.journey-year {
    color: #FCD116;
    font-size: 38px;
    font-weight: 900;
}

.journey-card-title {
    color: #FFFFFF;
    font-size: 18px;
    font-weight: 800;
    margin-top: 14px;
}

.journey-card-text {
    color: #E0E1DD;
    font-size: 14px;
    line-height: 1.7;
    margin-top: 12px;
}

.journey-highlight {
    color: #FCD116;
    font-weight: 800;
}

@media (max-width: 768px) {

    .journey-heading {
        margin-top: 35px;
    }

    .journey-grid {
        grid-template-columns: 1fr;
        gap: 14px;
    }

    .journey-card {
        padding: 22px;
    }

    .journey-year {
        font-size: 32px;
    }

    }

    /* =====================================================
   THE JOURNEY - FOTOGRAFIAS
   ===================================================== */

.journey-card {
    padding: 0 !important;
    overflow: hidden;
}

.journey-photo {
    width: 100%;
    height: 250px;
    overflow: hidden;
    background: #0B132B;
}

.journey-photo img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
    transition: transform 0.4s ease;
}

.journey-card:hover .journey-photo img {
    transform: scale(1.04);
}

.journey-body {
    padding: 24px;
}

@media (max-width: 768px) {

    .journey-photo {
        height: 280px;
    }

    .journey-body {
        padding: 22px;
    }

    }

    /* =====================================================
   RAICES AUQUISTAS - IDENTIDAD Y PERTENENCIA
   ===================================================== */

.aucas-story {
    display: grid;
    grid-template-columns: 0.85fr 1.15fr;
    background: linear-gradient(135deg, #1C2541, #0B132B);
    border: 1px solid #354366;
    border-left: 5px solid #D90429;
    border-radius: 20px;
    overflow: hidden;
    margin: 35px 0 50px;
}

.aucas-story-photo {
    position: relative;
    min-height: 520px;
    overflow: hidden;
}

.aucas-story-photo img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: center;
    display: block;
}

.aucas-story-content {
    padding: 45px 40px;
    display: flex;
    flex-direction: column;
    justify-content: center;
}

.aucas-story-eyebrow {
    color: #FCD116;
    font-size: 12px;
    font-weight: 900;
    letter-spacing: 3px;
    margin-bottom: 18px;
}

.aucas-story-title {
    color: #FFFFFF;
    font-size: clamp(28px, 3.5vw, 44px);
    font-weight: 900;
    line-height: 1.15;
    margin-bottom: 22px;
}

.aucas-story-title span {
    color: #FCD116;
}

.aucas-story-text {
    color: #E0E1DD;
    font-size: 15px;
    line-height: 1.85;
}

.aucas-story-text p {
    margin-bottom: 15px;
}

.aucas-story-highlight {
    color: #FCD116;
    font-weight: 800;
}

.aucas-story-signature {
    margin-top: 22px;
    padding-top: 20px;
    border-top: 1px solid #354366;
    color: #FFFFFF;
    font-size: 14px;
    font-weight: 800;
    letter-spacing: 1px;
}

@media (max-width: 768px) {

    .aucas-story {
        grid-template-columns: 1fr;
    }

    .aucas-story-photo {
        min-height: 0;
        height: 340px;
    }

    .aucas-story-content {
        padding: 28px 22px;
    }

    .aucas-story-title {
        font-size: 30px;
    }

    .aucas-story-text {
        font-size: 14px;
        line-height: 1.75;
    }

    }

    /* =====================================================
   PARTNER WITH NICO - PERFIL COMERCIAL
   ===================================================== */

.partner-section {
    background: linear-gradient(
        135deg,
        #1C2541 0%,
        #0B132B 100%
    );
    border: 1px solid #354366;
    border-top: 4px solid #FCD116;
    border-radius: 20px;
    padding: 45px;
    margin: 50px 0 35px;
    text-align: center;
}

.partner-eyebrow {
    color: #FCD116;
    font-size: 12px;
    font-weight: 900;
    letter-spacing: 3px;
    margin-bottom: 18px;
}

.partner-title {
    color: #FFFFFF;
    font-size: clamp(30px, 4vw, 48px);
    font-weight: 900;
    line-height: 1.15;
    margin-bottom: 20px;
}

.partner-title span {
    color: #FCD116;
}

.partner-description {
    color: #E0E1DD;
    font-size: 16px;
    line-height: 1.85;
    max-width: 850px;
    margin: 0 auto 30px;
}

.partner-opportunities {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 12px;
    margin: 30px 0;
}

.partner-tag {
    background: #0B132B;
    border: 1px solid #465577;
    border-radius: 30px;
    padding: 10px 18px;
    color: #FFFFFF;
    font-size: 13px;
    font-weight: 600;
}

.partner-agency {
    border-top: 1px solid #354366;
    margin-top: 35px;
    padding-top: 30px;
}

.partner-agency-title {
    color: #FCD116;
    font-size: 13px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 10px;
}

.partner-agency-name {
    color: #FFFFFF;
    font-size: 25px;
    font-weight: 900;
    margin-bottom: 25px;
}

.partner-buttons {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 12px;
}

.partner-button {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    min-height: 48px;
    padding: 13px 20px;
    border-radius: 10px;
    text-decoration: none !important;
    font-size: 13px;
    font-weight: 800;
    transition: transform 0.2s ease;
}

.partner-button:hover {
    transform: translateY(-3px);
}

.partner-button:focus-visible {
    outline: 3px solid #FFFFFF;
    outline-offset: 3px;
}

.partner-button-primary {
    background: #FCD116;
    color: #0B132B !important;
}

.partner-button-secondary {
    background: #D90429;
    color: #FFFFFF !important;
}

.partner-button-outline {
    background: transparent;
    border: 1px solid #E0E1DD;
    color: #FFFFFF !important;
}

@media (max-width: 768px) {

    .partner-section {
        padding: 30px 20px;
        margin-top: 35px;
    }

    .partner-title {
        font-size: 30px;
    }

    .partner-description {
        font-size: 14px;
        line-height: 1.75;
    }

    .partner-buttons {
        flex-direction: column;
    }

    .partner-button {
        width: 100%;
        box-sizing: border-box;
    }

    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# 4. FUNCIONES AUXILIARES
# ============================================================

def cargar_imagen_base64(nombre_archivo):
    """
    Convierte una imagen local a Base64 para mostrarla
    dentro del HTML personalizado de Streamlit.
    """

    ruta = Path(__file__).parent / "assets" / nombre_archivo

    if not ruta.is_file():
        return None

    imagen = ruta.read_bytes()

    return base64.b64encode(imagen).decode("utf-8")

def tarjeta_kpi(titulo, valor):
    """
    Genera una tarjeta KPI con HTML compacto
    para evitar problemas de interpretacion Markdown.
    """

    titulo_seguro = html.escape(str(titulo))
    valor_seguro = html.escape(str(valor))

    contenido = (
        '<div class="kpi-card">'
        f'<div class="kpi-label">{titulo_seguro}</div>'
        f'<div class="kpi-value">{valor_seguro}</div>'
        '</div>'
    )

    st.markdown(
        contenido,
        unsafe_allow_html=True,
    )


def configurar_grafico(figura):
    """
    Aplica la identidad visual a los graficos Plotly.
    """

    figura.update_layout(
        paper_bgcolor=AZUL_TARJETA,
        plot_bgcolor=AZUL_TARJETA,
        font=dict(
            color=BLANCO,
            family="Arial",
        ),
        margin=dict(
            l=20,
            r=20,
            t=45,
            b=30,
        ),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="left",
            x=0,
        ),
        hoverlabel=dict(
            bgcolor=AZUL_NOCHE,
            font_color=BLANCO,
        ),
    )

    return figura


def cargar_datos():
    """
    Obtiene los registros desde Turso.

    Cada consulta recupera los datos actuales.
    """

    registros = asyncio.run(obtener_partidos())

    if not registros:
        return pd.DataFrame()

    df = pd.DataFrame(registros)

    df["fecha"] = pd.to_datetime(
        df["fecha"],
        errors="coerce",
    )

    for columna in ["minutos", "goles", "asistencias"]:
        df[columna] = pd.to_numeric(
            df[columna],
            errors="coerce",
        ).fillna(0)

    return df

# ============================================================
# 4.1. AUTENTICACION DEL ADMINISTRADOR
# ============================================================

import hmac


def inicializar_sesion():
    """
    Inicializa el estado de autenticacion.
    """

    if "admin_autenticado" not in st.session_state:
        st.session_state.admin_autenticado = False


def validar_password(password):
    """
    Compara la contraseña ingresada con la almacenada
    en Streamlit Secrets.
    """

    password_correcta = st.secrets["ADMIN_PASSWORD"]

    return hmac.compare_digest(
        password.encode("utf-8"),
        password_correcta.encode("utf-8"),
    )


def mostrar_login():
    """
    Muestra el formulario de acceso administrativo.
    """

    st.markdown(
        '<div class="section-title">ACCESO ADMINISTRATIVO</div>',
        unsafe_allow_html=True,
    )

    st.info(
        "Esta sección está reservada para la administración "
        "del seguimiento deportivo de Nicolás Sotomayor."
    )

    with st.form("form_login"):

        password = st.text_input(
            "Contraseña de administrador",
            type="password",
        )

        ingresar = st.form_submit_button(
            "🔐 Ingresar",
            use_container_width=True,
        )

        if ingresar:

            if validar_password(password):

                st.session_state.admin_autenticado = True

                st.success("Acceso autorizado.")

                st.rerun()

            else:

                st.error("Contraseña incorrecta.")


# ============================================================
# EDICION DE PARTIDOS
# ============================================================

def mostrar_edicion_partidos():
    """
    Permite seleccionar y editar partidos existentes.
    Solo debe ejecutarse dentro del panel autenticado.
    """

    st.markdown("### ✏️ Editar partido existente")

    try:
        partidos = asyncio.run(obtener_partidos())

    except Exception:
        st.error("No fue posible consultar los partidos en Turso.")
        return

    if not partidos:
        st.info("Todavía no existen partidos para editar.")
        return

    # Crear opciones identificables por fecha y rival.
    opciones = {
        (
            f"{p['fecha']} | {p['rival']} | "
            f"{p['competicion']} | ID {p['id']}"
        ): p
        for p in partidos
    }

    seleccion = st.selectbox(
        "Seleccionar partido",
        list(opciones.keys()),
        key="seleccionar_partido_edicion",
    )

    partido = opciones[seleccion]

    with st.form(
        f"form_editar_{partido['id']}"
    ):

        col1, col2 = st.columns(2)

        with col1:

            fecha = st.date_input(
                "Fecha",
                value=date.fromisoformat(partido["fecha"]),
            )

            equipos = [
                "SD Aucas",
                "Ecuador Sub-17",
                "Otro",
            ]

            equipo_actual = partido["equipo"]

            if equipo_actual not in equipos:
                equipos.append(equipo_actual)

            equipo = st.selectbox(
                "Equipo",
                equipos,
                index=equipos.index(equipo_actual),
            )

            competicion = st.text_input(
                "Competición",
                value=partido["competicion"],
            )

            rival = st.text_input(
                "Rival",
                value=partido["rival"],
            )

        with col2:

            condiciones = [
                "Titular",
                "Suplente",
                "No jugo",
            ]

            condicion = st.selectbox(
                "Condición",
                condiciones,
                index=condiciones.index(partido["condicion"]),
            )

            minutos = st.number_input(
                "Minutos jugados",
                min_value=0,
                max_value=120,
                value=int(partido["minutos"]),
                step=1,
            )

            goles = st.number_input(
                "Goles",
                min_value=0,
                value=int(partido["goles"]),
                step=1,
            )

            asistencias = st.number_input(
                "Asistencias",
                min_value=0,
                value=int(partido["asistencias"]),
                step=1,
            )

        observaciones = st.text_area(
            "Observaciones",
            value=partido["observaciones"] or "",
        )

        guardar_cambios = st.form_submit_button(
            "💾 Guardar cambios",
            use_container_width=True,
        )

        if guardar_cambios:

            if not competicion.strip() or not rival.strip():

                st.error(
                    "La competición y el rival son obligatorios."
                )

            elif condicion == "No jugo" and minutos > 0:

                st.error(
                    "Un partido marcado como 'No jugo' "
                    "debe tener cero minutos."
                )

            else:

                try:

                    asyncio.run(
                        actualizar_partido(
                            partido_id=int(partido["id"]),
                            fecha=fecha.isoformat(),
                            equipo=equipo,
                            competicion=competicion.strip(),
                            rival=rival.strip(),
                            condicion=condicion,
                            minutos=int(minutos),
                            goles=int(goles),
                            asistencias=int(asistencias),
                            observaciones=observaciones.strip(),
                        )
                    )

                    st.success(
                        "✅ Partido actualizado correctamente en Turso."
                    )

                except Exception:

                    st.error(
                        "No fue posible actualizar el partido."
                    )


# ============================================================
# ELIMINACION SEGURA DE PARTIDOS
# ============================================================

def mostrar_eliminacion_partidos():
    """
    Permite eliminar un partido mediante confirmacion.
    Solo debe ejecutarse en el panel autenticado.
    """

    st.markdown("### 🗑️ Eliminar partido")

    st.warning(
        "Esta operación eliminará permanentemente "
        "el registro seleccionado de Turso."
    )

    try:
        partidos = asyncio.run(obtener_partidos())

    except Exception:
        st.error("No fue posible consultar los partidos.")
        return

    if not partidos:
        st.info("No existen partidos para eliminar.")
        return

    opciones = {
        (
            f"{p['fecha']} | {p['rival']} | "
            f"{p['competicion']} | ID {p['id']}"
        ): p
        for p in partidos
    }

    seleccion = st.selectbox(
        "Seleccionar partido para eliminar",
        list(opciones.keys()),
        key="seleccionar_partido_eliminacion",
    )

    partido = opciones[seleccion]

    st.info(
        f"**Fecha:** {partido['fecha']}\n\n"
        f"**Rival:** {partido['rival']}\n\n"
        f"**Competición:** {partido['competicion']}\n\n"
        f"**Minutos:** {partido['minutos']}"
    )

    confirmar = st.checkbox(
        "Confirmo que deseo eliminar permanentemente "
        "este registro.",
        key=f"confirmar_eliminacion_{partido['id']}",
    )

    if st.button(
        "🗑️ Eliminar partido definitivamente",
        type="primary",
        disabled=not confirmar,
        use_container_width=True,
    ):

        try:

            asyncio.run(
                eliminar_partido(int(partido["id"]))
            )

            st.success(
                "✅ Partido eliminado correctamente."
            )

            st.rerun()

        except Exception:

            st.error(
                "No fue posible eliminar el partido."
            )

def mostrar_panel_admin():
    """
    Panel privado para registrar partidos.
    """

    st.markdown(
        '<div class="section-title">PANEL DE ADMINISTRACIÓN</div>',
        unsafe_allow_html=True,
    )

    st.success("Sesión administrativa iniciada correctamente.")

    st.markdown("### ⚽ Registrar nuevo partido")

    with st.form("form_registrar_partido", clear_on_submit=True):

        col1, col2 = st.columns(2)

        with col1:

            fecha = st.date_input(
                "Fecha del partido",
                value=date.today(),
            )

            equipo = st.selectbox(
                "Equipo",
                [
                    "SD Aucas",
                    "Ecuador Sub-17",
                    "Otro",
                ],
            )

            competicion = st.text_input(
                "Competición",
                placeholder="Ejemplo: LigaPro Sub-19",
            )

            rival = st.text_input(
                "Rival",
                placeholder="Nombre del equipo rival",
            )

        with col2:

            condicion = st.selectbox(
                "Condición",
                [
                    "Titular",
                    "Suplente",
                    "No jugo",
                ],
            )

            minutos = st.number_input(
                "Minutos jugados",
                min_value=0,
                max_value=120,
                value=0,
                step=1,
            )

            goles = st.number_input(
                "Goles",
                min_value=0,
                value=0,
                step=1,
            )

            asistencias = st.number_input(
                "Asistencias",
                min_value=0,
                value=0,
                step=1,
            )

        observaciones = st.text_area(
            "Observaciones",
            placeholder=(
                "Ejemplo: Ingresó en el segundo tiempo, "
                "buen desempeño defensivo."
            ),
        )

        guardar = st.form_submit_button(
            "💾 Guardar partido",
            use_container_width=True,
        )

        if guardar:

            if not competicion.strip() or not rival.strip():

                st.error(
                    "Debes ingresar la competición y el rival."
                )

            elif condicion == "No jugo" and minutos > 0:

                st.error(
                    "Un partido marcado como 'No jugo' "
                    "debe tener 0 minutos."
                )

            else:

                try:

                    asyncio.run(
                        registrar_partido(
                            fecha=fecha.isoformat(),
                            equipo=equipo,
                            competicion=competicion.strip(),
                            rival=rival.strip(),
                            condicion=condicion,
                            minutos=int(minutos),
                            goles=int(goles),
                            asistencias=int(asistencias),
                            observaciones=observaciones.strip(),
                        )
                    )

                    st.success(
                        "✅ Partido registrado correctamente en Turso."
                    )

                except Exception:

                    st.error(
                        "No fue posible guardar el partido. "
                        "Revisa la conexión con Turso."
                    )
    # Edicion de registros existentes
    st.divider()

    mostrar_edicion_partidos()

    st.divider()

    mostrar_eliminacion_partidos()
    
    st.divider()

    if st.button(
        "🚪 Cerrar sesión",
        use_container_width=True,
    ):

        st.session_state.admin_autenticado = False

        st.rerun()


inicializar_sesion()

# ============================================================
# 5. ENCABEZADO DEL JUGADOR
# ============================================================

# ============================================================
# NAVEGACION PRINCIPAL
# ============================================================

with st.sidebar:

    st.markdown("## ⚽ NICOLÁS SOTOMAYOR")

    st.caption("PLAYER PERFORMANCE TRACKER")

    st.divider()

    pagina = st.radio(
        "Navegación",
        [
            "📊 Dashboard público",
            "🔐 Administración",
        ],
    )

    st.divider()

    st.caption("SD AUCAS | ECUADOR SUB-17")

# ============================================================
# CONTROL DE ACCESO A PAGINAS
# ============================================================

if pagina == "🔐 Administración":

    if st.session_state.admin_autenticado:

        mostrar_panel_admin()

    else:

        mostrar_login()

    st.stop()

# ============================================================
# PORTADA DEPORTIVA PREMIUM
# ============================================================

imagen_nico = cargar_imagen_base64("IMG_1886.jpg")

if imagen_nico:

    portada_html = (
        '<div class="hero-premium" style="'
        'display:flex;'
        'align-items:stretch;'
        'justify-content:space-between;'
        'flex-wrap:wrap;'
        'background:linear-gradient(120deg,#1C2541,#0B132B);'
        'border:1px solid #354366;'
        'border-left:6px solid #FCD116;'
        'border-radius:20px;'
        'overflow:hidden;'
        'margin-bottom:30px;'
        '">'
        
        '<div class="hero-content" style="'
        'flex:1 1 350px;'
        'padding:45px 35px;'
        'display:flex;'
        'flex-direction:column;'
        'justify-content:center;'
        '">'
        
        '<div style="'
        'color:#FCD116;'
        'font-size:12px;'
        'font-weight:800;'
        'letter-spacing:3px;'
        'margin-bottom:20px;'
        '">'
        'ECUADOR | PLAYER PERFORMANCE'
        '</div>'
        
        '<div class="hero-player-name" style="'
        'color:#FFFFFF;'
        'font-size:clamp(34px,4vw,58px);'
        'font-weight:900;'
        'line-height:1.05;'
        'margin-bottom:20px;'
        '">'
        'NICOLÁS<br>SOTOMAYOR'
        '</div>'
        
        '<div style="'
        'color:#FCD116;'
        'font-size:18px;'
        'font-weight:800;'
        'margin-bottom:12px;'
        '">'
        'LATERAL DERECHO'
        '</div>'
        
        '<div style="'
        'color:#E0E1DD;'
        'font-size:15px;'
        'margin-bottom:25px;'
        '">'
        'SD AUCAS | SELECCIÓN ECUADOR SUB-17'
        '</div>'
        
        '<div style="'
        'border-top:1px solid #354366;'
        'padding-top:20px;'
        'color:#FFFFFF;'
        'font-size:14px;'
        'line-height:1.7;'
        '">'
        'DEBUT PROFESIONAL A LOS 15 AÑOS<br>'
        'SUDAMERICANO SUB-17 2026<br>'
        'MUNDIAL SUB-17 CATAR 2026'
        '</div>'
        
        '</div>'
        
        '<div class="hero-image" style="'
        'flex:1 1 380px;'
        'min-height:420px;'
        'position:relative;'
        '">'
        
        f'<img src="data:image/jpeg;base64,{imagen_nico}" '
        'style="'
        'width:100%;'
        'height:100%;'
        'min-height:420px;'
        'object-fit:cover;'
        'object-position:center;'
        'display:block;'
        '">'
        
        '</div>'
        
        '</div>'
    )

    st.markdown(
        portada_html,
        unsafe_allow_html=True,
    )

else:

    st.warning(
        "No se encontró la fotografía principal de Nicolás."
    )

# ============================================================
# 5.1. THE JOURNEY - TRAYECTORIA DEPORTIVA
# ============================================================

# Cargar las fotografias desde assets
foto_debut = cargar_imagen_base64("IMG_DEBUT.JPG")
foto_sudamericano = cargar_imagen_base64("IMG_SUDAMERICANO.JPG")
foto_mundial = cargar_imagen_base64("IMG_1887.jpg")


def imagen_journey(imagen, descripcion):
    """
    Genera el bloque visual de cada tarjeta.
    """

    if not imagen:
        return '<div class="journey-photo"></div>'

    descripcion = html.escape(descripcion, quote=True)

    return (
        '<div class="journey-photo">'
        f'<img src="data:image/jpeg;base64,{imagen}" '
        f'alt="{descripcion}" loading="lazy">'
        '</div>'
    )


journey_html = (
    '<div class="journey-heading">'
    '<div class="journey-eyebrow">THE JOURNEY</div>'
    '<div class="journey-title">EL CAMINO DE NICOLÁS</div>'
    '<div class="journey-subtitle">'
    'De su debut profesional a representar al Ecuador '
    'en competiciones internacionales.'
    '</div>'
    '</div>'

    '<div class="journey-grid">'

    # DEBUT PROFESIONAL
    '<div class="journey-card">'
    + imagen_journey(foto_debut, "Nicolás con SD Aucas")
    + '<div class="journey-body">'
    '<div class="journey-year">2025</div>'
    '<div class="journey-card-title">DEBUT PROFESIONAL</div>'
    '<div class="journey-card-text">'
    'Con apenas <span class="journey-highlight">15 años</span>, '
    'Nicolás debutó oficialmente en Primera Categoría '
    'con Sociedad Deportiva Aucas.'
    '<br><br>'
    'LigaPro Serie A<br>'
    '15 de febrero de 2025<br>'
    'Aucas vs. Técnico Universitario'
    '</div></div></div>'

    # SUDAMERICANO
    '<div class="journey-card">'
    + imagen_journey(
        foto_sudamericano,
        "Nicolás con Ecuador en el Sudamericano Sub-17"
    )
    + '<div class="journey-body">'
    '<div class="journey-year">2026</div>'
    '<div class="journey-card-title">SUDAMERICANO SUB-17</div>'
    '<div class="journey-card-text">'
    'Representó a la '
    '<span class="journey-highlight">Selección Ecuador Sub-17</span> '
    'en el campeonato continental.'
    '<br><br>'
    '3 partidos disputados<br>'
    '<span class="journey-highlight">270 minutos registrados</span>'
    '</div></div></div>'

    # MUNDIAL
    '<div class="journey-card">'
    + imagen_journey(foto_mundial, "Nicolás en el Mundial Sub-17")
    + '<div class="journey-body">'
    '<div class="journey-year">2026</div>'
    '<div class="journey-card-title">MUNDIAL SUB-17</div>'
    '<div class="journey-card-text">'
    'Participó en la '
    '<span class="journey-highlight">Copa Mundial de la FIFA Sub-17</span> '
    'disputada en Catar.'
    '<br><br>'
    '2 partidos disputados<br>'
    '<span class="journey-highlight">180 minutos registrados</span>'
    '</div></div></div>'

    '</div>'
)

st.markdown(
    journey_html,
    unsafe_allow_html=True,
)

# ============================================================
# 5.2. RAICES AUQUISTAS - EL ORGULLO DE CHILLOGALLO
# ============================================================

foto_aucas = cargar_imagen_base64("IMG-AUCAS_NICO.JPG")

if foto_aucas:

    aucas_html = (
        '<div class="aucas-story">'

        '<div class="aucas-story-photo">'
        f'<img src="data:image/jpeg;base64,{foto_aucas}" '
        'alt="Camiseta de Sociedad Deportiva Aucas">'
        '</div>'

        '<div class="aucas-story-content">'

        '<div class="aucas-story-eyebrow">'
        'RAÍCES AUQUISTAS | QUITO, ECUADOR'
        '</div>'

        '<div class="aucas-story-title">'
        'DE CHILLOGALLO<br>'
        '<span>PARA EL MUNDO.</span>'
        '</div>'

        '<div class="aucas-story-text">'

        '<p>'
        'Hay historias que comienzan mucho antes '
        'de un debut profesional.'
        '</p>'

        '<p>'
        'La de Nicolás Sotomayor comenzó en '
        '<span class="aucas-story-highlight">Chillogallo, '
        'al sur de Quito</span>, donde desde los '
        '<span class="aucas-story-highlight">8 años</span> '
        'encontró en Sociedad Deportiva Aucas '
        'el lugar para construir sus sueños.'
        '</p>'

        '<p>'
        'Creció entre entrenamientos, sacrificios '
        'y la ilusión de algún día defender en '
        'Primera Categoría los colores del equipo '
        'que lo formó.'
        '</p>'

        '<p>'
        'Ese sueño se hizo realidad el '
        '<span class="aucas-story-highlight">'
        '15 de febrero de 2025</span>, cuando, '
        'con apenas 15 años, debutó oficialmente '
        'con Aucas frente a Técnico Universitario.'
        '</p>'

        '<p>'
        'Después llegaron nuevos desafíos: '
        'vestir la camiseta de Ecuador, disputar '
        'un Sudamericano Sub-17 y representar '
        'al país en una Copa Mundial.'
        '</p>'

        '<p>'
        '<strong>Pero sus raíces permanecen.</strong>'
        '</p>'

        '<p>'
        'Porque antes de representar al Ecuador, '
        'Nicolás aprendió a soñar con los colores '
        'de Aucas.'
        '</p>'

        '</div>'

        '<div class="aucas-story-signature">'
        'CON AUCAS EN EL CORAZÓN. 🔴🟡'
        '</div>'

        '</div>'
        '</div>'
    )

    st.markdown(
        aucas_html,
        unsafe_allow_html=True,
    )

else:

    st.warning(
        "No se encontró la fotografía de Aucas."
    )

# ============================================================
# 6. CARGA DE DATOS
# ============================================================

try:

    df = cargar_datos()

except Exception:

    st.error(
        "No fue posible consultar los partidos en Turso. "
        "Verifica la conexión y las credenciales."
    )

    st.stop()


# ============================================================
# 7. FILTROS DE TEMPORADA Y COMPETICION
# ============================================================

st.markdown(
    '<div class="section-title">TEMPORADA Y COMPETICIONES</div>',
    unsafe_allow_html=True,
)

if not df.empty:

    # Extraer el año desde la fecha del partido.
    # No necesitamos agregar una columna en Turso.

    df["temporada"] = df["fecha"].dt.year

    temporadas = sorted(
        df["temporada"].dropna().astype(int).unique().tolist(),
        reverse=True,
    )

    col_temporada, col_competicion = st.columns(
        2,
        gap="medium",
    )

    with col_temporada:

        temporada_seleccionada = st.selectbox(
            "Seleccionar temporada",
            ["Todas las temporadas"] + temporadas,
        )

    # Aplicar primero el filtro de temporada.

    if temporada_seleccionada == "Todas las temporadas":

        df_temporada = df.copy()

    else:

        df_temporada = df[
            df["temporada"] == temporada_seleccionada
        ].copy()

    # Obtener únicamente las competiciones disponibles
    # para la temporada seleccionada.

    competiciones = sorted(
        df_temporada["competicion"]
        .dropna()
        .unique()
        .tolist()
    )

    with col_competicion:

        competicion_seleccionada = st.selectbox(
            "Seleccionar competición",
            ["Todas las competiciones"] + competiciones,
        )

    # Aplicar el filtro de competición.

    if competicion_seleccionada == "Todas las competiciones":

        df_filtrado = df_temporada.copy()

    else:

        df_filtrado = df_temporada[
            df_temporada["competicion"]
            == competicion_seleccionada
        ].copy()

    # Mostrar el contexto de las estadísticas.

    st.caption(
        f"Partidos encontrados: {len(df_filtrado)}"
    )

else:

    df_filtrado = pd.DataFrame()

    st.info(
        "Todavía no existen partidos registrados. "
        "Las estadísticas aparecerán cuando se ingresen datos."
    )


# ============================================================
# 8. CALCULO DE INDICADORES
# ============================================================

if not df_filtrado.empty:

    # Solo se considera disputado un partido
    # cuando el jugador tuvo participacion.

    partidos_jugados = df_filtrado[
        df_filtrado["minutos"] > 0
    ]

    total_minutos = int(
        partidos_jugados["minutos"].sum()
    )

    total_partidos = len(partidos_jugados)

    promedio_minutos = (
        total_minutos / total_partidos
        if total_partidos > 0
        else 0
    )

    titularidades = len(
        partidos_jugados[
            partidos_jugados["condicion"] == "Titular"
        ]
    )

    porcentaje_titularidad = (
        titularidades / total_partidos * 100
        if total_partidos > 0
        else 0
    )

    total_goles = int(
        partidos_jugados["goles"].sum()
    )

    total_asistencias = int(
        partidos_jugados["asistencias"].sum()
    )

else:

    total_minutos = 0
    total_partidos = 0
    promedio_minutos = 0
    porcentaje_titularidad = 0
    total_goles = 0
    total_asistencias = 0


# ============================================================
# 9. TARJETAS KPI
# ============================================================

st.markdown(
    '<div class="section-title">INDICADORES DE RENDIMIENTO</div>',
    unsafe_allow_html=True,
)

columnas = st.columns(3)

with columnas[0]:
    tarjeta_kpi("Minutos jugados", f"{total_minutos:,}")

with columnas[1]:
    tarjeta_kpi("Partidos disputados", total_partidos)

with columnas[2]:
    tarjeta_kpi("Promedio de minutos", f"{promedio_minutos:.1f}")


columnas = st.columns(3)

with columnas[0]:
    tarjeta_kpi("Titularidades", f"{porcentaje_titularidad:.1f}%")

with columnas[1]:
    tarjeta_kpi("Goles", total_goles)

with columnas[2]:
    tarjeta_kpi("Asistencias", total_asistencias)

# ============================================================
# 9.1. EVOLUCION POR TEMPORADA
# ============================================================

st.markdown(
    '<div class="section-title">EVOLUCIÓN POR TEMPORADA</div>',
    unsafe_allow_html=True,
)

if not df.empty:

    # Utilizamos todos los registros para comparar temporadas,
    # independientemente de los filtros seleccionados.

    df_anual = df.copy()

    df_anual["temporada"] = df_anual["fecha"].dt.year

    resumen_anual = (
        df_anual[df_anual["minutos"] > 0]
        .groupby("temporada", as_index=False)
        .agg(
            minutos=("minutos", "sum"),
            partidos=("id", "count"),
        )
        .sort_values("temporada")
    )

    if not resumen_anual.empty:

        figura_temporadas = go.Figure()

        # Barras de minutos acumulados

        figura_temporadas.add_trace(
            go.Bar(
                x=resumen_anual["temporada"].astype(str),
                y=resumen_anual["minutos"],
                name="Minutos jugados",
                marker_color=AMARILLO,
                yaxis="y",
                hovertemplate=(
                    "Temporada: %{x}<br>"
                    "Minutos: %{y}<extra></extra>"
                ),
            )
        )

        # Linea de partidos disputados

        figura_temporadas.add_trace(
            go.Scatter(
                x=resumen_anual["temporada"].astype(str),
                y=resumen_anual["partidos"],
                name="Partidos disputados",
                mode="lines+markers",
                line=dict(
                    color=ROJO,
                    width=3,
                ),
                marker=dict(
                    size=10,
                ),
                yaxis="y2",
                hovertemplate=(
                    "Temporada: %{x}<br>"
                    "Partidos: %{y}<extra></extra>"
                ),
            )
        )

        figura_temporadas.update_layout(
            height=420,
            xaxis=dict(
                title="Temporada",
                type="category",
                gridcolor="#354366",
            ),
            yaxis=dict(
                title="Minutos jugados",
                gridcolor="#354366",
                rangemode="tozero",
            ),
            yaxis2=dict(
                title="Partidos disputados",
                overlaying="y",
                side="right",
                showgrid=False,
                rangemode="tozero",
                tickmode="linear",
                tick0=0,
                dtick=1,
                tickformat="d",
            ),
            bargap=0.45,
        )

        configurar_grafico(figura_temporadas)

        st.plotly_chart(
            figura_temporadas,
            width="stretch",
            config={"displayModeBar": False},
        )

else:

    st.info(
        "La comparación entre temporadas aparecerá "
        "cuando existan partidos registrados."
    )

# ============================================================
# 10. GRAFICOS DE RENDIMIENTO
# ============================================================

st.markdown(
    '<div class="section-title">ANÁLISIS DE RENDIMIENTO</div>',
    unsafe_allow_html=True,
)


if not df_filtrado.empty:

    columna_izquierda, columna_derecha = st.columns(
        [1.6, 1],
        gap="large",
    )

    # --------------------------------------------------------
    # GRAFICO 1: EVOLUCION DE MINUTOS
    # --------------------------------------------------------

    with columna_izquierda:

        st.subheader("Evolución de minutos")

        evolucion = df_filtrado.sort_values(
            ["fecha", "id"]
        ).copy()

        evolucion["partido"] = [
            f"P{i + 1}"
            for i in range(len(evolucion))
        ]

        evolucion["tendencia"] = (
            evolucion["minutos"]
            .rolling(
                window=3,
                min_periods=1,
            )
            .mean()
        )

        figura_minutos = go.Figure()

        figura_minutos.add_trace(
            go.Bar(
                x=evolucion["partido"],
                y=evolucion["minutos"],
                name="Minutos",
                marker_color=AMARILLO,
                customdata=evolucion[
                    ["rival", "competicion"]
                ].fillna("").to_numpy(),
                hovertemplate=(
                    "<b>%{customdata[0]}</b><br>"
                    "Competición: %{customdata[1]}<br>"
                    "Minutos: %{y}<extra></extra>"
                ),
            )
        )

        figura_minutos.add_trace(
            go.Scatter(
                x=evolucion["partido"],
                y=evolucion["tendencia"],
                mode="lines+markers",
                name="Tendencia",
                line=dict(
                    color=ROJO,
                    width=3,
                ),
                marker=dict(
                    size=6,
                ),
            )
        )

        figura_minutos.update_layout(
            xaxis_title="Partidos",
            yaxis_title="Minutos jugados",
            yaxis=dict(
                range=[0, 125],
                gridcolor="#354366",
            ),
            xaxis=dict(
                gridcolor="#354366",
                type="category",
            ),
            height=400,
        )

        configurar_grafico(figura_minutos)

        st.plotly_chart(
            figura_minutos,
            width="stretch",
            config={"displayModeBar": False},
        )

    # --------------------------------------------------------
    # GRAFICO 2: DISTRIBUCION POR COMPETICION
    # --------------------------------------------------------

    with columna_derecha:

        st.subheader("Minutos por competición")

        distribucion = (
            df_filtrado
            .groupby("competicion", as_index=False)["minutos"]
            .sum()
        )

        distribucion = distribucion[
            distribucion["minutos"] > 0
        ]

        if not distribucion.empty:

            figura_dona = go.Figure(
                data=[
                    go.Pie(
                        labels=distribucion["competicion"],
                        values=distribucion["minutos"],
                        hole=0.65,
                        marker=dict(
                            colors=[
                                AMARILLO,
                                ROJO,
                                "#3A86FF",
                                "#00B894",
                                "#9B5DE5",
                                "#FF8C42",
                            ]
                        ),
                        textinfo="percent",
                        hovertemplate=(
                            "%{label}<br>"
                            "%{value} minutos<br>"
                            "%{percent}<extra></extra>"
                        ),
                    )
                ]
            )

            figura_dona.update_layout(
                height=400,
                showlegend=True,
            )

            configurar_grafico(figura_dona)

            st.plotly_chart(
                figura_dona,
                width="stretch",
                config={"displayModeBar": False},
            )

        else:

            st.info(
                "Todavía no hay minutos registrados "
                "para mostrar la distribución."
            )

else:

    st.info(
        "Los gráficos se habilitarán cuando existan "
        "partidos registrados."
    )


# ============================================================
# 11. HISTORIAL DE PARTIDOS
# ============================================================

st.markdown(
    '<div class="section-title">HISTORIAL DE PARTIDOS</div>',
    unsafe_allow_html=True,
)


if not df_filtrado.empty:

    equipos = sorted(
        df_filtrado["equipo"].dropna().unique().tolist()
    )

    equipo_seleccionado = st.selectbox(
        "Filtrar por equipo",
        ["Todos los equipos"] + equipos,
    )

    historial = df_filtrado.copy()

    if equipo_seleccionado != "Todos los equipos":

        historial = historial[
            historial["equipo"] == equipo_seleccionado
        ]

    historial = historial.sort_values(
        ["fecha", "id"],
        ascending=[False, False],
    )

    columnas_historial = [
        "fecha",
        "equipo",
        "competicion",
        "rival",
        "condicion",
        "minutos",
        "goles",
        "asistencias",
        "observaciones",
    ]

    historial = historial[columnas_historial].copy()

    historial["fecha"] = historial["fecha"].dt.strftime(
        "%d/%m/%Y"
    )

    historial = historial.rename(
        columns={
            "fecha": "Fecha",
            "equipo": "Equipo",
            "competicion": "Competición",
            "rival": "Rival",
            "condicion": "Condición",
            "minutos": "Minutos",
            "goles": "Goles",
            "asistencias": "Asistencias",
            "observaciones": "Observaciones",
        }
    )

    st.dataframe(
        historial,
        width="stretch",
        hide_index=True,
        height=400,
    )

    st.caption(
        f"Registros mostrados: {len(historial)}"
    )

else:

    st.info(
        "No existen partidos para mostrar en el historial."
    )

# ============================================================
# 11.1. PARTNER WITH NICO - PERFIL COMERCIAL
# ============================================================

partner_html = (
    '<section class="partner-section">'

    # Encabezado
    '<div class="partner-eyebrow">'
    'BRAND PARTNERSHIPS | ECUADOR'
    '</div>'

    '<div class="partner-title">'
    'PARTNER <span>WITH NICO</span>'
    '</div>'

    '<div style="'
    'color:#FFFFFF;'
    'font-size:clamp(17px,2.5vw,23px);'
    'font-weight:800;'
    'line-height:1.4;'
    'margin-bottom:25px;'
    '">'
    'TALENTO ECUATORIANO.<br>'
    'IDENTIDAD AUTÉNTICA.<br>'
    '<span style="color:#FCD116;">'
    'PROYECCIÓN INTERNACIONAL.'
    '</span>'
    '</div>'

    # Presentacion comercial
    '<div class="partner-description">'

    '<p>'
    'Nicolás Sotomayor representa una nueva generación '
    'del fútbol ecuatoriano. Su historia nace en '
    '<strong>Chillogallo, al sur de Quito</strong>, '
    'se construye desde los 8 años en '
    '<strong>Sociedad Deportiva Aucas</strong> '
    'y alcanza escenarios internacionales con '
    'la Selección Ecuador Sub-17.'
    '</p>'

    '<p>'
    'Su trayectoria reúne identidad, perseverancia '
    'y proyección deportiva, ofreciendo oportunidades '
    'para desarrollar colaboraciones auténticas '
    'con marcas comprometidas con el deporte, '
    'la juventud y el talento ecuatoriano.'
    '</p>'

    '</div>'

    # Oportunidades de colaboracion
    '<div class="partner-opportunities">'
    '<span class="partner-tag">Embajador de marca</span>'
    '<span class="partner-tag">Campañas deportivas</span>'
    '<span class="partner-tag">Contenido digital</span>'
    '<span class="partner-tag">Activaciones</span>'
    '<span class="partner-tag">Fútbol formativo</span>'
    '</div>'

    # Agencia
    '<div class="partner-agency">'

    '<div class="partner-agency-title">'
    'REPRESENTACIÓN PROFESIONAL'
    '</div>'

    '<div class="partner-agency-name">'
    'SPORT CAPITAL'
    '</div>'

    '<div style="'
    'color:#E0E1DD;'
    'font-size:14px;'
    'margin-bottom:25px;'
    '">'
    'Las propuestas de colaboración pueden canalizarse '
    'a través de la agencia de representación.'
    '</div>'

    # Botones oficiales
    '<div class="partner-buttons">'

    '<a class="partner-button partner-button-primary" '
    'href="https://sportcapital.ec/contacto/" '
    'target="_blank" rel="noopener noreferrer">'
    '🤝 PROPUESTAS COMERCIALES'
    '</a>'

    '<a class="partner-button partner-button-secondary" '
    'href="https://sportcapital.ec/nicolas-sotomayor/" '
    'target="_blank" rel="noopener noreferrer">'
    '⚽ PERFIL PROFESIONAL'
    '</a>'

    '<a class="partner-button partner-button-outline" '
    'href="https://sportcapital.ec/" '
    'target="_blank" rel="noopener noreferrer">'
    '🌐 CONOCER LA AGENCIA'
    '</a>'

    '</div>'

    '</div>'
    '</section>'
)

st.markdown(
    partner_html,
    unsafe_allow_html=True,
)

# ============================================================
# 12. PIE DE PAGINA
# ============================================================

footer_html = (
    '<div class="footer">'
    '<div style="font-weight:800; color:#FFFFFF; '
    'letter-spacing:1px; margin-bottom:12px;">'
    'NICOLÁS SOTOMAYOR | PLAYER PERFORMANCE'
    '</div>'
    '<div style="color:#FCD116; font-weight:700; '
    'margin-bottom:8px;">'
    'SD AUCAS • ECUADOR SUB-17'
    '</div>'
    '<div style="color:#E0E1DD; font-size:12px;">'
    'Plataforma de seguimiento deportivo individual'
    '</div>'
    '</div>'
)

st.markdown(
    footer_html,
    unsafe_allow_html=True,
)