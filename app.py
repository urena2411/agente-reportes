import streamlit as st
import pandas as pd
import plotly.express as px
from sheets import get_sheet_data
from claude_agent import generar_reporte

st.set_page_config(
    page_title="Agente de Reportes de Marketing IA",
    page_icon="📊",
    layout="wide"
)

# ── HEADER PORTAFOLIO ──────────────────────────────────────────────
st.markdown("""
<div style='background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
     padding: 2rem 2rem 1.5rem; border-radius: 12px; margin-bottom: 1.5rem;'>
    <h1 style='color: white; margin:0; font-size: 2rem;'>📊 Agente de Reportes de Marketing</h1>
    <p style='color: #a0aec0; margin: 0.5rem 0 0;'>
        Conectado en tiempo real a Google Sheets · Análisis automático con Inteligencia Artificial
    </p>
    <div style='margin-top: 1rem; display: flex; gap: 8px; flex-wrap: wrap;'>
        <span style='background:#378ADD33; color:#93C5FD; padding:3px 10px;
              border-radius:20px; font-size:12px;'>🤖 Construido 100% con IA</span>
        <span style='background:#1D9E7533; color:#6EE7B7; padding:3px 10px;
              border-radius:20px; font-size:12px;'>📡 Google Sheets API</span>
        <span style='background:#7F77DD33; color:#C4B5FD; padding:3px 10px;
              border-radius:20px; font-size:12px;'>🐍 Python + Streamlit</span>
        <span style='background:#D85A3033; color:#FCA5A5; padding:3px 10px;
              border-radius:20px; font-size:12px;'>⚡ Claude API (Anthropic)</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ── SOBRE ESTE PROYECTO ────────────────────────────────────────────
with st.expander("💡 ¿Qué hace este proyecto y para qué sirve?", expanded=False):
    st.markdown("""
    ### ¿Qué es este agente?
    Este es un **agente de automatización de reportes** construido íntegramente con herramientas de IA.
    Se conecta a una hoja de Google Sheets en tiempo real, procesa los datos automáticamente
    y genera un reporte ejecutivo de marketing usando Inteligencia Artificial.

    ### ¿Para qué sirve en el mundo real?
    - **Agencias de marketing** que necesitan reportes automáticos para sus clientes
    - **Equipos de marketing** que pierden horas cada semana armando reportes manualmente
    - **Freelancers** que quieren ofrecer servicios de automatización de alto valor
    - **Empresas** que necesitan tomar decisiones rápidas basadas en datos actualizados

    ### ¿Qué problema resuelve?
    Un analista tarda entre **2 y 4 horas** en armar un reporte de marketing manualmente.
    Este agente lo hace en **segundos**, con datos siempre actualizados directamente desde la fuente.

    ### Stack tecnológico
    | Herramienta | Rol |
    |---|---|
    | Google Sheets | Fuente de datos en tiempo real |
    | Python + pandas | Procesamiento y análisis de datos |
    | Claude API (Anthropic) | Generación de insights con IA |
    | Streamlit | Interfaz web interactiva |
    | Plotly | Visualizaciones y gráficos |

    ### Construido 100% con IA
    Este proyecto fue diseñado, arquitecturado y construido usando Claude como asistente principal,
    demostrando cómo la IA puede acelerar el desarrollo de soluciones reales de automatización.
    """)

st.divider()

# ── CARGAR DATOS ───────────────────────────────────────────────────
NOMBRE_HOJA = "Métricas Marketing" # -NOMBRE QUE SE CAMBIA SI LA TABLA SE LLAMA DISTINTO
##################################

with st.spinner("Conectando con Google Sheets..."):
    try:
        df = get_sheet_data(NOMBRE_HOJA)
        st.success(f"✅ {len(df)} registros cargados en tiempo real desde Google Sheets")
    except Exception as e:
        st.error(f"❌ Error al cargar datos: {e}")
        st.stop()

# ── MÉTRICAS RÁPIDAS ───────────────────────────────────────────────
st.subheader("⚡ Métricas Generales")
col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Campañas", len(df))
col2.metric("Gasto Total", f"${df['Gasto (USD)'].sum():,} USD")
col3.metric("Conversiones", f"{df['Conversiones'].sum():,}")
mejor_roas_val = df['ROAS'].max()
mejor_roas_camp = df.loc[df['ROAS'].idxmax(), 'Campaña']
mejor_ctr_val = df['CTR%'].max()
mejor_ctr_camp = df.loc[df['CTR%'].idxmax(), 'Campaña']
col4.metric("Mejor Retorno sobre Inversión (ROAS)", f"{mejor_roas_val}", f"📌 {mejor_roas_camp}")
col5.metric("Mejor Tasa de Clics (CTR)", f"{mejor_ctr_val:.2%}", f"📌 {mejor_ctr_camp}")
st.divider()


# ── ANÁLISIS EXPLORATORIO ──────────────────────────────────────────
with st.expander("🔍 Explorar y entender esta tabla — ¿Qué significa cada columna?", expanded=False):
    st.markdown("""
    ### Glosario de columnas
    | Columna | Qué significa | Para qué sirve |
    |---|---|---|
    | **Campaña** | Nombre del canal o campaña publicitaria | Identificar de dónde vienen los resultados |
    | **Impresiones** | Cuántas veces se mostró el anuncio | Medir el alcance total |
    | **Clics** | Cuántas personas hicieron clic | Medir el interés generado |
    | **Conversiones** | Cuántas personas completaron una acción (compra, registro) | Medir el resultado real del negocio |
    | **Gasto (USD)** | Cuánto dinero se invirtió | Controlar el presupuesto |
    | **CTR% (Tasa de Clics)** | Porcentaje de personas que hicieron clic del total que vieron el anuncio | Medir qué tan relevante es el anuncio |
    | **ROAS (Retorno sobre Inversión)** | Por cada dólar gastado, cuántos dólares se generaron | Medir la rentabilidad de cada campaña |
    | **Mes** | Período del dato | Analizar tendencias en el tiempo |
    | **Canal** | Tipo de plataforma (Social, Search, Email, Video) | Comparar rendimiento por tipo de medio |
    | **Audiencia** | Tipo de cliente (B2C = consumidor final, B2B = empresas) | Segmentar el análisis por tipo de negocio |
    """)

    st.markdown("### Estadísticas generales de la tabla")
    st.dataframe(df.describe().round(2), use_container_width=True)

    st.markdown("### Distribución por canal")
    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("**Registros por canal:**")
        st.dataframe(df['Canal'].value_counts().reset_index().rename(
            columns={'index': 'Canal', 'Canal': 'Registros'}
        ), use_container_width=True)
    with col_b:
        st.markdown("**Gasto promedio por canal:**")
        st.dataframe(df.groupby('Canal')['Gasto (USD)'].mean().round(2).reset_index().rename(
            columns={'Gasto (USD)': 'Gasto Promedio (USD)'}
        ), use_container_width=True)


# ── GRÁFICOS DINÁMICOS ─────────────────────────────────────────────
st.subheader("📈 Visualizaciones")

# Detectar columnas numéricas y de texto automáticamente
cols_numericas = df.select_dtypes(include='number').columns.tolist()
cols_texto = df.select_dtypes(exclude='number').columns.tolist()

col_x = st.selectbox("Eje X (categoría):", cols_texto, index=0)
col_y = st.selectbox("Eje Y (valor numérico):", cols_numericas, index=0)
tipo_grafico = st.radio("Tipo de gráfico:", ["Barras", "Líneas", "Dispersión", "Torta"], horizontal=True)

if tipo_grafico == "Barras":
    fig = px.bar(df.groupby(col_x)[col_y].mean().reset_index().sort_values(col_y, ascending=False),
                 x=col_x, y=col_y, color=col_y, color_continuous_scale='blues',
                 title=f'{col_y} promedio por {col_x}')
elif tipo_grafico == "Líneas":
    fig = px.line(df.groupby(col_x)[col_y].sum().reset_index(),
                  x=col_x, y=col_y, markers=True,
                  title=f'{col_y} total por {col_x}')
elif tipo_grafico == "Dispersión":
    col_y2 = st.selectbox("Segunda variable Y:", [c for c in cols_numericas if c != col_y], index=0)
    fig = px.scatter(df, x=col_y, y=col_y2, hover_name=col_x,
                     title=f'{col_y} vs {col_y2}')
else:
    fig = px.pie(df.groupby(col_x)[col_y].sum().reset_index(),
                 values=col_y, names=col_x,
                 title=f'Distribución de {col_y} por {col_x}')

st.plotly_chart(fig, use_container_width=True)


# ── TABLA DE DATOS ─────────────────────────────────────────────────
st.subheader("📋 Datos Completos")
if 'Canal' in df.columns:
    canal_filtro = st.multiselect(
        "Filtrar por canal:",
        options=df['Canal'].unique(),
        default=df['Canal'].unique()
    )
    df_filtrado = df[df['Canal'].isin(canal_filtro)]
else:
    df_filtrado = df

st.dataframe(df_filtrado, use_container_width=True)

st.divider()


# ── ANÁLISIS INTERACTIVO ───────────────────────────────────────────
st.subheader("🎛️ Análisis Interactivo")

if len(cols_texto) >= 2 and len(cols_numericas) >= 1:
    col_grupo = st.selectbox("Agrupar por:", cols_texto, key="grupo")
    col_valor = st.selectbox("Valor a analizar:", cols_numericas, key="valor")
    col_comparar = st.selectbox("Comparar por:", [c for c in cols_texto if c != col_grupo], key="comparar")

    df_pivot = df.groupby([col_grupo, col_comparar])[col_valor].sum().reset_index()
    fig_inter = px.bar(
        df_pivot, x=col_grupo, y=col_valor, color=col_comparar,
        barmode='group',
        title=f'{col_valor} por {col_grupo} comparado por {col_comparar}'
    )
    st.plotly_chart(fig_inter, use_container_width=True)

    # Tabla dinámica
    st.markdown("**Tabla dinámica:**")
    pivot = df.pivot_table(
        values=col_valor,
        index=col_grupo,
        columns=col_comparar,
        aggfunc='sum',
        fill_value=0
    ).round(2)
    st.dataframe(pivot, use_container_width=True)


# ── GENERAR REPORTE ────────────────────────────────────────────────
st.subheader("🤖 Generar Reporte con IA")
st.markdown("El agente analiza todos los datos y genera un reporte ejecutivo automáticamente.")

if st.button("⚡ Generar Reporte Ahora", type="primary", use_container_width=True):
    with st.spinner("🤖 Analizando datos con IA..."):
        reporte = generar_reporte(df)
    st.markdown(reporte)
    st.download_button(
        label="📥 Descargar Reporte",
        data=reporte,
        file_name="reporte_marketing.md",
        mime="text/markdown"
    )

st.divider()

# ── FOOTER ─────────────────────────────────────────────────────────
st.markdown("""
<div style='text-align:center; color: #666; font-size: 12px; padding: 1rem 0;'>
    Construido con 🤖 Claude (Anthropic) · Python · Streamlit · Google Sheets API<br>
    <strong>Proyecto de portafolio — Automatización con IA</strong>
</div>
""", unsafe_allow_html=True)