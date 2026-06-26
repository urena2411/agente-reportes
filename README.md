# 📊 Agente de Reportes de Marketing con IA

## ¿Qué es este proyecto?
Un agente de automatización que se conecta a Google Sheets en tiempo real,
procesa datos de campañas de marketing y genera reportes ejecutivos
usando Inteligencia Artificial (Claude de Anthropic).

## ¿Para qué sirve?
Un analista tarda entre 2 y 4 horas en armar un reporte de marketing manualmente.
Este agente lo hace en segundos, con datos siempre actualizados directamente desde la fuente.

**Casos de uso reales:**
- Agencias de marketing que reportan resultados a clientes semanalmente
- Equipos internos que necesitan visibilidad de campañas en tiempo real
- Freelancers que ofrecen servicios de automatización de reportes
  
🚀 Ver app en vivo: https://agente-reportes-drsp4lyxpbo6jpzvyclekq.streamlit.app/

## Stack tecnológico
| Herramienta | Versión | Rol |
|---|---|---|
| Python | 3.12+ | Lenguaje principal |
| Streamlit | Latest | Interfaz web |
| Claude API (Anthropic) | claude-sonnet-4 | Generación de reportes con IA |
| Google Sheets API | v4 | Fuente de datos en tiempo real |
| gspread | Latest | Conector Python → Google Sheets |
| pandas | Latest | Procesamiento de datos |
| plotly | Latest | Visualizaciones interactivas |

## Estructura del proyecto
agente-reportes/
├── app.py               # Interfaz principal Streamlit
├── sheets.py            # Conexión Google Sheets
├── claude_agent.py      # Lógica de reportes con IA
├── .env                 # API keys (no subir a GitHub)
├── requirements.txt     # Dependencias
└── README.md            # Este archivo
