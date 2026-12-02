# 🇧🇷 ANHANGA Environmental Signal — Brasil

[![Streamlit App](https://img.shields.io/badge/Streamlit-Live_App-FF4B4B?logo=streamlit&logoColor=white)](https://anhanga-environmental-signal.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Version](https://img.shields.io/badge/Versión-V1.6-2ea44f)](#)
[![License: Academic](https://img.shields.io/badge/Licencia-Académica-blue.svg)]()
[![Status](https://img.shields.io/badge/Estado-Activo-brightgreen)]()

🌐 **Idiomas:** [English](README.md) | [Português](README.pt-BR.md) | Español — la interfaz del app está disponible en 10 idiomas (PT, EN, ES, IT, FR, DE, ZH, AR, EL, AF).

**Enrutador de Inteligencia Ambiental — Brasil**
Señales oficiales, observación satelital y cobertura periodística de eventos climáticos en Brasil.
**Autor:** Amauri Almeida de Souza Junior · Actualizado en nov. de 2026

🔗 **App en vivo:** https://anhanga-environmental-signal.streamlit.app/
🔗 **También accesible desde el portafolio:** el botón amarillo *ROTEADOR 🇧🇷 / SEÑALES 🇧🇷* en la tarjeta del Environmental Signal Router desliza hasta este app, como un carrusel.

---

## ❓ Qué es

ANHANGA es un app Streamlit independiente, inspirado en el lenguaje visual y el concepto modular del [Environmental Signal Router](https://environmental-dashboard-portfolio.streamlit.app/signal-router), ahora enfocado en **Brasil y Sudamérica**. Su regla es **la procedencia de los datos primero**: cada capa indica si es un aviso oficial, una observación instrumental o una noticia.

> **Importante:** los resultados de noticias no son confirmación oficial de eventos. El mapa muestra regiones de referencia, no incidentes activos. El app no detecta tornados ni supercélulas y **no** es un servicio de alerta de emergencia. En emergencias, siga a INMET, CEMADEN y Defensa Civil.

---

## 🧭 Páginas

| Página | Qué muestra |
|---|---|
| **Overview** | Cuatro indicadores (regiones de referencia, eventos en el cuaderno, avisos de INMET, fuentes oficiales), globo 3D de Brasil con las seis regiones de referencia, estado oficial, gráficos de menciones en prensa y tarjetas de regiones |
| **Event Radar** | Mapa de seis regiones de referencia: Amazonia, Pantanal, Centro-Oeste, Sudeste, Sur y Nordeste, cada una con su foco de riesgo |
| **Caderno de Eventos** | Eventos públicos registrados por el autor (título, tipo, ciudad, estado, fecha, resumen, fuente y enlace de video) |
| **Brazil News** | Noticias recientes vía GDELT, por categoría (lluvias e inundaciones, quemas y humo, sequía y calor, tormentas), siempre rotuladas como *medios* |
| **Satellite Desk** | Tres módulos: animación GOES-19, focos activos de NASA FIRMS e imágenes globales NASA Worldview/GIBS |
| **Administração** | Área protegida (Supabase Auth) para registrar eventos, noticias y enlaces de video |
| **Sources & Method** | Capas de datos, configuración de Supabase y limitaciones |

### 🛰️ Satellite Desk

- **GOES-19 · Atmósfera:** animación NOAA/NESDIS sobre Sudamérica (sector norte o sur), con GeoColor, infrarrojo (Banda 13), vapor de agua (Banda 08) y visible (Banda 02), en ventanas de 2 o 4 horas.
- **NASA FIRMS · Focos activos:** detecciones térmicas sobre Brasil. Requiere una `FIRMS_MAP_KEY` gratuita en los secrets. Las detecciones son anomalías térmicas, **no** perímetros de incendio ni confirmación automática.
- **NASA Worldview · Global:** capas NASA GIBS (VIIRS Suomi-NPP, NOAA-20, NOAA-21, MODIS Terra en color real y aerosoles) para cualquier fecha. Los productos diarios pueden no estar disponibles para la fecha más reciente.

---

## 📡 Fuentes de datos

| Fuente | Uso | Tipo |
|---|---|---|
| [INMET · Avisos](https://alertas2.inmet.gov.br/) | Avisos meteorológicos oficiales (feed público, cuando está disponible) | Oficial |
| [CEMADEN](https://www.gov.br/cemaden/pt-br/assuntos/mapa-interativo) | Pluviómetros, radar y riesgo de desastres | Oficial |
| [ANA · HidroWeb](https://www.snirh.gov.br/hidroweb/) | Datos hidrológicos y estaciones | Oficial |
| [INPE · Queimadas](https://data.inpe.br/queimadas/dados-abertos/) | Focos de calor e incendios forestales | Observación |
| [INPE · TerraBrasilis](https://terrabrasilis.dpi.inpe.br/) | Deforestación y uso del suelo | Observación |
| [INPE/CPTEC · DSAT](https://www.cptec.inpe.br/dsat/) | Productos meteorológicos por satélite | Observación |
| [NOAA GOES-19](https://www.goes.noaa.gov/) | Animaciones de la atmósfera | Observación |
| [NASA FIRMS](https://firms.modaps.eosdis.nasa.gov/) | Focos activos | Observación |
| [NASA GIBS / Worldview](https://worldview.earthdata.nasa.gov/) | Imágenes globales | Observación |
| [GDELT DOC API](https://api.gdeltproject.org/api/v2/doc/doc) | Descubrimiento de noticias | Medios |

---

## 🔬 Principios metodológicos

1. Conservar fuente, fecha/hora y URL original de cada registro.
2. Separar avisos oficiales, observaciones, reportes de prensa y análisis derivados.
3. Nunca rotular un tornado, supercélula o microrráfaga como confirmado solo por un titular.
4. Mostrar la actualidad de los datos e informar de caídas, en lugar de mostrar información desactualizada en silencio.
5. Respetar licencias, atribución y términos de reutilización de imágenes satelitales y productos de terceros.

---

## 🛠️ Stack

Python · Streamlit · Folium / streamlit-folium · pandas · requests · Supabase (base de datos y autenticación).

---

## ▶️ Ejecutar localmente

```bash
git clone https://github.com/amaurialmeida/anhanga-environmental-signal.git
cd anhanga-environmental-signal
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

El app abre sin ninguna clave. Las funciones opcionales usan secrets (`.streamlit/secrets.toml` en local, o *Secrets* en Streamlit Community Cloud):

```toml
SUPABASE_URL = "https://tu-proyecto.supabase.co"
SUPABASE_ANON_KEY = "tu-clave-anon-publica"
ADMIN_EMAIL = "tu-correo"
FIRMS_MAP_KEY = "tu-clave-gratuita-nasa-firms"   # opcional: focos activos
CARTO_API_KEY = "tu-clave-carto"                 # opcional: mapa base oscuro
```

> ⚠️ **Nunca** pongas `SUPABASE_SERVICE_ROLE_KEY` en Streamlit Cloud. Usa solo la clave pública *anon*.

### Supabase (cuaderno de eventos)

1. Crea un proyecto en [supabase.com](https://supabase.com/) y un usuario administrador en *Auth*.
2. Abre `supabase_schema.sql`, reemplaza `SEU_EMAIL_ADMIN` por ese correo y ejecútalo una sola vez en el *SQL Editor*. Crea la tabla `environmental_events` con seguridad por fila: el público lee, solo el administrador escribe.
3. Agrega los secrets de arriba. Sin Supabase el app sigue funcionando; solo el cuaderno de eventos queda vacío.

Los videos se guardan como enlaces de YouTube/Vimeo, no se copian al almacenamiento, para reducir costos y problemas de derechos de autor.

---

## 🧭 Roadmap

- **V1 (hecha):** descubrimiento de noticias, regiones de referencia, directorio de satélites.
- **V1.3:** GOES-19, NASA FIRMS y Worldview, cuaderno de eventos con Supabase.
- **V1.6 (actual):** nueva pestaña Territorio (hexágonos de ≈25 km sobre los focos de calor del INPE; lentes de fuego, riesgo de fuego, días sin lluvia, fuego por bioma y señales; consejeros del territorio y detalles del hexágono).
- **V1.5:** globo 3D clicable (regiones + eventos del cuaderno), puntos del Radar también en el globo, editar/ocultar/eliminar eventos en Administración, noticias solo de fuentes brasileñas por región (briefing de 5 minutos, RSS), página Fuentes y Créditos, fuentes más grandes en móvil.
- **V1.4:** interfaz en 10 idiomas, Overview rediseñada con globo 3D de Brasil, gráficos de menciones en prensa y tarjetas coloridas de las regiones, navegación más grande.
- **V2:** ingesta de alertas oficiales, observaciones de estaciones de INMET, datos de lluvia y nivel de ríos.
- **V3:** capas satelitales con dimensión temporal, sujetas a los términos de los proveedores.
- **V4:** deduplicación de eventos, extracción de municipio, estado de evidencia y análisis históricos.

---

## 📂 Repositorio

```
app.py                # app Streamlit
ui_text.py            # textos de la interfaz en 10 idiomas
requirements.txt
supabase_schema.sql   # tabla, políticas de seguridad y función de administrador
.streamlit/config.toml
.devcontainer/        # contenedor de desarrollo
```

---

Parte del [Environmental Portfolio](https://amaurialmeida.github.io/environmental-portfolio/) de **Amauri Almeida**.
