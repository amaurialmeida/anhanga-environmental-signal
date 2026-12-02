# 🇧🇷 ANHANGA Environmental Signal — Brazil

[![Streamlit App](https://img.shields.io/badge/Streamlit-Live_App-FF4B4B?logo=streamlit&logoColor=white)](https://anhanga-environmental-signal.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Version](https://img.shields.io/badge/Version-V1.6-2ea44f)](#)
[![License: Academic](https://img.shields.io/badge/License-Academic-blue.svg)]()
[![Status](https://img.shields.io/badge/Status-Active-brightgreen)]()

🌐 **Languages:** English | [Português](README.pt-BR.md) | [Español](README.es.md) — the app interface is available in 10 languages (PT, EN, ES, IT, FR, DE, ZH, AR, EL, AF).

**Environmental Intelligence Router — Brazil**
Official signals, satellite observation and media coverage of climate events in Brazil.
**Author:** Amauri Almeida de Souza Junior · Updated Nov 2026

🔗 **Live app:** https://anhanga-environmental-signal.streamlit.app/
🔗 **Also reachable from the portfolio:** the yellow *ROUTER 🇧🇷 / SIGNAL 🇧🇷* button on the Environmental Signal Router card slides to this app like a carousel.

---

## ❓ What it is

ANHANGA is an independent Streamlit app inspired by the visual language and modular concept of the [Environmental Signal Router](https://environmental-dashboard-portfolio.streamlit.app/signal-router), now focused on **Brazil and South America**. Its rule is **data provenance first**: every layer says whether it is an official warning, an instrument observation or a media report.

> **Important:** news results are not official event confirmations. The map shows reference regions, not active incidents. The app does not detect tornadoes or supercells and is **not** an emergency alert service. For emergencies, follow INMET, CEMADEN and Civil Defence.

---

## 🧭 Pages

| Page | What it shows |
|---|---|
| **Overview** | Four indicators (reference regions, events in the notebook, INMET warnings, official sources), 3D globe of Brazil with the six reference regions, official status, press-mention charts and region cards |
| **Event Radar** | Map of six reference regions: Amazon, Pantanal, Centre-West, Southeast, South and Northeast, each with its main risk focus |
| **Caderno de Eventos** | Public events registered by the author (title, type, city, state, date, summary, source and video link) |
| **Brazil News** | Recent news found through GDELT, filtered by category (rain and floods, fires and smoke, drought and heat, storms), always labelled as *media* |
| **Satellite Desk** | Three modules: GOES-19 loop, NASA FIRMS active fires and NASA Worldview/GIBS global imagery |
| **Administração** | Protected area (Supabase Auth) to register events, news and video links |
| **Sources & Method** | Data layers, Supabase setup and limitations |

### 🛰️ Satellite Desk

- **GOES-19 · Atmosphere:** NOAA/NESDIS loop over South America (north or south sector), with GeoColor, infrared (Band 13), water vapour (Band 08) and visible (Band 02), in 2-hour or 4-hour windows.
- **NASA FIRMS · Active fires:** thermal detections over Brazil. Needs a free `FIRMS_MAP_KEY` in the secrets. Detections are thermal anomalies, **not** fire perimeters or automatic confirmation.
- **NASA Worldview · Global:** NASA GIBS layers (VIIRS Suomi-NPP, NOAA-20, NOAA-21, MODIS Terra true colour and aerosols) for any date. Daily products may be missing for the latest date.

---

## 📡 Data sources

| Source | Use | Type |
|---|---|---|
| [INMET · Alerts](https://alertas2.inmet.gov.br/) | Official weather warnings (public feed, when available) | Official |
| [CEMADEN](https://www.gov.br/cemaden/pt-br/assuntos/mapa-interativo) | Rain gauges, radar and disaster risk | Official |
| [ANA · HidroWeb](https://www.snirh.gov.br/hidroweb/) | Hydrological data and stations | Official |
| [INPE · Queimadas](https://data.inpe.br/queimadas/dados-abertos/) | Heat spots and forest fires | Observation |
| [INPE · TerraBrasilis](https://terrabrasilis.dpi.inpe.br/) | Deforestation and land use | Observation |
| [INPE/CPTEC · DSAT](https://www.cptec.inpe.br/dsat/) | Satellite weather products | Observation |
| [NOAA GOES-19](https://www.goes.noaa.gov/) | Atmosphere loops | Observation |
| [NASA FIRMS](https://firms.modaps.eosdis.nasa.gov/) | Active fires | Observation |
| [NASA GIBS / Worldview](https://worldview.earthdata.nasa.gov/) | Global imagery | Observation |
| [GDELT DOC API](https://api.gdeltproject.org/api/v2/doc/doc) | News discovery | Media |

---

## 🔬 Methodology principles

1. Preserve source, timestamp and original URL for every record.
2. Separate official warnings, observations, media reports and derived analysis.
3. Never label a tornado, supercell or microburst as confirmed based only on a headline.
4. Show data freshness and report outages instead of silently showing stale information.
5. Respect licensing, attribution and reuse terms for satellite imagery and third-party products.

---

## 🛠️ Stack

Python · Streamlit · Folium / streamlit-folium · pandas · requests · Supabase (database and auth).

---

## ▶️ Run locally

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

The app opens without any key. Optional features need secrets (`.streamlit/secrets.toml` locally, or *Secrets* on Streamlit Community Cloud):

```toml
SUPABASE_URL = "https://your-project.supabase.co"
SUPABASE_ANON_KEY = "your-public-anon-key"
ADMIN_EMAIL = "your-email"
FIRMS_MAP_KEY = "your-free-nasa-firms-key"   # optional: active fires
CARTO_API_KEY = "your-carto-key"             # optional: dark basemap
```

> ⚠️ **Never** put `SUPABASE_SERVICE_ROLE_KEY` in Streamlit Cloud. Use only the public *anon* key.

### Supabase (event notebook)

1. Create a project at [supabase.com](https://supabase.com/) and create an admin user in *Auth*.
2. Open `supabase_schema.sql`, replace `SEU_EMAIL_ADMIN` with that e-mail and run it once in the *SQL Editor*. It creates the `environmental_events` table with row-level security: the public can read, only the admin can write.
3. Add the secrets above. Without Supabase the app still works; only the event notebook stays empty.

Videos are saved as YouTube/Vimeo links, not copied to storage, to reduce cost and copyright issues.

---

## 🧭 Roadmap

- **V1 (done):** media discovery, reference regions, satellite directory.
- **V1.3:** GOES-19, NASA FIRMS and Worldview, event notebook with Supabase.
- **V1.6 (current):** new Territory tab (≈25 km hexagons over INPE heat hotspots; lenses for fire, fire risk, days without rain, fire by biome and signals; territory advisors and hexagon details).
- **V1.5:** clickable 3D globe (regions + notebook events), Event Radar points shared with the globe, edit/hide/delete events in Administration, Brazilian-only news by region (5-minute briefing, RSS), Sources & Credits page, larger fonts on mobile.
- **V1.4:** 10-language interface, redesigned Overview with a 3D globe of Brazil, press-mention charts and coloured region cards, larger navigation.
- **V2:** official alert ingestion, INMET station observations, rainfall and river-level datasets.
- **V3:** time-aware satellite layers, subject to provider terms.
- **V4:** event deduplication, municipality extraction, evidence status and historical analytics.

---

## 📂 Repository

```
app.py                # Streamlit app
ui_text.py            # interface texts in 10 languages
requirements.txt
supabase_schema.sql   # table, security policies and admin function
.streamlit/config.toml
.devcontainer/        # development container
```

---

Part of the [Environmental Portfolio](https://amaurialmeida.github.io/environmental-portfolio/) by **Amauri Almeida**.
