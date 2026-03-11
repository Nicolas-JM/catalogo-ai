import streamlit as st

# ==========================================
# 1. TU BASE DE DATOS (VERSIÓN EXTENDIDA)
# ==========================================
catalogo_ia = {
    "asistentes_multiuso": {
        "Gemini (Tu versión Pro)": "✅ Fuerte: Tienes la ventana de contexto extendida y razonamiento avanzado para código/SQL.\n❌ Contra: A veces me pongo muy 'hablador' al explicar código; pide que sea directo.",
        "ChatGPT": "✅ Fuerte (Gratis): Acceso al modelo 4o-mini rapidísimo para el día a día.\n❌ Contra: Te limita severamente la cantidad de mensajes si usas el modelo avanzado.",
        "Claude": "✅ Fuerte (Gratis): Es el mejor leyendo documentos largos y analizando la lógica del código fuente.\n❌ Contra: Su límite de uso gratuito es el más agresivo de todos."
    },
    "programacion_y_backend": {
        "Phind": "✅ Fuerte (Gratis): Buscador enfocado 100% en desarrolladores para solucionar errores de configuración o servidores.\n❌ Contra: El modelo 'Pro' tiene límite estricto de búsquedas.",
        "Blackbox AI": "✅ Fuerte (Gratis): Excelente para extraer código de videos de YouTube o imágenes.\n❌ Contra: Su interfaz web a veces tiene publicidad.",
        "Codeium": "✅ Fuerte (Gratis): La mejor alternativa gratis a GitHub Copilot para autocompletado en el IDE.\n❌ Contra: A veces falla en lenguajes menos comunes.",
        "Cursor": "✅ Fuerte (Gratis): El mejor editor de código nativo con IA; chateas con tu código.\n❌ Contra: Solo 14 días de versión Pro."
    },
    "datos_y_bi": {
        "Vanna AI": "✅ Fuerte (Gratis): Te permite chatear directamente con tu base de datos para generar consultas SQL.\n❌ Contra: Configurar la conexión inicial requiere maña técnica.",
        "Julius AI": "✅ Fuerte (Gratis): Le subes un Excel o CSV y te arma los gráficos y el análisis estadístico solo.\n❌ Contra: Solo tienes 15 mensajes gratuitos al mes.",
        "Chat2DB": "✅ Fuerte (Gratis): Un gestor de bases de datos que te ayuda a armar queries SQL complicadas.\n❌ Contra: Funciones pro piden pasar por caja."
    },
    "lectura_y_estudio": {
        "ChatPDF": "✅ Fuerte (Gratis): Le subes un libro entero en PDF y le haces preguntas directas al texto.\n❌ Contra: Solo puedes subir 2 PDFs al día (máx 120 págs).",
        "NotebookLM": "✅ Fuerte (Gratis): Herramienta de Google para estudiar. Te crea hasta un 'podcast' automático debatiendo tus temas.\n❌ Contra: Puede equivocarse con la pronunciación de términos técnicos en español.",
        "Monica": "✅ Fuerte (Gratis): Extensión de navegador que te resume o traduce artículos enteros al instante.\n❌ Contra: Límite diario de consultas al modelo inteligente."
    },
    "idiomas_y_oratoria": {
        "DeepL Write": "✅ Fuerte (Gratis): Te corrige la gramática y mejora tu vocabulario en inglés al instante.\n❌ Contra: Límite de caracteres por envío en su versión web.",
        "Elsa Speak": "✅ Fuerte (Gratis): Coach de pronunciación en inglés con feedback exacto por sílabas.\n❌ Contra: Bloquea lecciones avanzadas.",
        "Yoodli": "✅ Fuerte (Gratis): Analiza tus videos y te dice cuántas muletillas usas y evalúa tu contacto visual.\n❌ Contra: Tope de minutos de video procesables al mes."
    },
    "deportes_y_habitos": {
        "SwingVision": "✅ Fuerte (Gratis): Analiza tu técnica de tenis, velocidad de la pelota y arma resúmenes del partido.\n❌ Contra: Necesitas dispositivo Apple y solo te deja analizar 2 horas al mes.",
        "Reclaim.ai": "✅ Fuerte (Gratis): Sincroniza tu calendario y le hace hueco automático a clases, tenis y estudio.\n❌ Contra: Versión gratis es solo para una persona y limita hábitos."
    },
    "emprendimiento": {
        "VenturusAI": "✅ Fuerte (Gratis): Analiza tu idea de negocio, hace FODA instantáneo y sugiere monetización.\n❌ Contra: Los reportes gratuitos no profundizan en costos exactos.",
        "Namelix": "✅ Fuerte (Gratis): Genera nombres de marca potentes y creativos verificando dominio.\n❌ Contra: Los logos de muestra son todos de pago."
    },
    "finanzas": {
        "FinChat.io": "✅ Fuerte (Gratis): Buscador de datos financieros y análisis de empresas.\n❌ Contra: Limita los años de historial financiero hacia atrás.",
        "TradingView": "✅ Fuerte (Gratis): Plataforma de gráficos con indicadores de IA para tendencias en bolsa/cripto.\n❌ Contra: Publicidad y límite de 2 indicadores por gráfico.",
        "Cleo": "✅ Fuerte (Gratis): IA que se conecta a tus gastos y te 'rostea' (regaña con humor) si te sales del presupuesto.\n❌ Contra: La conexión con bancos latinoamericanos a veces es inestable."
    }
}

# ==========================================
# 2. INTERFAZ VISUAL (LÓGICA DE STREAMLIT)
# ==========================================

st.set_page_config(page_title="Mi Catálogo IA", page_icon="🤖", layout="centered")

st.title("🤖 Tu Catálogo Personal de IA")
st.markdown("Encuentra la herramienta ideal sin perder tiempo en planes de pago engañosos. Hecho a tu medida.")
st.divider() 

st.sidebar.header("🔍 Búsqueda")

opciones_menu = [cat.replace('_', ' ').title() for cat in catalogo_ia.keys()]

seleccion_usuario = st.sidebar.selectbox("Selecciona una categoría:", opciones_menu)

if seleccion_usuario:
    categoria_clave = seleccion_usuario.lower().replace(' ', '_')
    
    st.subheader(f"Herramientas para: {seleccion_usuario}")
    
    for ia, descripcion in catalogo_ia[categoria_clave].items():
        with st.expander(f"⭐ {ia}", expanded=True):
            st.write(descripcion)

st.sidebar.divider()
st.sidebar.caption("Desarrollado para optimizar tu flujo de trabajo y presupuesto.")