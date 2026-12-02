"""
ANHANGA ENVIRONMENTAL SIGNAL
Painel de sinais ambientais para eventos climáticos no Brasil.

Inclui:
- consulta pública de eventos cadastrados no Supabase;
- área administrativa protegida por Supabase Auth;
- cadastro de evento, notícia e vídeo por URL;
- fontes oficiais INPE, CEMADEN, INMET e ANA;
- notícias recentes via GDELT, sempre rotuladas como mídia.

Nunca use a chave service_role no Streamlit Cloud.
"""

from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
import hashlib
import html
import json
import re
import unicodedata
import xml.etree.ElementTree as ET
from urllib.parse import quote

import folium
import numpy as np
import pandas as pd
import pydeck as pdk
import requests
import streamlit as st
import streamlit.components.v1 as components
from streamlit_folium import st_folium
import plotly.graph_objects as go

from ui_text import UI, CODES, FLAGS, PAGES, TOPIC_KEYS, REGION_KEYS, TERM_KEYS, SOURCE_CREDITS, TECH_BADGES

try:
    from supabase import create_client
except ImportError:
    create_client = None

st.set_page_config(
    page_title="Anhanga Environmental Signal",
    page_icon="🇧🇷",
    layout="wide",
    initial_sidebar_state="auto",
)


# ---------- Idioma (10 idiomas; escolha guardada também em ?lang=xx) ----------
def _initial_lang():
    q = st.query_params.get("lang")
    if isinstance(q, list):
        q = q[0] if q else None
    return q if q in CODES else "pt"


if "lang" not in st.session_state:
    st.session_state.lang = _initial_lang()
LANG = st.session_state.lang
L = UI[LANG]

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Manrope:wght@400;600;700;800&display=swap');
:root{--bg:#06100d;--panel:#0c1d16;--line:rgba(93,190,133,.22);--green:#63dda0;--cyan:#41c7e8;--muted:#91aa9b;--white:#edf8f0}
html,body,[class*="css"]{font-family:Manrope,sans-serif}.stApp{background:radial-gradient(ellipse at 10% 0%,#123423 0%,#06100d 52%,#040907 100%);color:var(--white)}
[data-testid="stSidebar"]{background:#07150e;border-right:1px solid var(--line)}.block-container{max-width:1500px;padding-top:1.5rem}h1,h2,h3{letter-spacing:-.04em}
.kicker,.section-label,.metric-label{font:500 10px 'DM Mono',monospace;letter-spacing:.15em;text-transform:uppercase;color:var(--green)}
.hero{font-size:clamp(28px,4vw,50px);line-height:1.04;font-weight:800;letter-spacing:-.06em}.sub{color:var(--muted);font-size:13px;margin-top:8px}
.panel{background:linear-gradient(145deg,rgba(17,42,30,.94),rgba(8,22,16,.96));border:1px solid var(--line);border-radius:15px;padding:17px 18px;min-height:110px}
.metric-value{color:#f1fff4;font-size:30px;font-weight:800;margin-top:8px}.metric-note{color:#91aa9b;font-size:11px;margin-top:3px}
.news-card{border:1px solid var(--line);background:rgba(12,29,22,.82);border-radius:12px;padding:13px 15px;margin:8px 0}.news-title{font-weight:700;color:#edf8f0;font-size:14px;line-height:1.35}.news-meta{font:11px 'DM Mono',monospace;color:#8da99a;margin-top:6px}
a{color:#78e5a8!important}.stButton>button{border:1px solid rgba(99,221,160,.35);border-radius:9px;background:#102b1e;color:#e3faeb}hr{border-color:var(--line)}footer{visibility:hidden}
.badge{display:inline-block;border-radius:999px;padding:4px 9px;font:500 10px 'DM Mono',monospace;letter-spacing:.05em;margin:2px 3px 2px 0}.official{background:rgba(99,221,160,.13);color:#8bf0b6;border:1px solid rgba(99,221,160,.35)}.media{background:rgba(65,199,232,.12);color:#8be4f6;border:1px solid rgba(65,199,232,.35)}
.event-box{border:1px solid var(--line);background:rgba(12,29,22,.82);border-radius:14px;padding:16px;margin:10px 0}.event-box h3{margin:0 0 6px}.muted{color:var(--muted);font-size:12px}

[data-testid="stSidebar"] [role="radiogroup"]{gap:6px}
[data-testid="stSidebar"] [role="radiogroup"] label{padding:11px 14px;border-radius:12px;border:1px solid transparent;transition:all .15s;width:100%}
[data-testid="stSidebar"] [role="radiogroup"] label p{font-size:17px!important;font-weight:700!important;letter-spacing:-.01em}
[data-testid="stSidebar"] [role="radiogroup"] label:hover{background:rgba(99,221,160,.09)}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked){background:linear-gradient(90deg,rgba(99,221,160,.20),rgba(65,199,232,.08));border-color:rgba(99,221,160,.45)}
[data-testid="stSidebar"] [role="radiogroup"] label > div:first-child{display:none}
.block-container{padding-top:4rem!important}
.brand{font-size:22px;font-weight:800;letter-spacing:-.04em;margin:2px 0 14px}
.live-pill{display:inline-flex;align-items:center;gap:7px;font:500 11px 'DM Mono',monospace;letter-spacing:.14em;color:#8bf0b6;border:1px solid rgba(99,221,160,.4);background:rgba(99,221,160,.1);border-radius:999px;padding:5px 12px}
.live-pill i{width:8px;height:8px;border-radius:50%;background:#63dda0;box-shadow:0 0 0 0 rgba(99,221,160,.7);animation:livepulse 1.8s infinite}
@keyframes livepulse{70%{box-shadow:0 0 0 9px rgba(99,221,160,0)}100%{box-shadow:0 0 0 0 rgba(99,221,160,0)}}
.hero{background:linear-gradient(90deg,#edf8f0 0%,#8bf0b6 55%,#41c7e8 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.kpi{border-radius:16px;padding:18px 20px;min-height:128px;border:1px solid var(--line);background:linear-gradient(150deg,rgba(17,42,30,.95),rgba(7,20,14,.97));position:relative;overflow:hidden}
.kpi:before{content:"";position:absolute;left:0;right:0;top:0;height:4px;background:var(--c)}
.kpi:after{content:"";position:absolute;right:-30px;top:-30px;width:110px;height:110px;border-radius:50%;background:var(--c);opacity:.10}
.kpi .v{font-size:38px;font-weight:800;color:#f4fff6;margin-top:10px;line-height:1}
.kpi .l{font:500 11px 'DM Mono',monospace;letter-spacing:.13em;color:var(--c)}
.kpi .n{color:#91aa9b;font-size:12px;margin-top:8px}
.region-card{border-radius:14px;padding:14px 16px;border:1px solid var(--line);background:rgba(12,29,22,.85);border-left:5px solid var(--c);margin-bottom:10px;min-height:96px}
.region-card b{font-size:16px}.region-card .st{font:500 10px 'DM Mono',monospace;color:#8da99a;letter-spacing:.1em;margin-left:6px}
.chip{display:inline-block;border-radius:999px;padding:3px 10px;margin:6px 5px 0 0;font:500 11px 'DM Mono',monospace;color:var(--c);border:1px solid var(--c);background:rgba(255,255,255,.03)}
.rtl .hero,.rtl .sub,.rtl .kpi,.rtl .region-card,.rtl .panel,.rtl .news-card,.rtl .event-box{direction:rtl;text-align:right}
.nw-card{border:1px solid var(--line);border-left:5px solid var(--c);background:linear-gradient(150deg,rgba(17,42,30,.92),rgba(8,22,16,.96));border-radius:14px;padding:14px 16px;margin:0 0 12px}
.nw-tier{display:inline-block;font:600 10px 'DM Mono',monospace;letter-spacing:.12em;color:var(--c);border:1px solid var(--c);border-radius:999px;padding:2px 9px;margin-right:6px}
.nw-reg{font:500 10px 'DM Mono',monospace;letter-spacing:.1em;color:#8da99a}
.nw-t{font-weight:800;font-size:16px;line-height:1.3;color:#f1fff4;margin:8px 0 4px}
.nw-sum{color:#b7cdbf;font-size:13.5px;line-height:1.45;margin-bottom:6px}
.nw-meta{font:11px 'DM Mono',monospace;color:#8da99a}
.nw-link{display:inline-block;margin-top:8px;font-weight:700;font-size:13px}
.top-n{display:flex;gap:12px;align-items:flex-start}.top-n .n{flex:0 0 38px;height:38px;border-radius:50%;background:var(--c);color:#06100d;font-weight:800;font-size:19px;display:flex;align-items:center;justify-content:center}
.off-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:10px;margin:6px 0 14px}
.off-card{border:1px solid rgba(99,221,160,.35);background:rgba(99,221,160,.07);border-radius:12px;padding:11px 13px}
.off-card b{font:700 13px 'DM Mono',monospace;letter-spacing:.08em;color:#8bf0b6}.off-card div{font-size:13px;color:#b7cdbf;margin:3px 0 6px}
.src-card{border:1px solid var(--line);border-left:5px solid var(--c);background:rgba(12,29,22,.85);border-radius:12px;padding:13px 16px;margin:0 0 10px;display:flex;gap:14px;align-items:flex-start}
.src-sig{flex:0 0 auto;min-width:104px;text-align:center;background:var(--c);color:#fff;font:700 10.5px 'DM Mono',monospace;letter-spacing:.05em;padding:5px 8px;border-radius:5px}
.src-card .nm{font-weight:700;font-size:15px;color:#edf8f0}.src-card .ds{font-size:13px;color:#a9c4b4;margin-top:3px;line-height:1.45}
.tech-badge{display:inline-block;background:#0f3a28;color:#d9ffe9;font:500 11px 'DM Mono',monospace;letter-spacing:.06em;padding:5px 12px;border-radius:5px;margin:0 6px 8px 0;border:1px solid rgba(99,221,160,.3)}
.credit-box{margin-top:26px;border:1px solid var(--line);border-radius:16px;padding:22px 24px;background:linear-gradient(150deg,rgba(17,42,30,.95),rgba(7,20,14,.97))}
.credit-box .ft{font:700 14px 'DM Mono',monospace;letter-spacing:.12em;color:#8bf0b6}.credit-box p{margin:.6rem 0;font-size:14.5px;color:#cfe5d8}
.legend-row{display:flex;gap:18px;flex-wrap:wrap;margin:6px 0 4px;font-size:14px;color:#cfe5d8}.legend-row i{display:inline-block;width:12px;height:12px;border-radius:50%;margin-right:6px;vertical-align:-1px}
[data-testid="stPills"] button p{font-size:14px;font-weight:700}
.rtl .nw-card,.rtl .src-card,.rtl .credit-box{direction:rtl;text-align:right}
@media (max-width:768px){
 html,body,[class*="css"]{font-size:17px}
 .block-container{padding-left:.9rem!important;padding-right:.9rem!important}
 .hero{font-size:33px}.sub{font-size:16px;line-height:1.45}
 .kicker,.section-label,.metric-label{font-size:13px}
 .live-pill{font-size:13px}
 .kpi{min-height:112px;padding:16px 18px}.kpi .l{font-size:13px}.kpi .v{font-size:42px}.kpi .n{font-size:15px}
 .news-title{font-size:18px}.news-meta{font-size:14px}.muted{font-size:15px}
 .badge{font-size:12px}.chip{font-size:14px}.region-card b{font-size:20px}.region-card .st{font-size:13px}
 .event-box h3{font-size:21px}.event-box p{font-size:16px}
 .nw-t{font-size:19px}.nw-sum{font-size:16px}.nw-meta{font-size:13.5px}.nw-tier{font-size:12px}.nw-reg{font-size:12px}.nw-link{font-size:16px}
 .off-card b{font-size:15px}.off-card div{font-size:15px}
 .src-card{flex-direction:column;gap:8px}.src-card .nm{font-size:17px}.src-card .ds{font-size:15px}.src-sig{font-size:12px}
 .tech-badge{font-size:13px}.credit-box p{font-size:16px}.credit-box .ft{font-size:15px}.legend-row{font-size:16px}
 [data-testid="stCaptionContainer"],[data-testid="stCaptionContainer"] p{font-size:15px!important}
 .stMarkdown p,.stMarkdown li{font-size:17px}
 [data-testid="stSidebar"] [role="radiogroup"] label p{font-size:19px!important}
 [data-testid="stPills"] button p{font-size:16px}
 .stButton>button p,.stDownloadButton button p{font-size:16px!important}
 [data-testid="stExpander"] summary p{font-size:17px!important}
}
</style>
""", unsafe_allow_html=True)
if LANG == "ar":
    st.markdown('<style>.stApp{direction:rtl}[data-testid="stSidebar"]{direction:rtl}</style>', unsafe_allow_html=True)

UA = {"User-Agent": "AnhangaEnvironmentalSignal/1.0 (+https://github.com/amaurialmeida/anhanga-environmental-signal)"}

SOURCES = [
    ("INPE · Programa Queimadas", "Focos de calor e incêndios florestais em quase tempo real.", "https://data.inpe.br/queimadas/dados-abertos/", "Observação"),
    ("INPE · TerraBrasilis", "Desmatamento, uso da terra e dados geoespaciais por bioma.", "https://terrabrasilis.dpi.inpe.br/", "Observação"),
    ("INPE/CPTEC · DSAT", "Produtos e imagens meteorológicas por satélite.", "https://www.cptec.inpe.br/dsat/", "Observação"),
    ("CEMADEN · Mapa interativo", "Monitoramento de chuva, pluviômetros, radar e risco de desastres.", "https://www.gov.br/cemaden/pt-br/assuntos/mapa-interativo", "Oficial"),
    ("INMET · Avisos", "Avisos meteorológicos oficiais por área e severidade.", "https://alertas2.inmet.gov.br/", "Oficial"),
    ("ANA · HidroWeb", "Dados hidrológicos e estações de monitoramento.", "https://www.snirh.gov.br/hidroweb/", "Oficial"),
]

TOPIC_TERMS = {
    "Todos os eventos": None,
    "Chuvas e inundações": r"enchente|inunda|alagament|enxurrada|chuva|deslizament|temporal|dilúvio",
    "Queimadas e fumaça": r"queimad|inc[êe]ndi|fuma[çc]a|fogo|foco[s]? de calor",
    "Seca e calor": r"seca\b|estiagem|onda de calor|calor|crise hídrica|escassez|temperatura",
    "Tempestades": r"tempestade|granizo|vendaval|tornado|ciclone|temporal|ventania",
}

# Relevância ambiental: filtra portais generalistas; portais ambientais passam direto.
ENV_RE = re.compile(
    r"queimad|inc[êe]ndi|fogo|foco[s]? de calor|fuma[çc]a|enchente|inunda|alagament|enxurrada|chuva|temporal|tempestade|"
    r"granizo|vendaval|ciclone|tornado|deslizament|seca\b|estiagem|calor|clima|climát|ambient|desmat|floresta|amazôn|"
    r"pantanal|cerrado|caatinga|mata atlântica|garimpo|minera[çc][ãa]o|polui[çc]|biodivers|reservat[óo]rio|hídric|"
    r"el niño|la niña|defesa civil|desastre|energia solar|energia eólica|carbono|emiss[õo]es|qualidade do ar|rio grande|vazante|cheia",
    re.I,
)
SEVERE_RE = re.compile(r"mort|desabrig|desalojad|alerta|emerg[êe]ncia|inc[êe]ndi|queimad|enchente|inunda|tempestade|ciclone|seca\b|recorde|calamidade", re.I)

# Portais brasileiros (3 níveis, como no modelo): jornalismo nacional, jornalismo especializado e órgãos oficiais.
# (nome, nível, endereço do feed RSS, filtrar por relevância ambiental?)
BR_FEEDS = [
    ("Agência Brasil", "national", "https://agenciabrasil.ebc.com.br/rss/ultimasnoticias/feed.xml", True),
    ("((o))eco", "specialized", "https://oeco.org.br/feed/", False),
    ("Agência Pública", "specialized", "https://apublica.org/feed/", True),
    ("Mongabay Brasil", "specialized", "https://brasil.mongabay.com/feed/", False),
    ("ClimaInfo", "specialized", "https://climainfo.org.br/feed/", False),
]
GN_GROUP = "G1 · UOL · R7 (Google News)"
GN_SITES = "(site:g1.globo.com OR site:noticias.uol.com.br OR site:noticias.r7.com OR site:agenciabrasil.ebc.com.br)"
GN_TERMS = '(queimada OR incêndio OR enchente OR chuva OR seca OR desmatamento OR tempestade OR clima OR "meio ambiente")'
GN_AREAS = {
    "Nacional": "",
    "Norte": "(Amazonas OR Pará OR Acre OR Rondônia OR Roraima OR Amapá OR Tocantins OR Amazônia)",
    "Nordeste": "(Bahia OR Pernambuco OR Ceará OR Maranhão OR Piauí OR Paraíba OR Alagoas OR Sergipe OR \"Rio Grande do Norte\" OR Caatinga)",
    "Centro-Oeste": "(Goiás OR \"Mato Grosso\" OR \"Mato Grosso do Sul\" OR \"Distrito Federal\" OR Pantanal OR Cerrado)",
    "Sudeste": "(\"São Paulo\" OR \"Minas Gerais\" OR \"Rio de Janeiro\" OR \"Espírito Santo\")",
    "Sul": "(Paraná OR \"Santa Catarina\" OR \"Rio Grande do Sul\")",
}
NEWS_REGIONS = ["Nacional", "Norte", "Nordeste", "Centro-Oeste", "Sudeste", "Sul"]
NEWS_REGION_COLORS = {"Nacional": "#9fb8a9", "Norte": "#63dda0", "Nordeste": "#f472b6", "Centro-Oeste": "#f5b84a", "Sudeste": "#ff7a59", "Sul": "#a78bfa"}
TIER_ORDER = ["official", "specialized", "national"]
TIER_COLORS = {"official": "#63dda0", "specialized": "#41c7e8", "national": "#f5b84a"}
NEWS_COLS = ["title", "summary", "source", "tier", "url", "published", "region"]

_REG_TERMS = {
    "Norte": ["Amazonas", "Pará", "Acre", "Rondônia", "Roraima", "Amapá", "Tocantins", "Manaus", "Belém", "Porto Velho", "Rio Branco", "Macapá", "Boa Vista", "Santarém", "Amazônia", "Marajó", "Região Norte"],
    "Nordeste": ["Bahia", "Pernambuco", "Ceará", "Maranhão", "Piauí", "Paraíba", "Alagoas", "Sergipe", "Rio Grande do Norte", "Salvador", "Recife", "Fortaleza", "São Luís", "Teresina", "Maceió", "Aracaju", "João Pessoa", "Caatinga", "Semiárido", "Sertão", "Nordeste"],
    "Centro-Oeste": ["Goiás", "Mato Grosso do Sul", "Mato Grosso", "Distrito Federal", "Brasília", "Goiânia", "Cuiabá", "Campo Grande", "Pantanal", "Cerrado", "Centro-Oeste"],
    "Sudeste": ["São Paulo", "Minas Gerais", "Rio de Janeiro", "Espírito Santo", "Belo Horizonte", "Campinas", "Santos", "Sudeste"],
    "Sul": ["Paraná", "Santa Catarina", "Rio Grande do Sul", "Curitiba", "Porto Alegre", "Florianópolis", "Joinville", "Blumenau", "Região Sul"],
}
_REG_PATTERNS = sorted([(t, r) for r, ts in _REG_TERMS.items() for t in ts], key=lambda x: -len(x[0]))


def classify_region(text):
    """Região de uma notícia pelos nomes de estados, capitais e biomas citados (sem correspondência = Nacional)."""
    counts = {}
    for term, reg in _REG_PATTERNS:
        text, n = re.subn(r"(?<![\wÀ-ÿ])" + re.escape(term) + r"(?![\wÀ-ÿ])", " ", text)
        if n:
            counts[reg] = counts.get(reg, 0) + n
    if not counts or len(counts) >= 3:
        return "Nacional"
    return max(counts, key=counts.get)


# Órgãos oficiais (nível 3 do modelo): servem para não transformar notícia não confirmada em sinal ambiental.
OFFICIAL = {
    "INMET": ("https://portal.inmet.gov.br/", {"pt": "Alertas e previsão meteorológica", "en": "Weather warnings and forecasts", "es": "Alertas y pronóstico meteorológico"}),
    "INPE": ("https://queimadas.dgi.inpe.br/queimadas/portal", {"pt": "Queimadas, satélites e desmatamento", "en": "Fires, satellites and deforestation", "es": "Quemas, satélites y deforestación"}),
    "CEMADEN": ("https://www.gov.br/cemaden/pt-br", {"pt": "Riscos de desastres", "en": "Disaster risk monitoring", "es": "Riesgos de desastres"}),
    "ANA": ("https://www.gov.br/ana/pt-br", {"pt": "Recursos hídricos", "en": "Water resources", "es": "Recursos hídricos"}),
    "IBAMA": ("https://www.gov.br/ibama/pt-br", {"pt": "Fiscalização e conservação", "en": "Enforcement and conservation", "es": "Fiscalización y conservación"}),
    "ICMBio": ("https://www.gov.br/icmbio/pt-br", {"pt": "Biodiversidade e áreas protegidas", "en": "Biodiversity and protected areas", "es": "Biodiversidad y áreas protegidas"}),
    "DEFESA CIVIL": ("https://www.gov.br/mdr/pt-br/assuntos/protecao-e-defesa-civil", {"pt": "Emergências e alertas", "en": "Emergencies and alerts", "es": "Emergencias y alertas"}),
}
OFFICIAL_BY_REGION = {
    "Nacional": ["INMET", "INPE", "CEMADEN", "ANA", "IBAMA", "ICMBio", "DEFESA CIVIL"],
    "Norte": ["INPE", "IBAMA", "ICMBio", "ANA"],
    "Nordeste": ["ANA", "INMET", "CEMADEN"],
    "Centro-Oeste": ["INPE", "IBAMA", "ANA"],
    "Sudeste": ["CEMADEN", "INMET", "DEFESA CIVIL"],
    "Sul": ["INMET", "CEMADEN", "DEFESA CIVIL"],
}

# Posição aproximada de eventos do caderno: capital quando a cidade é uma capital; senão, o centro do estado.
UF_CENTROIDS = {
    "AC": (-9.0, -70.5), "AL": (-9.6, -36.8), "AP": (1.4, -51.8), "AM": (-3.9, -64.6), "BA": (-12.9, -41.7), "CE": (-5.2, -39.5),
    "DF": (-15.8, -47.9), "ES": (-19.6, -40.6), "GO": (-15.9, -49.8), "MA": (-5.1, -45.3), "MT": (-12.9, -55.9), "MS": (-20.5, -54.8),
    "MG": (-18.5, -44.6), "PA": (-3.8, -52.5), "PB": (-7.1, -36.8), "PR": (-24.6, -51.5), "PE": (-8.4, -37.9), "PI": (-7.7, -42.7),
    "RJ": (-22.2, -42.7), "RN": (-5.8, -36.6), "RS": (-29.7, -53.5), "RO": (-10.9, -62.8), "RR": (2.1, -61.4), "SC": (-27.3, -50.5),
    "SP": (-22.2, -48.8), "SE": (-10.6, -37.4), "TO": (-10.2, -48.3),
}
CAPITALS = {
    "rio branco": ("AC", -9.97, -67.81), "maceio": ("AL", -9.67, -35.74), "macapa": ("AP", 0.03, -51.07), "manaus": ("AM", -3.12, -60.02),
    "salvador": ("BA", -12.97, -38.51), "fortaleza": ("CE", -3.73, -38.53), "brasilia": ("DF", -15.79, -47.88), "vitoria": ("ES", -20.32, -40.34),
    "goiania": ("GO", -16.68, -49.25), "sao luis": ("MA", -2.53, -44.30), "cuiaba": ("MT", -15.60, -56.10), "campo grande": ("MS", -20.47, -54.62),
    "belo horizonte": ("MG", -19.92, -43.94), "belem": ("PA", -1.46, -48.50), "joao pessoa": ("PB", -7.12, -34.86), "curitiba": ("PR", -25.43, -49.27),
    "recife": ("PE", -8.05, -34.88), "teresina": ("PI", -5.09, -42.80), "rio de janeiro": ("RJ", -22.91, -43.17), "natal": ("RN", -5.79, -35.21),
    "porto alegre": ("RS", -30.03, -51.23), "porto velho": ("RO", -8.76, -63.90), "boa vista": ("RR", 2.82, -60.67), "florianopolis": ("SC", -27.60, -48.55),
    "sao paulo": ("SP", -23.55, -46.63), "aracaju": ("SE", -10.91, -37.07), "palmas": ("TO", -10.25, -48.33),
}
EVENT_EMOJI = {"Enchente / inundação": "🌊", "Queimada / incêndio": "🔥", "Seca / calor": "☀️", "Tempestade": "⛈️", "Deslizamento": "⛰️", "Outro": "📍"}
EVENT_TYPES = list(EVENT_EMOJI.keys())
EVENT_COLORS = {"Enchente / inundação": "#3b82f6", "Queimada / incêndio": "#ff9800", "Seca / calor": "#a78bfa",
                "Tempestade": "#22d3ee", "Deslizamento": "#f472b6", "Outro": "#94a3b8"}

REGIONS = pd.DataFrame([
    {"name":"Amazônia", "state":"AM/PA/RO/AC", "lat":-3.5, "lon":-62.5, "focus":"queimadas · fumaça · seca"},
    {"name":"Pantanal", "state":"MT/MS", "lat":-17.5, "lon":-57.0, "focus":"queimadas · fogo"},
    {"name":"Centro-Oeste", "state":"GO/MT/MS/DF", "lat":-15.8, "lon":-49.2, "focus":"seca · calor · queimadas"},
    {"name":"Sudeste", "state":"MG/ES/RJ/SP", "lat":-21.1, "lon":-44.4, "focus":"chuvas · deslizamentos"},
    {"name":"Sul", "state":"PR/SC/RS", "lat":-27.7, "lon":-51.0, "focus":"tempestades · inundações"},
    {"name":"Nordeste", "state":"BA/PE/CE/MA/PI", "lat":-8.5, "lon":-40.5, "focus":"seca · chuvas intensas"},
])


def get(url, timeout=18):
    response = requests.get(url, headers=UA, timeout=timeout)
    response.raise_for_status()
    return response


def safe(value):
    return html.escape(str(value or ""))


def add_carto_dark_basemap(map_object):
    """Adiciona CARTO Dark Matter com a chave guardada nos Secrets.

    Se a chave não estiver configurada, usa OpenStreetMap como alternativa
    para que os mapas continuem funcionais sem a marca d'água da CARTO.
    """
    try:
        carto_key = str(st.secrets.get("CARTO_API_KEY", "")).strip()
    except Exception:
        carto_key = ""

    if carto_key:
        tile_url = (
            "https://basemaps.cartocdn.com/rastertiles/dark_all/"
            f"{{z}}/{{x}}/{{y}}.png?key={quote(carto_key, safe='')}"
        )
        folium.TileLayer(
            tiles=tile_url,
            attr='© OpenStreetMap contributors © CARTO',
            name="CARTO Dark Matter",
            overlay=False,
            control=False,
            max_zoom=20,
        ).add_to(map_object)
        return True

    folium.TileLayer(
        tiles="OpenStreetMap",
        name="OpenStreetMap (fallback)",
        control=False,
    ).add_to(map_object)
    return False


def parse_date(value):
    if not value:
        return None
    try:
        return parsedate_to_datetime(value).astimezone(timezone.utc)
    except Exception:
        try:
            return datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(timezone.utc)
        except Exception:
            return None


def parse_rss(data):
    root = ET.fromstring(data)
    rows = []
    for item in root.iter():
        if item.tag.split("}")[-1] not in ("item", "entry"):
            continue
        title = link = date_raw = ""
        for child in item:
            tag = child.tag.split("}")[-1]
            if tag == "title":
                title = (child.text or "").strip()
            elif tag == "link":
                link = child.attrib.get("href", "") or (child.text or "").strip()
            elif tag in ("pubDate", "published", "updated", "date") and not date_raw:
                date_raw = (child.text or "").strip()
        if title and link:
            rows.append({"title": re.sub(r"\s+", " ", title), "url": link, "published": parse_date(date_raw)})
    return rows


def _clean(text, n=230):
    t = re.sub(r"<[^>]+>", " ", html.unescape(text or ""))
    t = re.sub(r"\s+", " ", t).strip()
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0] + "…"


def parse_feed(data):
    """Lê RSS/Atom e devolve título, link, data, resumo e fonte (quando o feed informa)."""
    root = ET.fromstring(data)
    rows = []
    for item in root.iter():
        if item.tag.split("}")[-1] not in ("item", "entry"):
            continue
        d = {"title": "", "url": "", "date": "", "summary": "", "source": ""}
        for ch in item:
            tag = ch.tag.split("}")[-1]
            if tag == "title":
                d["title"] = (ch.text or "").strip()
            elif tag == "link" and not d["url"]:
                d["url"] = ch.attrib.get("href", "") or (ch.text or "").strip()
            elif tag in ("pubDate", "published", "updated", "date") and not d["date"]:
                d["date"] = (ch.text or "").strip()
            elif tag in ("description", "summary") and not d["summary"]:
                d["summary"] = ch.text or ""
            elif tag == "source":
                d["source"] = (ch.text or "").strip()
        if d["title"] and d["url"]:
            rows.append(d)
    return rows


def _gn_url(area_query):
    q = re.sub(r"\s+", " ", f"{GN_TERMS} {area_query} {GN_SITES} when:3d").strip()
    return "https://news.google.com/rss/search?q=" + quote(q) + "&hl=pt-BR&gl=BR&ceid=BR:pt-419"


def _fetch_feed(job):
    name, tier, url, need_filter, is_gn = job
    try:
        rows = parse_feed(get(url, timeout=12).content)
    except Exception:
        return name, None
    out = []
    for r in rows[:40]:
        title, source, summary = r["title"], r["source"] or name, _clean(r["summary"])
        if is_gn:
            if r["source"] and title.endswith(" - " + r["source"]):
                title = title[: -len(r["source"]) - 3]
            summary = ""  # o resumo do Google News é só uma lista de links
        if need_filter and not ENV_RE.search(f"{title} {summary}"):
            continue
        out.append({"title": re.sub(r"\s+", " ", title), "summary": summary, "source": source, "tier": tier, "url": r["url"], "published": parse_date(r["date"])})
    return name, out


@st.cache_data(ttl=900, show_spinner=False)
def fetch_br_news():
    """Notícias ambientais SOMENTE de fontes brasileiras, por RSS. Cada fonte falha sozinha, sem derrubar as outras."""
    jobs = [(n, t, u, f, False) for n, t, u, f in BR_FEEDS]
    jobs += [(GN_GROUP, "national", _gn_url(q), False, True) for q in GN_AREAS.values()]
    with ThreadPoolExecutor(max_workers=8) as ex:
        results = list(ex.map(_fetch_feed, jobs))
    rows, status = [], {}
    for name, items in results:
        ok, n = status.get(name, (False, 0))
        if items is not None:
            status[name] = (True, n + len(items))
            rows.extend(items)
        else:
            status[name] = (ok, n)
    df = pd.DataFrame(rows, columns=[c for c in NEWS_COLS if c != "region"])
    now = datetime.now(timezone.utc)
    if not df.empty:
        df["published"] = pd.to_datetime(df["published"], utc=True, errors="coerce")
        df = df[df["published"].notna() & (df["published"] >= pd.Timestamp(now - timedelta(days=7)))]
        df["key"] = df["title"].str.lower().str.replace(r"[^a-z0-9à-ÿ]", "", regex=True).str[:70]
        df = df.drop_duplicates("key").drop(columns="key")
        df["region"] = [classify_region(f"{t} {s}") for t, s in zip(df["title"], df["summary"])]
        df = df.sort_values("published", ascending=False).reset_index(drop=True)
    else:
        df["region"] = pd.Series(dtype=str)
    return df[NEWS_COLS], [(k, v[0], v[1]) for k, v in status.items()], now


def merge_inmet(df, inmet_rows):
    """Avisos do INMET entram como nível 'oficial' e ficam na frente da notícia de imprensa."""
    cutoff = pd.Timestamp(datetime.now(timezone.utc) - timedelta(days=7))
    extra = []
    for r in inmet_rows[:12]:
        if r.get("published") is None or pd.Timestamp(r["published"]) < cutoff:
            continue
        extra.append({"title": r["title"], "summary": "", "source": "INMET", "tier": "official", "url": r["url"], "published": pd.Timestamp(r["published"]), "region": classify_region(r["title"])})
    if not extra:
        return df
    out = pd.concat([df, pd.DataFrame(extra, columns=NEWS_COLS)], ignore_index=True)
    out["published"] = pd.to_datetime(out["published"], utc=True)
    return out.sort_values("published", ascending=False).reset_index(drop=True)


def filter_topic(df, topic):
    pattern = TOPIC_TERMS.get(topic)
    if df.empty or not pattern:
        return df
    mask = (df["title"] + " " + df["summary"]).str.contains(pattern, case=False, regex=True, na=False)
    return df[mask | (df["tier"] == "official")].reset_index(drop=True)


def pick_top(df, n=5):
    """5 manchetes do dia: uma por região primeiro (diversidade), priorizando recência, oficiais e gravidade."""
    if df.empty:
        return df
    d = df.copy()
    hours = (pd.Timestamp(datetime.now(timezone.utc)) - d["published"]).dt.total_seconds() / 3600
    d["score"] = -hours + d["tier"].map({"official": 6, "specialized": 3, "national": 0}) + d["title"].str.contains(SEVERE_RE).astype(int) * 8
    d = d.sort_values("score", ascending=False)
    first = d.drop_duplicates("region").head(n)
    rest = d[~d.index.isin(first.index)].head(max(0, n - len(first)))
    return pd.concat([first, rest]).sort_values("score", ascending=False).head(n)


def fmt_dt(ts):
    if ts is None or pd.isna(ts):
        return ""
    return (pd.Timestamp(ts) - pd.Timedelta(hours=3)).strftime("%d/%m/%Y · %H:%M")


@st.cache_data(ttl=300, show_spinner=False)
def fetch_inmet():
    for url in ["https://apiprevmet3.inmet.gov.br/avisos/rss", "https://alertas2.inmet.gov.br/alt_rss.xml"]:
        try:
            return parse_rss(get(url, timeout=12).content)[:30], url, None
        except Exception:
            continue
    return [], None, "Feed de avisos não respondeu"


@st.cache_data(ttl=900, show_spinner=False)
def fetch_firms_area(map_key, source, day_range):
    """Busca detecções FIRMS para o retângulo que cobre o Brasil (CSV)."""
    area = "-74,-34,-34,6"  # west,south,east,north
    url = (
        "https://firms.modaps.eosdis.nasa.gov/api/area/csv/"
        f"{map_key}/{source}/{area}/{day_range}"
    )
    response = get(url, timeout=45)
    from io import StringIO
    frame = pd.read_csv(StringIO(response.text))
    return frame


def _norm(text):
    return "".join(c for c in unicodedata.normalize("NFD", (text or "").strip().lower()) if unicodedata.category(c) != "Mn")


# ---------------------------------------------------------------------
# Território: hexágonos de ≈25 km sobre focos de calor (INPE) + sinais
# ---------------------------------------------------------------------
_R_KM = 6371.0
_LON0 = -54.0
_HEX_S = 25.0 / (3 ** 0.5)  # raio do hexágono (km): 25 km de lado a lado
BIOME_COLORS = {"amazonia": [46, 160, 90], "cerrado": [217, 166, 52], "mata atlantica": [64, 150, 220], "caatinga": [226, 120, 70], "pampa": [160, 120, 220], "pantanal": [64, 200, 200]}
UF_NAMES = {
    "AC": ["Acre"], "AL": ["Alagoas"], "AP": ["Amapá"], "AM": ["Amazonas"], "BA": ["Bahia"], "CE": ["Ceará"], "DF": ["Distrito Federal", "Brasília"],
    "ES": ["Espírito Santo"], "GO": ["Goiás"], "MA": ["Maranhão"], "MT": ["Mato Grosso"], "MS": ["Mato Grosso do Sul"], "MG": ["Minas Gerais"],
    "PA": ["Pará"], "PB": ["Paraíba"], "PR": ["Paraná"], "PE": ["Pernambuco"], "PI": ["Piauí"], "RJ": ["Rio de Janeiro"], "RN": ["Rio Grande do Norte"],
    "RS": ["Rio Grande do Sul"], "RO": ["Rondônia"], "RR": ["Roraima"], "SC": ["Santa Catarina"], "SP": ["São Paulo"], "SE": ["Sergipe"], "TO": ["Tocantins"],
}
_UF_PATTERNS = sorted([(n, uf) for uf, ns in UF_NAMES.items() for n in ns], key=lambda x: -len(x[0]))
_UF_BY_NAME = {_norm(n): uf for uf, ns in UF_NAMES.items() for n in ns}


def uf_mentions(text):
    """Conjunto de UFs citadas num texto (nomes de estado; case sensitive para evitar 'para' e 'acre')."""
    found = set()
    for name, uf in _UF_PATTERNS:
        text, n = re.subn(r"(?<![\wÀ-ÿ])" + re.escape(name) + r"(?![\wÀ-ÿ])", " ", text)
        if n:
            found.add(uf)
    return found


def _to_xy(lat, lon):
    la, lo = np.radians(lat), np.radians(np.asarray(lon) - _LON0)
    return _R_KM * lo * np.cos(la), _R_KM * la


def _from_xy(x, y):
    la = y / _R_KM
    return np.degrees(la), np.degrees(x / (_R_KM * np.cos(la))) + _LON0


def _hex_cell(x, y):
    """Coordenadas axiais (pointy-top) com arredondamento cúbico."""
    qf = (3 ** 0.5 / 3 * x - y / 3) / _HEX_S
    rf = (2 / 3 * y) / _HEX_S
    sf = -qf - rf
    q, r, s = np.round(qf), np.round(rf), np.round(sf)
    dq, dr, ds = abs(q - qf), abs(r - rf), abs(s - sf)
    fix_q = (dq > dr) & (dq > ds)
    fix_r = (~fix_q) & (dr > ds)
    q = np.where(fix_q, -r - s, q)
    r = np.where(fix_r, -q - s, r)
    return q.astype(int), r.astype(int)


def _hex_poly(q, r):
    cx = _HEX_S * 3 ** 0.5 * (q + r / 2)
    cy = _HEX_S * 1.5 * r
    pts = []
    for k in range(6):
        a = np.radians(60 * k + 30)
        la, lo = _from_xy(cx + _HEX_S * np.cos(a), cy + _HEX_S * np.sin(a))
        pts.append([round(float(lo), 4), round(float(la), 4)])
    la, lo = _from_xy(cx, cy)
    return pts, float(la), float(lo)


def _norm_fire_cols(df):
    df = df.copy()
    df.columns = [str(c).strip().lower() for c in df.columns]
    want = {"lat": ["lat", "latitude"], "lon": ["lon", "longitude"], "bioma": ["bioma"], "estado": ["estado"], "municipio": ["municipio"],
            "risco": ["risco_fogo", "riscofogo"], "seca": ["numero_dias_sem_chuva", "dias_sem_chuva"], "frp": ["frp"]}
    out = pd.DataFrame(index=df.index)
    for key, cands in want.items():
        col = next((c for c in cands if c in df.columns), None)
        out[key] = df[col] if col else (np.nan if key in ("risco", "seca", "frp") else "")
    for k in ("lat", "lon", "risco", "seca", "frp"):
        out[k] = pd.to_numeric(out[k], errors="coerce")
    out.loc[out["risco"] < 0, "risco"] = np.nan
    out.loc[out["seca"] < 0, "seca"] = np.nan
    out["seca"] = out["seca"].clip(upper=60)
    for k in ("bioma", "estado", "municipio"):
        out[k] = out[k].fillna("").astype(str).str.strip()
    out = out.dropna(subset=["lat", "lon"])
    return out[(out["lat"].between(-34.5, 6)) & (out["lon"].between(-74.5, -33.5))]


def _inpe_day(d):
    from io import StringIO
    url = f"https://dataserver-coids.inpe.br/queimadas/queimadas/focos/csv/diario/Brasil/focos_diario_br_{d:%Y%m%d}.csv"
    try:
        return _norm_fire_cols(pd.read_csv(StringIO(get(url, timeout=60).text)))
    except Exception:
        return None


@st.cache_data(ttl=3600, show_spinner=False)
def fetch_territory(days, firms_key=""):
    """Focos de calor (INPE, dias completos) agregados em hexágonos de ≈25 km. Cada passo falha sozinho."""
    today = datetime.now(timezone.utc).date()
    dates = [today - timedelta(days=i) for i in range(1, days + 1)]
    with ThreadPoolExecutor(max_workers=5) as ex:
        frames = [f for f in ex.map(_inpe_day, dates) if f is not None and not f.empty]
    source = "INPE"
    if not frames and firms_key:  # reserva: NASA FIRMS (sem bioma/município)
        try:
            raw = fetch_firms_area(firms_key, "VIIRS_SNPP_NRT", min(days, 5))
            frames = [_norm_fire_cols(raw)]
            source = "NASA FIRMS"
        except Exception:
            frames = []
    if not frames:
        return pd.DataFrame(), {}, source, True
    df = pd.concat(frames, ignore_index=True)
    x, y = _to_xy(df["lat"].values, df["lon"].values)
    df["q"], df["r"] = _hex_cell(x, y)

    def dominant(col):
        g = df[df[col] != ""].groupby(["q", "r", col]).size().reset_index(name="c").sort_values("c", ascending=False).drop_duplicates(["q", "r"])
        return g.set_index(["q", "r"])[col]

    agg = df.groupby(["q", "r"]).agg(n=("lat", "size"), frp=("frp", "sum"), risco=("risco", "mean"), seca=("seca", "mean")).reset_index()
    for col in ("bioma", "estado", "municipio"):
        agg = agg.join(dominant(col).rename(col), on=["q", "r"])
        agg[col] = agg[col].fillna("")
    agg["bkey"] = agg["bioma"].map(_norm)
    polys, lats, lons = [], [], []
    for q, r in zip(agg["q"], agg["r"]):
        p, la, lo = _hex_poly(int(q), int(r))
        polys.append(p); lats.append(la); lons.append(lo)
    agg["poly"], agg["lat"], agg["lon"] = polys, lats, lons
    agg["hid"] = agg["q"].astype(str) + "_" + agg["r"].astype(str)
    agg = agg.sort_values("n", ascending=False).reset_index(drop=True)

    total = int(len(df))
    biome_counts = df["bioma"].map(_norm).replace("", np.nan).dropna().value_counts()
    state_counts = df["estado"].replace("", np.nan).dropna().value_counts()
    summary = {
        "total": total, "hexes": int(len(agg)), "days": days,
        "biomes": {k: int(v) for k, v in biome_counts.items()},
        "top_state": (state_counts.index[0] if len(state_counts) else ""), "top_state_n": int(state_counts.iloc[0]) if len(state_counts) else 0,
        "mean_dry": float(df["seca"].mean()) if df["seca"].notna().any() else None,
        "mean_risk": float(df["risco"].mean()) if df["risco"].notna().any() else None,
    }
    return agg, summary, source, False


def _ramp(t, stops):
    t = max(0.0, min(1.0, float(t)))
    seg = t * (len(stops) - 1)
    i = min(int(seg), len(stops) - 2)
    f = seg - i
    a, b = stops[i], stops[i + 1]
    return [int(a[k] + (b[k] - a[k]) * f) for k in range(3)]


_FIRE_RAMP = [(255, 224, 80), (255, 150, 40), (214, 40, 40), (120, 10, 40)]
_RISK_RAMP = [(99, 221, 160), (245, 200, 80), (214, 40, 40)]
_DRY_RAMP = [(65, 199, 232), (245, 184, 74), (190, 70, 40)]


def hex_layer_data(hexes, lens, L_terr, biome_label):
    """Cor, altura e dica de cada hexágono conforme a lente escolhida."""
    if hexes.empty:
        return []
    rows = []
    nmax = max(1, int(hexes["n"].max()))
    for h in hexes.itertuples(index=False):
        if lens == "fire":
            col = _ramp(np.log1p(h.n) / np.log1p(nmax), _FIRE_RAMP)
        elif lens == "risk":
            col = _ramp(h.risco if pd.notna(h.risco) else 0, _RISK_RAMP) if pd.notna(h.risco) else [90, 100, 100]
        elif lens == "dry":
            col = _ramp(h.seca / 40 if pd.notna(h.seca) else 0, _DRY_RAMP) if pd.notna(h.seca) else [90, 100, 100]
        elif lens == "biome":
            col = BIOME_COLORS.get(h.bkey, [150, 150, 150])
        else:  # signals: hexágonos viram contexto discreto
            col = _ramp(np.log1p(h.n) / np.log1p(nmax), _FIRE_RAMP)
        alpha = 70 if lens == "signals" else 215
        label = biome_label.get(h.bkey, h.bioma)
        rows.append({"hid": h.hid, "poly": h.poly, "color": col + [alpha], "elev": 0 if lens == "signals" else float(h.n) ** 0.75 * 2600,
                     "tip": L_terr["tip"].format(n=int(h.n), b=label or "—") + (f"\n{h.municipio.title()} / {h.estado.title()}" if h.municipio else "")})
    return rows


def supabase_client():
    """Cliente por sessão. Use somente SUPABASE_ANON_KEY, nunca service_role."""
    if create_client is None:
        return None
    if "supabase_client" in st.session_state:
        return st.session_state["supabase_client"]
    try:
        url = st.secrets["SUPABASE_URL"]
        key = st.secrets.get("SUPABASE_ANON_KEY", st.secrets.get("SUPABASE_KEY"))
        if not url or not key:
            return None
        client = create_client(url, key)
        st.session_state["supabase_client"] = client
        return client
    except Exception:
        return None


def admin_email():
    try:
        return str(st.secrets["ADMIN_EMAIL"]).strip().lower()
    except Exception:
        return ""


def is_admin():
    user = st.session_state.get("admin_user")
    return bool(user and str(user.get("email", "")).lower() == admin_email() and admin_email())


def load_events(public_only=True):
    client = supabase_client()
    if client is None:
        return [], "Supabase não configurado"
    try:
        query = client.table("environmental_events").select("*").order("event_date", desc=True)
        if public_only:
            query = query.eq("published", True)
        return query.execute().data or [], None
    except Exception as exc:
        return [], str(exc)


def video_embed(url):
    url = (url or "").strip()
    if not url:
        return False
    if "youtube.com" in url or "youtu.be" in url or "vimeo.com" in url:
        st.video(url)
        return True
    st.markdown(f"[Abrir vídeo externo ↗]({safe(url)})")
    return True


REGION_COLORS = {"Amazônia": "#63dda0", "Pantanal": "#41c7e8", "Centro-Oeste": "#f5b84a", "Sudeste": "#ff7a59", "Sul": "#a78bfa", "Nordeste": "#f472b6"}


def metric(label, value, note, color="#63dda0"):
    st.markdown(f'<div class="kpi" style="--c:{color}"><div class="l">{safe(label)}</div><div class="v"{' style="font-size:clamp(22px,2.2vw,30px);line-height:1.2"' if len(str(value)) > 7 else ""}>{safe(str(value))}</div><div class="n">{safe(note)}</div></div>', unsafe_allow_html=True)


def rname(key):
    return L["regions"].get(key, key)


def rfocus(text):
    return " · ".join(L["terms"].get(t.strip(), t.strip()) for t in text.split("·"))


def region_points():
    return [{"kind": "region", "name": rname(r.name), "sub": r.state, "detail": rfocus(r.focus), "url": "", "color": REGION_COLORS[r.name], "emoji": "", "lat": r.lat, "lon": r.lon} for r in REGIONS.itertuples(index=False)]


def event_points(events):
    """Eventos do caderno viram pontos no mapa. Sem UF válida, o evento não aparece (retorna a contagem)."""
    pts, missing = [], 0
    for e in events:
        uf = (e.get("state") or "").strip().upper()
        if uf not in UF_CENTROIDS:
            missing += 1
            continue
        city = (e.get("city") or "").strip()
        cap = CAPITALS.get(_norm(city))
        if cap and cap[0] == uf:
            lat, lon = cap[1], cap[2]
        else:
            lat, lon = UF_CENTROIDS[uf]
            h = int(hashlib.md5((_norm(city) or str(e.get("id", ""))).encode()).hexdigest()[:8], 16)
            lat += ((h % 1000) / 1000 - .5) * 1.6
            lon += (((h // 1000) % 1000) / 1000 - .5) * 1.6
        summary = (e.get("summary") or "").strip()
        event_type = e.get("event_type") or "Outro"
        pts.append({"kind": "event", "cat": event_type, "name": e.get("title") or "—", "sub": f"{city + ' / ' if city else ''}{uf} · {event_type} · {e.get('event_date') or ''}",
                    "detail": summary if len(summary) <= 320 else summary[:320].rsplit(" ", 1)[0] + "…", "url": e.get("source_url") or "",
                    "color": EVENT_COLORS.get(event_type, EVENT_COLORS["Outro"]), "emoji": EVENT_EMOJI.get(event_type, "📍"), "lat": round(lat, 3), "lon": round(lon, 3)})
    return pts, missing


def news_points(news_df):
    """Notícias brasileiras viram pontos por cidade quando citada; senão, pelo centróide da região."""
    if news_df is None or news_df.empty:
        return []
    region_centroids = {r.name: (r.lat, r.lon) for r in REGIONS.itertuples(index=False)}
    city_terms = sorted(CAPITALS.items(), key=lambda x: -len(x[0]))
    out = []
    for row in news_df.head(40).itertuples(index=False):
        text = _norm(f"{row.title} {row.summary}")
        lat = lon = None
        place = ""
        for city, (_, cla, clo) in city_terms:
            if re.search(r"(?<![a-z])" + re.escape(city) + r"(?![a-z])", text):
                lat, lon, place = cla, clo, city.title()
                break
        if lat is None:
            lat, lon = region_centroids.get(row.region, (None, None))
            place = row.region
        if lat is None:
            continue
        color = NEWS_REGION_COLORS.get(row.region, NEWS_REGION_COLORS["Nacional"])
        out.append({"kind": "news", "cat": "Notícias", "name": row.title or "—", "sub": f"{row.source} · {place}",
                    "detail": row.summary or "", "url": row.url or "", "color": color, "emoji": "", "lat": round(lat, 3), "lon": round(lon, 3)})
    return out


GLOBE_TEMPLATE = """<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>
html,body{margin:0;background:transparent;overflow:hidden;font-family:Manrope,Arial,sans-serif}
#g{width:100%;height:100vh}
#legend{position:absolute;top:8px;left:10px;right:10px;display:flex;gap:12px;flex-wrap:wrap;font:700 12px Arial,sans-serif;color:#e6f7ec;text-shadow:0 0 4px #000,0 0 8px #000;pointer-events:none}
#legend i{display:inline-block;width:12px;height:12px;border-radius:50%;margin-right:6px;vertical-align:-1px}
#tip{position:absolute;left:10px;bottom:8px;right:10px;color:#b4cdbf;font:13px Arial,sans-serif;text-shadow:0 0 4px #000;pointer-events:none}
#panel{display:none;position:absolute;left:8px;right:8px;bottom:34px;max-width:460px;background:rgba(9,22,16,.97);border:2px solid #63dda0;border-radius:14px;padding:13px 16px;color:#edf8f0;font:15px/1.45 Manrope,Arial,sans-serif;box-shadow:0 8px 30px rgba(0,0,0,.6)}
#panel .x{position:absolute;top:4px;right:12px;font-size:26px;color:#9fb8a9;cursor:pointer;line-height:1.2}
#panel .t{font-weight:800;font-size:17px;padding-right:26px}
#panel .m{color:#9fd8b6;font:12.5px monospace;margin:5px 0 7px}
#panel .s{font-size:14.5px;color:#d3e8db}
#panel a{display:inline-block;margin-top:9px;color:#8bf0b6;font-weight:700;text-decoration:none;font-size:15px}
</style></head><body dir="__DIR__"><div id="g"></div><div id="legend"></div><div id="tip"></div><div id="panel"></div>
<script src="https://cdn.jsdelivr.net/npm/globe.gl@2.45.3/dist/globe.gl.min.js"></script>
<script>
const P = __DATA__, LB = __LBL__;
const mob = Math.min(window.innerWidth, 900) < 640;
const el = document.getElementById('g'), panel = document.getElementById('panel');
document.getElementById('tip').textContent = LB.note;
const lg = document.getElementById('legend');
(LB.legend || []).forEach(([c, t]) => { const s = document.createElement('span'); const i = document.createElement('i'); i.style.background = c; s.appendChild(i); s.appendChild(document.createTextNode(t)); lg.appendChild(s); });
function showPanel(d) {
  if (typeof ctl !== 'undefined') { ctl.autoRotate = false; window.setTimeout(() => { ctl.autoRotate = true; }, 4500); }
  panel.innerHTML = ''; panel.style.borderColor = d.color;
  const x = document.createElement('span'); x.className = 'x'; x.textContent = '×'; x.onclick = () => { panel.style.display = 'none'; }; panel.appendChild(x);
  const t = document.createElement('div'); t.className = 't'; t.textContent = (d.emoji ? d.emoji + ' ' : '') + d.name; panel.appendChild(t);
  if (d.sub) { const m = document.createElement('div'); m.className = 'm'; m.textContent = d.sub; panel.appendChild(m); }
  if (d.detail) { const s = document.createElement('div'); s.className = 's'; s.textContent = d.detail; panel.appendChild(s); }
  if (d.url && /^https?:\\/\\//i.test(d.url)) { const a = document.createElement('a'); a.href = d.url; a.target = '_blank'; a.rel = 'noopener'; a.textContent = LB.open; panel.appendChild(a); }
  panel.style.display = 'block';
  world.pointOfView({lat: d.lat - 6, lng: d.lon, altitude: 1.5}, 700);
}
const world = Globe()(el)
  .backgroundColor('rgba(0,0,0,0)')
  .globeImageUrl('https://cdn.jsdelivr.net/npm/three-globe@2.45.7/example/img/earth-blue-marble.jpg')
  .bumpImageUrl('https://cdn.jsdelivr.net/npm/three-globe@2.45.7/example/img/earth-topology.png')
  .atmosphereColor('#63dda0').atmosphereAltitude(0.22)
  .pointsData(P).pointLat('lat').pointLng('lon').pointColor('color')
  .pointAltitude(d => d.kind === 'event' ? 0.045 : 0.028).pointRadius(d => d.kind === 'event' ? 1.15 : 0.85)
  .onPointClick(showPanel)
  .htmlElementsData(P.filter(d => d.kind === 'region')).htmlLat('lat').htmlLng('lon').htmlAltitude(0.05)
  .htmlElement(d => {
    const e = document.createElement('div');
    e.style.cssText = 'pointer-events:auto;cursor:pointer;white-space:nowrap;text-align:center;padding:6px';
    e.textContent = d.name; e.style.cssText += ';color:#fff;font:700 ' + (mob ? '15px' : '13px') + ' Arial,sans-serif;text-shadow:0 0 4px #000,0 0 8px #000;transform:translate(-50%,-150%)';
    e.addEventListener('click', ev => { ev.stopPropagation(); showPanel(d); });
    return e;
  })
  .onGlobeClick(() => { panel.style.display = 'none'; });
fetch('https://raw.githubusercontent.com/vasturiano/globe.gl/master/example/datasets/ne_110m_admin_0_countries.geojson')
    .then(r => r.json()).then(g => {
    world.polygonsData(g.features.filter(f => f.properties.ISO_A3 === 'BRA' || f.properties.ADM0_A3 === 'BRA'))
      .polygonCapColor(() => 'rgba(99,221,160,0.32)').polygonSideColor(() => 'rgba(99,221,160,0.15)')
      .polygonStrokeColor(() => '#8bf0b6').polygonAltitude(0.012)
      .onPolygonClick(() => { ctl.autoRotate = false; world.pointOfView({lat:-14,lng:-52,altitude:1.15},900); window.setTimeout(() => { ctl.autoRotate = true; }, 5000); });
  }).catch(() => {});
world.pointOfView({lat: -14, lng: -52, altitude: mob ? 2.0 : 1.7}, 0);
const ctl = world.controls(); ctl.enableZoom = true; ctl.minDistance = 115; ctl.maxDistance = 430; ctl.autoRotate = true; ctl.autoRotateSpeed = 0.35;
function fit() { world.width(el.clientWidth).height(el.clientHeight); }
window.addEventListener('resize', fit); fit();
</script></body></html>"""


def globe_html(points):
    """Globo 3D clicável: regiões, eventos do caderno e notícias brasileiras."""
    g = L["globe"]
    data = json.dumps(points, ensure_ascii=False).replace("</", "<\\/")
    legend = [["#63dda0", g["reg"]]] + [[EVENT_COLORS[t], t] for t in EVENT_TYPES] + [[NEWS_REGION_COLORS["Nacional"], "Notícias"]]
    labels = json.dumps({"note": g["note"], "open": g["open"], "legend": legend}, ensure_ascii=False).replace("</", "<\\/")
    return GLOBE_TEMPLATE.replace("__DATA__", data).replace("__LBL__", labels).replace("__DIR__", "rtl" if LANG == "ar" else "ltr")


def news_charts(df):
    """Gráficos com as notícias reais coletadas por RSS (dia e fontes)."""
    if df.empty:
        st.info(L["msg"]["no_data"])
        return
    frame = df[df["tier"] != "official"].copy()
    if frame.empty:
        st.info(L["msg"]["no_data"])
        return
    frame["day"] = (frame["published"] - pd.Timedelta(hours=3)).dt.date
    base = dict(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=dict(color="#c9ddd0", family="Manrope, Arial, sans-serif", size=13), margin=dict(l=8, r=8, t=8, b=8), height=270)
    c1, c2 = st.columns(2)
    with c1:
        st.markdown(f'<div class="section-label">{safe(L["sec"][3])}</div>', unsafe_allow_html=True)
        days = frame.groupby("day").size().sort_index()
        fig = go.Figure(go.Bar(x=[d.strftime("%d/%m") for d in days.index], y=list(days.values), marker=dict(color="#63dda0", line=dict(color="#8bf0b6", width=1))))
        fig.update_layout(**base, xaxis=dict(gridcolor="rgba(255,255,255,.05)"), yaxis=dict(gridcolor="rgba(255,255,255,.08)"))
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    with c2:
        st.markdown(f'<div class="section-label">{safe(L["sec"][4])}</div>', unsafe_allow_html=True)
        top = frame["source"].value_counts().head(6).sort_values()
        fig2 = go.Figure(go.Bar(x=list(top.values), y=list(top.index), orientation="h", marker=dict(color="#41c7e8", line=dict(color="#8be4f6", width=1))))
        fig2.update_layout(**base, xaxis=dict(gridcolor="rgba(255,255,255,.08)"), yaxis=dict(automargin=True))
        st.plotly_chart(fig2, use_container_width=True, config={"displayModeBar": False})


def news_card(row, rank=None):
    N = L["news"]
    col = TIER_COLORS[row.tier]
    tier_label = N["tiers"][TIER_ORDER.index(row.tier)]
    region = N["regs"][NEWS_REGIONS.index(row.region)] if row.region in NEWS_REGIONS else ""
    summary = f'<div class="nw-sum">{safe(row.summary)}</div>' if row.summary else ""
    link = f'<a class="nw-link" href="{safe(row.url)}" target="_blank" rel="noopener">{safe(N["read"])}</a>' if str(row.url).startswith("http") else ""
    body = (f'<span class="nw-tier">{safe(tier_label)}</span><span class="nw-reg">{safe(region.upper())}</span>'
            f'<div class="nw-t">{safe(row.title)}</div>{summary}<div class="nw-meta">{safe(row.source)} · {safe(fmt_dt(row.published))}</div>{link}')
    if rank:
        body = f'<div class="top-n" style="--c:{col}"><div class="n">{rank}</div><div style="flex:1">{body}</div></div>'
    st.markdown(f'<div class="nw-card" style="--c:{col}">{body}</div>', unsafe_allow_html=True)


def render_news(df, limit=8):
    if df.empty:
        st.info(L["msg"]["no_news"])
        return
    for row in df.head(limit).itertuples(index=False):
        news_card(row)


def render_public_events(events):
    if not events:
        st.info(L["msg"]["no_events"])
        return
    for event in events:
        st.markdown(f"<div class='event-box'><h3>{safe(event.get('title'))}</h3><div class='muted'>{safe(event.get('event_type'))} · {safe(event.get('city'))} / {safe(event.get('state'))} · {safe(event.get('event_date'))}</div><p>{safe(event.get('summary'))}</p></div>", unsafe_allow_html=True)
        if event.get("source_url"):
            st.markdown(f"[Abrir fonte ou notícia ↗]({event['source_url']})")
        if event.get("video_url"):
            video_embed(event["video_url"])
        st.markdown("---")


def _flash(kind, msg):
    st.session_state["mg_flash"] = (kind, msg)


def _db_write(client, eid, action, payload=None):
    """Atualiza ou exclui um registro. Se o Supabase não alterar nenhuma linha, avisa (políticas RLS não aplicadas)."""
    try:
        table = client.table("environmental_events")
        res = table.update(payload).eq("id", eid).execute() if action == "update" else table.delete().eq("id", eid).execute()
        if getattr(res, "data", None):
            _flash("ok", "Visibilidade atualizada." if payload and set(payload) == {"published"} else ("Registro excluído." if action == "delete" else "Alterações salvas."))
        else:
            _flash("warn", "O Supabase não alterou nenhuma linha. Rode novamente o arquivo supabase_schema.sql no SQL Editor (políticas de update/delete).")
    except Exception as exc:
        _flash("err", f"Não foi possível concluir: {exc}")
    st.rerun()


def render_event_manager(client, events):
    st.subheader("Gerenciar registros")
    flash = st.session_state.pop("mg_flash", None)
    if flash:
        {"ok": st.success, "warn": st.warning, "err": st.error}[flash[0]](flash[1])
    f1, f2 = st.columns([2, 1])
    q = f1.text_input("Buscar por título ou cidade", key="mg_q").strip().lower()
    status = f2.selectbox("Mostrar", ["Todos", "Publicados", "Ocultos"], key="mg_status")
    shown = [e for e in events
             if (not q or q in (e.get("title") or "").lower() or q in (e.get("city") or "").lower())
             and (status == "Todos" or (status == "Publicados") == bool(e.get("published")))]
    st.caption(f"{len(shown)} de {len(events)} registros")
    for e in shown:
        eid, pub = e["id"], bool(e.get("published"))
        with st.expander(f"{'🟢 PUBLICADO' if pub else '⚪ OCULTO'} · {e.get('title') or '(sem título)'} · {e.get('event_date') or ''}"):
            b1, b2 = st.columns(2)
            if b1.button("🙈 Ocultar do público" if pub else "👁️ Publicar", key=f"tg_{eid}", use_container_width=True):
                _db_write(client, eid, "update", {"published": not pub})
            with b2:
                sure = st.checkbox("Confirmo a exclusão definitiva", key=f"sure_{eid}")
                if st.button("🗑️ Excluir", key=f"del_{eid}", disabled=not sure, use_container_width=True):
                    _db_write(client, eid, "delete")
            with st.form(f"edit_{eid}"):
                title = st.text_input("Título *", value=e.get("title") or "")
                types = EVENT_TYPES if e.get("event_type") in EVENT_TYPES or not e.get("event_type") else EVENT_TYPES + [e["event_type"]]
                etype = st.selectbox("Categoria", types, index=types.index(e["event_type"]) if e.get("event_type") in types else 0)
                c1, c2, c3 = st.columns(3)
                city = c1.text_input("Cidade", value=e.get("city") or "")
                uf = c2.text_input("UF (posiciona o ponto no mapa)", value=e.get("state") or "", max_chars=2).upper()
                try:
                    dflt = pd.to_datetime(e.get("event_date")).date()
                except Exception:
                    dflt = datetime.now().date()
                edate = c3.date_input("Data do evento", value=dflt)
                summary = st.text_area("Resumo", value=e.get("summary") or "")
                surl = st.text_input("Link da notícia ou fonte", value=e.get("source_url") or "")
                vurl = st.text_input("Link do vídeo (YouTube ou Vimeo)", value=e.get("video_url") or "")
                published = st.checkbox("Publicado", value=pub)
                if st.form_submit_button("SALVAR ALTERAÇÕES"):
                    if not title.strip():
                        st.error("O título é obrigatório.")
                    else:
                        _db_write(client, eid, "update", {"title": title.strip(), "event_type": etype, "city": city.strip(), "state": uf.strip(),
                                                          "event_date": edate.isoformat(), "summary": summary.strip(), "source_url": surl.strip() or None,
                                                          "video_url": vurl.strip() or None, "published": published})


def render_admin():
    st.markdown('<div class="section-label">PRIVATE ADMINISTRATION</div>', unsafe_allow_html=True)
    client = supabase_client()
    if client is None:
        st.error("Supabase não está configurado. Adicione SUPABASE_URL, SUPABASE_ANON_KEY e ADMIN_EMAIL nos Secrets do Streamlit.")
        return
    if not is_admin():
        with st.form("admin_login"):
            email = st.text_input("E-mail administrativo")
            password = st.text_input("Senha", type="password")
            submit = st.form_submit_button("ENTRAR")
        if submit:
            if email.strip().lower() != admin_email():
                st.error("E-mail não autorizado.")
            else:
                try:
                    result = client.auth.sign_in_with_password({"email": email.strip(), "password": password})
                    user = result.user
                    st.session_state["admin_user"] = {"id": user.id, "email": user.email}
                    st.success("Login realizado.")
                    st.rerun()
                except Exception:
                    st.error("Não foi possível entrar. Confira o e-mail, a senha e se o usuário foi criado no Supabase Auth.")
        return

    st.success(f"Sessão administrativa: {st.session_state['admin_user']['email']}")
    if st.button("SAIR"):
        try:
            client.auth.sign_out()
        except Exception:
            pass
        st.session_state.pop("admin_user", None)
        st.rerun()

    with st.form("event_form", clear_on_submit=True):
        st.subheader("Cadastrar acontecimento")
        title = st.text_input("Título do evento *")
        event_type = st.selectbox("Categoria", EVENT_TYPES)
        c1, c2, c3 = st.columns(3)
        city = c1.text_input("Cidade")
        state = c2.text_input("UF (posiciona o ponto no mapa)", max_chars=2).upper()
        event_date = c3.date_input("Data do evento")
        summary = st.text_area("Resumo")
        source_url = st.text_input("Link da notícia ou fonte")
        video_url = st.text_input("Link do vídeo YouTube ou Vimeo (opcional)")
        published = st.checkbox("Publicar imediatamente", value=True)
        submit = st.form_submit_button("SALVAR EVENTO")

    if submit:
        if not title.strip():
            st.error("O título é obrigatório.")
        else:
            try:
                payload = {"title": title.strip(), "event_type": event_type, "city": city.strip(), "state": state.strip(), "event_date": event_date.isoformat(), "summary": summary.strip(), "source_url": source_url.strip() or None, "video_url": video_url.strip() or None, "published": published, "created_by": st.session_state["admin_user"]["id"]}
                client.table("environmental_events").insert(payload).execute()
                st.success("Evento salvo no Supabase.")
                st.rerun()
            except Exception as exc:
                st.error(f"Não foi possível salvar o evento: {exc}")

    events, error = load_events(public_only=False)
    if error:
        st.warning(error)
    elif events:
        render_event_manager(client, events)
    else:
        st.info("Nenhum registro ainda.")


with st.sidebar:
    st.markdown('<div class="kicker">BRAZIL · ENVIRONMENTAL INTELLIGENCE</div>', unsafe_allow_html=True)
    st.markdown('<div class="brand">🇧🇷 ANHANGA SIGNAL</div>', unsafe_allow_html=True)
    page = st.radio("SIGNAL ROUTER", PAGES, format_func=lambda k: L["nav"][k], label_visibility="collapsed")
    st.markdown("---")
    st.caption(L["msg"]["side1"])
    st.caption(L["msg"]["side2"])

# Seletor de idioma (10 idiomas) no topo da página
try:
    _pick = st.pills(L["msg"]["lang"], CODES, selection_mode="single", default=LANG, format_func=lambda c: FLAGS[c], key="lang_pick", label_visibility="collapsed")
except AttributeError:  # versões antigas do Streamlit sem st.pills
    _pick = st.radio(L["msg"]["lang"], CODES, index=CODES.index(LANG), format_func=lambda c: FLAGS[c], horizontal=True, key="lang_pick", label_visibility="collapsed")
if _pick and _pick != LANG:
    st.session_state.lang = _pick
    st.query_params["lang"] = _pick
    st.rerun()

st.markdown(f'<span class="live-pill"><i></i>{safe(L["msg"]["live"])}</span> &nbsp; <span class="kicker">BRAZIL · SOUTH AMERICA · CLIMATE EVENTS</span>', unsafe_allow_html=True)
st.markdown(f'<div class="hero">{safe(L["title"][page])}</div>', unsafe_allow_html=True)
st.markdown(f'<div class="sub">{safe(L["sub"][page])}</div>', unsafe_allow_html=True)
st.markdown("")

with st.expander(L["filt"][0], expanded=False):
    topic = st.selectbox(L["filt"][1], TOPIC_KEYS, format_func=lambda k: L["topics"][k])
    refresh = st.button(L["filt"][2])

if refresh:
    fetch_br_news.clear()
    fetch_inmet.clear()
with st.spinner(L["filt"][3]):
    news_raw, news_status, fetched_at = fetch_br_news()
    inmet_rows, inmet_url, inmet_error = fetch_inmet()
st.session_state["last_fetch"] = (pd.Timestamp(fetched_at) - pd.Timedelta(hours=3)).strftime("%d/%m/%Y %H:%M BRT")
news = filter_topic(merge_inmet(news_raw, inmet_rows), topic)
public_events, events_error = load_events(public_only=True)

if page == "Overview":
    a_, b_, c_, d_ = st.columns(4)
    kl, kn = L["kpi"]["l"], L["kpi"]["n"]
    with a_: metric(kl[0], len(REGIONS), kn[0], "#63dda0")
    with b_: metric(kl[1], len(public_events), kn[1], "#41c7e8")
    with c_: metric(kl[2], len(inmet_rows), kn[2], "#f5b84a")
    with d_: metric(kl[3], len(SOURCES), kn[3], "#a78bfa")
    st.markdown("")
    left, right = st.columns([1.25, 1])
    with left:
        st.markdown(f'<div class="section-label">{safe(L["sec"][0])} · {safe(L["sec"][6])}</div>', unsafe_allow_html=True)
        ev_pts, ev_missing = event_points(public_events)
        news_pts = news_points(news)
        try:
            components.html(globe_html(region_points() + ev_pts + news_pts), height=500)
        except Exception:
            st.iframe(globe_html(region_points() + ev_pts + news_pts), height=500)
        st.caption(L["msg"]["map_note"])
        if ev_missing:
            st.caption(L["globe"]["noloc"].format(n=ev_missing))
    with right:
        st.markdown(f'<div class="section-label">{safe(L["sec"][1])}</div>', unsafe_allow_html=True)
        st.markdown('<span class="badge official">INPE · DADOS ABERTOS</span><span class="badge official">CEMADEN · MAPA</span><span class="badge official">INMET · AVISOS</span>', unsafe_allow_html=True)
        if inmet_error: st.warning(L["msg"]["inmet_err"])
        else: st.success(L["msg"]["inmet_ok"].format(n=len(inmet_rows)))
        st.markdown("---")
        st.markdown(f'<div class="section-label">{safe(L["sec"][2])}</div>', unsafe_allow_html=True)
        if public_events:
            render_public_events(public_events[:2])
        else:
            render_news(news[news["tier"] != "official"], 2)
    news_charts(news)
    st.markdown(f'<div class="section-label" style="margin-top:14px">{safe(L["sec"][5])}</div>', unsafe_allow_html=True)
    cols = st.columns(3)
    for i, r in enumerate(REGIONS.itertuples(index=False)):
        col = REGION_COLORS[r.name]
        chips = "".join(f'<span class="chip" style="--c:{col}">{safe(t.strip())}</span>' for t in rfocus(r.focus).split("·"))
        with cols[i % 3]:
            st.markdown(f'<div class="region-card" style="--c:{col}"><b>{safe(rname(r.name))}</b><span class="st">{safe(r.state)}</span><div>{chips}</div></div>', unsafe_allow_html=True)

elif page == "Event Radar":
    st.markdown('<div class="section-label">REGIONAL REFERENCE MAP</div>', unsafe_allow_html=True)
    reg_pts, ev_pts = region_points(), None
    ev_pts, ev_missing = event_points(public_events)
    news_pts = news_points(news)
    m = folium.Map(location=[-14.5, -52.5], zoom_start=4, tiles="OpenStreetMap", control_scale=True)
    for p in reg_pts:
        folium.CircleMarker([p["lat"], p["lon"]], radius=8, color=p["color"], fill=True, fill_color=p["color"], fill_opacity=.85,
                            tooltip=f'{p["name"]} / {p["sub"]}', popup=folium.Popup(f'<b>{safe(p["name"])}</b><br>{safe(p["detail"])}', max_width=280)).add_to(m)
    for p in ev_pts:
        link = f'<br><a href="{safe(p["url"])}" target="_blank">{safe(L["globe"]["open"])}</a>' if str(p["url"]).startswith("http") else ""
        folium.CircleMarker([p["lat"], p["lon"]], radius=7, color=p["color"], fill=True, fill_color=p["color"], fill_opacity=.95,
                            tooltip=p["name"], popup=folium.Popup(f'<b>{safe(p["name"])}</b><br><small>{safe(p["sub"])}</small><br>{safe(p["detail"])}{link}', max_width=300)).add_to(m)
    for p in news_pts:
        link = f'<br><a href="{safe(p["url"])}" target="_blank">{safe(L["globe"]["open"])}</a>' if str(p["url"]).startswith("http") else ""
        folium.CircleMarker([p["lat"], p["lon"]], radius=6, color=p["color"], fill=True, fill_color=p["color"], fill_opacity=.72,
                            tooltip=p["name"], popup=folium.Popup(f'<b>{safe(p["name"])}</b><br><small>{safe(p["sub"])}</small><br>{safe(p["detail"])}{link}', max_width=330)).add_to(m)
    st_folium(m, height=600, use_container_width=True, returned_objects=[])
    legend_html = [f'<span><i style="background:#63dda0"></i>{safe(L["globe"]["reg"])} ({len(reg_pts)})</span>']
    legend_html += [f'<span><i style="background:{EVENT_COLORS[t]}"></i>{safe(t)} ({sum(p.get("cat") == t for p in ev_pts)})</span>' for t in EVENT_TYPES]
    legend_html.append(f'<span><i style="background:{NEWS_REGION_COLORS["Nacional"]}"></i>Notícias ({len(news_pts)})</span>')
    st.markdown('<div class="legend-row">' + ''.join(legend_html) + '</div>', unsafe_allow_html=True)
    st.caption(L["msg"]["map_note"])
    if ev_missing:
        st.caption(L["globe"]["noloc"].format(n=ev_missing))

elif page == "Caderno de Eventos":
    if events_error: st.warning("Supabase ainda não está configurado. O caderno aparecerá depois que os Secrets e o SQL forem aplicados.")
    render_public_events(public_events)

elif page == "Brazil News":
    N = L["news"]
    now_utc = pd.Timestamp(datetime.now(timezone.utc))
    ok_n = sum(1 for _, ok, _ in news_status if ok) + (0 if inmet_error else 1)
    total_n = len(news_status) + 1
    media = news[news["tier"] != "official"]
    last24 = media[media["published"] >= now_utc - pd.Timedelta(hours=24)]
    covered = media["region"].nunique() if not media.empty else 0

    st.markdown(f'<span class="live-pill"><i></i>{safe(N["brief"])}</span>', unsafe_allow_html=True)
    k1, k2, k3, k4 = st.columns(4)
    with k1: metric(N["kl"][0], len(last24), N["kn"][0], "#63dda0")
    with k2: metric(N["kl"][1], covered, N["kn"][1], "#41c7e8")
    with k3: metric(N["kl"][2], ok_n, N["srcs"].format(ok=ok_n, n=total_n), "#f5b84a")
    with k4: metric(N["kl"][3], len(inmet_rows), N["kn"][3], "#a78bfa")
    st.markdown("")

    if news.empty:
        st.warning(N["none"])
    else:
        top5 = pick_top(news, 5)
        words = sum(len(f"{r.title} {r.summary}".split()) for r in top5.itertuples(index=False))
        st.markdown(f'<div class="section-label">{safe(N["top"])} · {safe(N["mins"].format(m=max(1, round(words / 180 + 1))))}</div>', unsafe_allow_html=True)
        for i, row in enumerate(top5.itertuples(index=False), 1):
            news_card(row, rank=i)

        st.markdown(f'<div class="section-label" style="margin-top:12px">{safe(N["cov"])}</div>', unsafe_allow_html=True)
        counts = media["region"].value_counts().reindex(NEWS_REGIONS).fillna(0).astype(int)
        fig = go.Figure(go.Bar(x=[int(v) for v in counts.values][::-1], y=[N["regs"][i] for i in range(6)][::-1], orientation="h",
                               marker=dict(color=[NEWS_REGION_COLORS[r] for r in NEWS_REGIONS][::-1]), text=[int(v) for v in counts.values][::-1], textposition="outside"))
        fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=dict(color="#c9ddd0", size=14), margin=dict(l=8, r=28, t=6, b=6), height=250,
                          xaxis=dict(gridcolor="rgba(255,255,255,.07)"), yaxis=dict(automargin=True))
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    st.markdown(f'<div class="section-label" style="margin-top:6px">{safe(N["reg"])}</div>', unsafe_allow_html=True)
    cnt = {r: int((news["region"] == r).sum()) for r in NEWS_REGIONS}
    fmt = lambda r: f'{N["regs"][NEWS_REGIONS.index(r)]} · {cnt[r]}'
    try:
        sel = st.pills(N["reg"], NEWS_REGIONS, selection_mode="single", default="Nacional", format_func=fmt, key="nw_region", label_visibility="collapsed")
    except AttributeError:
        sel = st.radio(N["reg"], NEWS_REGIONS, format_func=fmt, horizontal=True, key="nw_region", label_visibility="collapsed")
    sel = sel or "Nacional"
    sub = news[news["region"] == sel]
    if sub.empty:
        st.info(N["none"])
    else:
        sub = pd.concat([sub[sub["tier"] == "official"].head(3), sub[sub["tier"] != "official"]]).head(12)
        c1, c2 = st.columns(2)
        for i, row in enumerate(sub.itertuples(index=False)):
            with (c1 if i % 2 == 0 else c2):
                news_card(row)

    st.markdown(f'<div class="section-label" style="margin-top:8px">{safe(N["off"])}</div>', unsafe_allow_html=True)
    off_html = "".join(
        f'<div class="off-card"><b>{safe(k)}</b><div>{safe(OFFICIAL[k][1].get(LANG) or OFFICIAL[k][1]["en"])}</div><a href="{safe(OFFICIAL[k][0])}" target="_blank" rel="noopener">{safe(N["offlink"])}</a></div>'
        for k in OFFICIAL_BY_REGION[sel])
    st.markdown(f'<div class="off-grid">{off_html}</div>', unsafe_allow_html=True)
    st.caption(N["hint"])
    with st.expander(N["srcs"].format(ok=ok_n, n=total_n)):
        for name, ok, n in news_status:
            st.markdown(f"{'🟢' if ok else '🔴'} **{name}** · {n}")
        st.markdown(f"{'🔴' if inmet_error else '🟢'} **INMET** · {len(inmet_rows)}")

elif page == "Satellite Desk":
    st.markdown('<div class="section-label">MULTI-MISSION EARTH OBSERVATION / NOAA · NASA</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="panel" style="margin-bottom:14px">
        <div class="metric-label">EARTH OBSERVATION OPERATIONS</div>
        <div class="hero" style="font-size:clamp(25px,3vw,38px);margin-top:8px">🛰️ SATELLITE INTELLIGENCE CENTER</div>
        <div class="metric-note" style="font-size:12px;margin-top:9px">Atmosfera · focos de calor · observação global</div>
        <div class="muted" style="margin-top:8px">Três instrumentos complementares. Selecione um módulo para explorar os dados e imagens.</div>
    </div>
    """, unsafe_allow_html=True)

    tab_goes, tab_firms, tab_worldview = st.tabs([
        "🛰️ GOES-19 · ATMOSPHERE",
        "🔥 NASA FIRMS · ACTIVE FIRES",
        "🌎 NASA WORLDVIEW · GLOBAL"
    ])

    with tab_goes:
        st.markdown('<div class="section-label">LIVE SATELLITE INTELLIGENCE / NOAA · NESDIS</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="panel" style="margin-bottom:14px">
            <div class="metric-label">PRIMARY GEOSTATIONARY SATELLITE</div>
            <div class="hero" style="font-size:clamp(25px,3vw,38px);margin-top:8px">GOES-19 / GOES EAST</div>
            <div class="metric-note" style="font-size:12px;margin-top:9px">Advanced Baseline Imager (ABI) · South America · NOAA / NESDIS / STAR</div>
            <div class="muted" style="margin-top:8px">Imagens observacionais reais, com animação temporal e diferentes canais espectrais.</div>
        </div>
        """, unsafe_allow_html=True)
        c1, c2, c3 = st.columns([1.15, 1.15, 1])
        with c1:
            sector_label = st.selectbox("GEOGRAPHIC SECTOR", ["América do Sul — Sul", "América do Sul — Norte"], key="goes_sector")
        with c2:
            product_labels = {
                "GeoColor · Dia / noite": "GEOCOLOR",
                "Infravermelho · Band 13": "13",
                "Vapor d'água · Band 08": "08",
                "Visível · Band 02": "02",
            }
            product_label = st.selectbox("SPECTRAL PRODUCT", list(product_labels.keys()), key="goes_product")
        with c3:
            loop_label = st.selectbox("ANIMATION WINDOW", ["2 horas · 12 imagens", "4 horas · 24 imagens"], key="goes_loop")
        sector_code = "ssa" if sector_label == "América do Sul — Sul" else "nsa"
        band_code = product_labels[product_label]
        image_count = 12 if loop_label.startswith("2") else 24
        goes_url = ("https://www.goes.noaa.gov/sector_band.php" f"?band={band_code}&length={image_count}&sat=G19&sector={sector_code}")
        st.markdown('<div class="section-label">01 / REAL-TIME SATELLITE LOOP</div>', unsafe_allow_html=True)
        st.caption(f"GOES-19 · {sector_label} · {product_label} · {loop_label} · intervalo nominal de 10 minutos")
        components.iframe(goes_url, height=790, scrolling=True)
        st.markdown("""
        <div class="panel" style="margin-top:10px">
            <div class="metric-label">HOW TO READ THIS PRODUCT</div>
            <div class="news-title" style="margin-top:8px">GeoColor</div><div class="metric-note">Composição em cores naturais durante o dia e infravermelho multiespectral à noite.</div>
            <div class="news-title" style="margin-top:12px">Band 13 · Infrared</div><div class="metric-note">Canal infravermelho de janela, útil para observar nuvens de dia e de noite e estimar características térmicas dos topos das nuvens.</div>
            <div class="news-title" style="margin-top:12px">Band 08 · Water Vapor</div><div class="metric-note">Canal de vapor d’água em altos níveis da troposfera, útil para acompanhar umidade e padrões atmosféricos.</div>
            <div class="news-title" style="margin-top:12px">Band 02 · Visible</div><div class="metric-note">Canal visível de alta resolução; não fornece imagem iluminada durante a noite.</div>
        </div>
        """, unsafe_allow_html=True)
        sector_name = "Southern" if sector_code == "ssa" else "Northern"
        st.markdown("**SATELLITE:** GOES-19  \n**INSTRUMENT:** Advanced Baseline Imager (ABI)  \n**OPERATOR:** NOAA / NESDIS  \n" + f"**SECTOR:** South America — {sector_name}  \n**SOURCE:** NOAA / NESDIS / STAR  \n**NOMINAL UPDATE:** approximately every 10 minutes.")
        st.caption("Crédito das imagens GeoColor: CIRA / NOAA. Horários exibidos em UTC. Disponibilidade sujeita à operação da fonte.")
        st.warning("Uso para observação e pesquisa. Este produto não substitui avisos oficiais, previsões meteorológicas ou orientações de defesa civil.")
        st.markdown(f"[ABRIR VISUALIZADOR ORIGINAL DA NOAA ↗]({goes_url})")

    with tab_firms:
        st.markdown('<div class="section-label">NASA LANCE · FIRE INFORMATION FOR RESOURCE MANAGEMENT SYSTEM</div>', unsafe_allow_html=True)
        st.markdown("### 🔥 Active fire detections · Brazil")
        st.write("Detecções térmicas por satélite para triagem e acompanhamento territorial. Um foco de calor não equivale, isoladamente, à confirmação de um incêndio.")
        try:
            firms_key = str(st.secrets.get("FIRMS_MAP_KEY", "")).strip()
        except Exception:
            firms_key = ""
        f1, f2 = st.columns([1, 1])
        with f1:
            firms_source_labels = {
                "VIIRS · NOAA-20": "VIIRS_NOAA20_NRT",
                "VIIRS · NOAA-21": "VIIRS_NOAA21_NRT",
                "VIIRS · Suomi-NPP": "VIIRS_SNPP_NRT",
                "MODIS · Terra/Aqua": "MODIS_NRT",
            }
            firms_source_label = st.selectbox("SATELLITE / SENSOR", list(firms_source_labels.keys()), key="firms_source")
        with f2:
            firms_days_label = st.selectbox("OBSERVATION WINDOW", ["Últimas 24 horas", "Últimos 2 dias", "Últimos 5 dias"], key="firms_days")
        firms_days = {"Últimas 24 horas": 1, "Últimos 2 dias": 2, "Últimos 5 dias": 5}[firms_days_label]
        if not firms_key:
            st.warning("Para ativar os dados ao vivo, gere sua chave gratuita NASA FIRMS (MAP_KEY) e adicione-a aos Secrets do Streamlit Cloud com o nome FIRMS_MAP_KEY. Não coloque a chave diretamente no código.")
            st.markdown("[SOLICITAR MAP_KEY GRATUITA NA NASA FIRMS ↗](https://firms.modaps.eosdis.nasa.gov/api/map_key/)")
        else:
            if st.button("↻ ATUALIZAR DETECÇÕES FIRMS", key="refresh_firms"):
                fetch_firms_area.clear()
            with st.spinner("Consultando detecções térmicas na NASA FIRMS…"):
                try:
                    fire_df = fetch_firms_area(firms_key, firms_source_labels[firms_source_label], firms_days)
                    fire_df = fire_df.dropna(subset=["latitude", "longitude"]) if not fire_df.empty else fire_df
                    m_fire = folium.Map(location=[-14.2, -51.9], zoom_start=4, tiles=None, control_scale=True)
                    carto_enabled = add_carto_dark_basemap(m_fire)
                    if not carto_enabled:
                        st.info("CARTO_API_KEY não encontrada nos Secrets. Exibindo OpenStreetMap como mapa-base alternativo.")
                    for row in fire_df.head(5000).itertuples(index=False):
                        row_data = row._asdict()
                        lat, lon = float(row_data.get("latitude")), float(row_data.get("longitude"))
                        conf = str(row_data.get("confidence", "n/a"))
                        frp = row_data.get("frp", "n/a")
                        try:
                            radius = max(3, min(10, 3 + float(frp) ** 0.5))
                        except Exception:
                            radius = 4
                        popup = (f"<b>NASA FIRMS · {safe(firms_source_label)}</b><br>"
                                 f"Data: {safe(row_data.get('acq_date', ''))}<br>"
                                 f"Hora UTC: {safe(row_data.get('acq_time', ''))}<br>"
                                 f"Confiança: {safe(conf)}<br>FRP: {safe(frp)} MW<br>"
                                 f"Coordenadas: {lat:.4f}, {lon:.4f}")
                        folium.CircleMarker([lat, lon], radius=radius, color="#ff6b35", weight=1,
                                            fill=True, fill_color="#ff3b20", fill_opacity=.78,
                                            popup=folium.Popup(popup, max_width=280),
                                            tooltip=f"Foco térmico · {conf}").add_to(m_fire)
                    st_folium(m_fire, height=590, use_container_width=True, returned_objects=[], key="firms_map")
                    k1, k2, k3 = st.columns(3)
                    with k1: metric("DETECÇÕES RECEBIDAS", f"{len(fire_df):,}".replace(",", "."), firms_days_label)
                    with k2: metric("SENSOR", firms_source_label, "NASA FIRMS NRT")
                    with k3: metric("MAP DISPLAY", min(len(fire_df), 5000), "limite visual de 5.000 pontos")
                    if len(fire_df) > 5000:
                        st.info("A consulta retornou mais de 5.000 registros; o mapa mostra os primeiros 5.000 para preservar o desempenho. O CSV contém todos os registros recebidos.")
                    st.download_button("⬇ BAIXAR DETECÇÕES CSV", fire_df.to_csv(index=False).encode("utf-8"),
                                       file_name="anhanga_nasa_firms_detections.csv", mime="text/csv")
                    st.caption("Fonte: NASA LANCE FIRMS · Near Real-Time. Horários de aquisição em UTC. Dados sujeitos a latência, nuvens, limitações de detecção e revisão posterior.")
                except Exception as exc:
                    st.error(f"Não foi possível consultar a NASA FIRMS nesta tentativa: {exc}")
                    st.caption("Verifique a MAP_KEY, a disponibilidade do serviço e tente novamente mais tarde.")
        st.markdown("[NASA FIRMS · MAPA OFICIAL ↗](https://firms.modaps.eosdis.nasa.gov/map/) · [DOCUMENTAÇÃO DA API ↗](https://firms.modaps.eosdis.nasa.gov/api/)")
        st.warning("Focos de calor são anomalias térmicas detectadas por satélite, não perímetros de incêndio nem confirmação automática de ocorrência. Não substituem dados do INPE, órgãos estaduais ou equipes de resposta.")

    with tab_worldview:
        st.markdown('<div class="section-label">NASA EARTH OBSERVING SYSTEM DATA AND INFORMATION SYSTEM</div>', unsafe_allow_html=True)
        st.markdown("### 🌎 Global Earth observation · NASA GIBS")
        st.write("Explore imagens globais em camadas. Escolha o produto e a data; use o controle de camadas no mapa para ligar ou desligar a visualização NASA.")
        w1, w2 = st.columns([1.3, 1])
        with w1:
            worldview_layers = {
                "VIIRS Suomi-NPP · True Color": "VIIRS_SNPP_CorrectedReflectance_TrueColor",
                "VIIRS NOAA-20 · True Color": "VIIRS_NOAA20_CorrectedReflectance_TrueColor",
                "VIIRS NOAA-21 · True Color": "VIIRS_NOAA21_CorrectedReflectance_TrueColor",
                "MODIS Terra · True Color": "MODIS_Terra_CorrectedReflectance_TrueColor",
                "MODIS Terra · Aerosols": "MODIS_Terra_Aerosol",
            }
            worldview_label = st.selectbox("GLOBAL IMAGERY PRODUCT", list(worldview_layers.keys()), key="worldview_layer")
        with w2:
            worldview_date = st.date_input("OBSERVATION DATE (UTC)", value=datetime.now(timezone.utc).date(), max_value=datetime.now(timezone.utc).date(), key="worldview_date")
        wv_date = worldview_date.isoformat()
        m_world = folium.Map(location=[5, 0], zoom_start=2, tiles=None, control_scale=True)
        carto_enabled = add_carto_dark_basemap(m_world)
        if not carto_enabled:
            st.info("CARTO_API_KEY não encontrada nos Secrets. Exibindo OpenStreetMap como mapa-base alternativo.")
        folium.WmsTileLayer(
            url="https://gibs.earthdata.nasa.gov/wms/epsg3857/best/wms.cgi",
            layers=worldview_layers[worldview_label],
            name=f"NASA GIBS · {worldview_label}",
            fmt="image/jpeg", transparent=False, version="1.1.1",
            attr="NASA Global Imagery Browse Services (GIBS)",
            time=wv_date, overlay=True, control=True, show=True,
        ).add_to(m_world)
        folium.LayerControl(collapsed=False).add_to(m_world)
        st_folium(m_world, height=650, use_container_width=True, returned_objects=[], key="worldview_map")
        st.caption(f"NASA GIBS · {worldview_label} · Data date: {wv_date} · A disponibilidade de imagens depende do produto e do processamento da data selecionada.")
        st.markdown("[ABRIR NASA WORLDVIEW ↗](https://worldview.earthdata.nasa.gov/) · [CATÁLOGO DE CAMADAS GIBS ↗](https://nasa-gibs.github.io/gibs-api-docs/available-visualizations/)")
        st.info("Alguns produtos são diários e podem ainda não estar disponíveis para a data mais recente. Se o mapa aparecer sem imagem, selecione uma data anterior.")

    st.markdown("---")
    st.markdown('<div class="section-label">04 / BRAZILIAN EARTH OBSERVATION SOURCES</div>', unsafe_allow_html=True)
    st.write("As fontes brasileiras permanecem disponíveis como referência complementar para queimadas, uso da terra, monitoramento de desastres e dados hidrológicos.")
    cols = st.columns(2)
    for i, (name, desc, url, kind) in enumerate(SOURCES):
        with cols[i % 2]:
            st.markdown(
                f'<div class="panel"><span class="badge official">{safe(kind.upper())}</span>'
                f'<div class="news-title" style="margin-top:8px">{safe(name)}</div>'
                f'<div class="metric-note" style="margin:8px 0 12px">{safe(desc)}</div>'
                f'<a href="{safe(url)}" target="_blank">ABRIR FONTE OFICIAL ↗</a></div>',
                unsafe_allow_html=True
            )

elif page == "Territory":
    T = L["terr"]
    biome_label = T["biomes"]
    c1, c2 = st.columns([1, 2])
    with c1:
        st.markdown(f'<div class="section-label">{safe(T["period"])}</div>', unsafe_allow_html=True)
        try:
            days_sel = st.pills(T["period"], [1, 3, 5], selection_mode="single", default=3, format_func=lambda d: T["days"].format(d=d), key="terr_days", label_visibility="collapsed")
        except AttributeError:
            days_sel = st.radio(T["period"], [1, 3, 5], index=1, format_func=lambda d: T["days"].format(d=d), horizontal=True, key="terr_days", label_visibility="collapsed")
    with c2:
        st.markdown(f'<div class="section-label">{safe(T["lens_lbl"])}</div>', unsafe_allow_html=True)
        LENS_KEYS = ["fire", "risk", "dry", "biome", "signals"]
        lens_fmt = lambda k: T["lens"][LENS_KEYS.index(k)]
        try:
            lens = st.pills(T["lens_lbl"], LENS_KEYS, selection_mode="single", default="fire", format_func=lens_fmt, key="terr_lens", label_visibility="collapsed")
        except AttributeError:
            lens = st.radio(T["lens_lbl"], LENS_KEYS, format_func=lens_fmt, horizontal=True, key="terr_lens", label_visibility="collapsed")
    days_sel, lens = days_sel or 3, lens or "fire"

    try:
        firms_key = str(st.secrets.get("FIRMS_MAP_KEY", "")).strip()
    except Exception:
        firms_key = ""
    with st.spinner(L["filt"][3]):
        hexes, summ, fire_src, fire_err = fetch_territory(days_sel, firms_key)

    # Sinais por estado: notícias e avisos que citam cada UF
    news_all = merge_inmet(news_raw, inmet_rows)
    uf_signal = {}
    for t_, s_ in zip(news_all["title"], news_all["summary"]):
        for uf in uf_mentions(f"{t_} {s_}"):
            uf_signal[uf] = uf_signal.get(uf, 0) + 1
    ev_pts, _ = event_points(public_events)

    if fire_err:
        st.warning(T["nodata"])
        if lens != "signals":
            lens = "signals"
    else:
        top_b = max(summ["biomes"], key=summ["biomes"].get) if summ["biomes"] else ""
        top_b_n = summ["biomes"].get(top_b, 0)
        k1, k2, k3, k4 = st.columns(4)
        with k1: metric(T["kl"][0], f'{summ["total"]:,}'.replace(",", "."), T["days"].format(d=summ["days"]), "#ff7a59")
        with k2: metric(T["kl"][1], f'{summ["hexes"]:,}'.replace(",", "."), "≈25 km", "#f5b84a")
        with k3: metric(T["kl"][2], biome_label.get(top_b, "—"), f'{round(100 * top_b_n / max(1, summ["total"]))}%', "#63dda0")
        with k4: metric(T["kl"][3], summ["top_state"].title() or "—", f'{round(100 * summ["top_state_n"] / max(1, summ["total"]))}%', "#a78bfa")
        st.markdown("")

    layers = []
    if not fire_err:
        layers.append(pdk.Layer("PolygonLayer", id="hex", data=hex_layer_data(hexes, lens, T, biome_label), get_polygon="poly", get_fill_color="color",
                                get_elevation="elev", extruded=(lens != "signals"), wireframe=False, pickable=True, auto_highlight=True, stroked=False, opacity=0.92))
    if lens == "signals":
        bubbles = []
        for uf, n in uf_signal.items():
            la, lo = UF_CENTROIDS[uf]
            bubbles.append({"lat": la, "lon": lo, "r": 45000 + 22000 * n, "tip": T["sig_tip"].format(s=UF_NAMES[uf][0], n=n)})
        layers.append(pdk.Layer("ScatterplotLayer", id="sig", data=bubbles, get_position="[lon, lat]", get_radius="r", get_fill_color=[245, 184, 74, 120],
                                get_line_color=[245, 184, 74, 255], stroked=True, line_width_min_pixels=2, pickable=True))
        evd = [{"lat": p["lat"], "lon": p["lon"], "tip": f'{p["emoji"]} {p["name"]}\n{p["sub"]}'} for p in ev_pts]
        layers.append(pdk.Layer("ScatterplotLayer", id="evt", data=evd, get_position="[lon, lat]", get_radius=32000, get_fill_color=[255, 90, 95, 235],
                                get_line_color=[255, 255, 255, 255], stroked=True, line_width_min_pixels=2, pickable=True))
    deck = pdk.Deck(layers=layers, initial_view_state=pdk.ViewState(latitude=-14.5, longitude=-52.5, zoom=3.3, pitch=0 if lens == "signals" else 42, bearing=0),
                    map_style="dark", tooltip={"text": "{tip}"})
    chosen = None
    try:
        event = st.pydeck_chart(deck, height=560, on_select="rerun", selection_mode="single-object", key="terr_map")
        objs = (event.selection.objects or {}).get("hex") if event is not None else None
        if objs:
            chosen = objs[0].get("hid")
    except TypeError:
        st.pydeck_chart(deck)
    except Exception:
        st.pydeck_chart(deck)
    if lens == "signals":
        st.markdown(f'<div class="legend-row"><span><i style="background:#f5b84a"></i>{safe(T["sig_note"])}</span></div>', unsafe_allow_html=True)
    else:
        ramp_css = {"fire": "linear-gradient(90deg,#ffe050,#ff9628,#d62828,#780a28)", "risk": "linear-gradient(90deg,#63dda0,#f5c850,#d62828)",
                    "dry": "linear-gradient(90deg,#41c7e8,#f5b84a,#be4628)", "biome": "linear-gradient(90deg,#2ea05a,#d9a634,#4096dc,#e27846,#a078dc,#40c8c8)"}[lens]
        st.markdown(f'<div class="legend-row"><span>{safe(T["lo"])}</span><span style="flex:0 0 220px;height:12px;border-radius:6px;background:{ramp_css};align-self:center"></span><span>{safe(T["hi"])}</span></div>', unsafe_allow_html=True)
        st.caption(T["src"].format(d=summ["days"]) + ("" if fire_src == "INPE" else f" ({fire_src})"))

    if not fire_err:
        # Conselheiros
        st.markdown(f'<div class="section-label" style="margin-top:10px">{safe(T["adv"])}</div>', unsafe_allow_html=True)
        total = max(1, summ["total"])
        lines = []
        if summ["biomes"]:
            lines.append(T["a1"].format(b=biome_label.get(top_b, top_b), p=round(100 * top_b_n / total), n=top_b_n))
        if summ["top_state"]:
            lines.append(T["a2"].format(s=summ["top_state"].title(), n=summ["top_state_n"], p=round(100 * summ["top_state_n"] / total)))
        if summ["mean_dry"] is not None and summ["mean_risk"] is not None:
            lines.append(T["a3"].format(d=round(summ["mean_dry"]), r=f'{summ["mean_risk"]:.2f}'))
        hot = hexes.iloc[0]
        lines.append(T["a4"].format(n=int(hot["n"]), w=(f'{hot["municipio"].title()} / {hot["estado"].title()}' if hot["municipio"] else f'{hot["lat"]:.1f}, {hot["lon"]:.1f}')))
        top_uf = _UF_BY_NAME.get(_norm(summ["top_state"]))
        if top_uf and uf_signal.get(top_uf):
            lines.append(T["a5"].format(n=uf_signal[top_uf], s=UF_NAMES[top_uf][0]))
        cc = st.columns(2)
        for i, ln in enumerate(lines):
            with cc[i % 2]:
                st.markdown(f'<div class="nw-card" style="--c:#63dda0"><div class="nw-t" style="font-size:15px;margin:0">{safe(ln)}</div></div>', unsafe_allow_html=True)
        st.caption(T["caveat"])

        # Hexágono selecionado (toque no mapa ou lista dos mais quentes)
        st.markdown(f'<div class="section-label" style="margin-top:6px">{safe(T["sel"])}</div>', unsafe_allow_html=True)
        top_ids = list(hexes["hid"].head(15))
        place = lambda hid: (lambda h: f'{int(h.n)} · {h.municipio.title() or "—"} / {h.estado.title() or "—"}')(hexes[hexes["hid"] == hid].iloc[0])
        if not chosen:
            st.caption(T["pick"])
            chosen = st.selectbox(T["pick_alt"], top_ids, format_func=place, key="terr_pick")
        if chosen in set(hexes["hid"]):
            h = hexes[hexes["hid"] == chosen].iloc[0]
            f = T["f"]
            risk = "—" if pd.isna(h["risco"]) else f'{h["risco"]:.2f}'
            dry = "—" if pd.isna(h["seca"]) else f'{h["seca"]:.0f}'
            frp = "—" if pd.isna(h["frp"]) else f'{h["frp"]:.0f}'
            cells = [(f[0], int(h["n"])), (f[1], biome_label.get(h["bkey"], h["bioma"] or "—")), (f[2], h["estado"].title() or "—"), (f[3], h["municipio"].title() or "—"), (f[4], risk), (f[5], dry), (f[6], frp)]
            st.markdown('<div class="off-grid">' + "".join(f'<div class="off-card"><b>{safe(k)}</b><div style="font-size:18px;color:#edf8f0;font-weight:700">{safe(v)}</div></div>' for k, v in cells) + "</div>", unsafe_allow_html=True)
            near = [p for p in ev_pts if abs(p["lat"] - h["lat"]) < 1.5 and abs(p["lon"] - h["lon"]) < 1.5]
            st.markdown(f'<div class="section-label">{safe(T["near_ev"])}</div>', unsafe_allow_html=True)
            if near:
                for p in near[:3]:
                    st.markdown(f'<div class="nw-card" style="--c:#ff5a5f"><div class="nw-t" style="margin:0">{safe(p["emoji"])} {safe(p["name"])}</div><div class="nw-meta">{safe(p["sub"])}</div></div>', unsafe_allow_html=True)
            else:
                st.caption(T["no_ev"])
            reg = classify_region((h["estado"].title() if h["estado"] else "").replace(" Do ", " do ").replace(" De ", " de "))
            st.markdown(f'<div class="section-label">{safe(T["near_news"])} · {safe(L["news"]["regs"][NEWS_REGIONS.index(reg)])}</div>', unsafe_allow_html=True)
            sub = news_all[(news_all["region"] == reg) & (news_all["tier"] != "official")].head(2)
            if sub.empty:
                st.caption(L["news"]["none"])
            else:
                render_news(sub, 2)
            st.markdown(f'<a class="nw-link" href="https://terrabrasilis.dpi.inpe.br/queimadas/situacao-atual/" target="_blank" rel="noopener">{safe(T["open_inpe"])}</a>', unsafe_allow_html=True)

elif page == "Administração":
    render_admin()

else:
    S = L["src"]
    st.markdown(f'<div class="section-label">{safe(S["label"])}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="hero" style="font-size:clamp(26px,3.4vw,40px);margin:4px 0 16px">{safe(S["title"])}</div>', unsafe_allow_html=True)
    for sigla, nome, descs, cor in SOURCE_CREDITS:
        st.markdown(f'<div class="src-card" style="--c:{cor}"><div class="src-sig">{safe(sigla)}</div><div><div class="nm">{safe(nome)}</div><div class="ds">{safe(descs.get(LANG) or descs["en"])}</div></div></div>', unsafe_allow_html=True)
    st.markdown(f'<div class="section-label" style="margin-top:18px">{safe(S["tech"])}</div>', unsafe_allow_html=True)
    st.markdown("".join(f'<span class="tech-badge">{safe(t)}</span>' for t in TECH_BADGES), unsafe_allow_html=True)
    st.markdown(f'''<div class="credit-box"><div class="ft">{safe(S["ftitle"])}</div><p>{safe(S["fdesc"])}</p>
<p style="font-size:13.5px;opacity:.8">{safe(S["flinks"])} Amauri Almeida &nbsp;|&nbsp; 🌐 <a href="https://amaurialmeida.github.io/environmental-portfolio/" target="_blank">{safe(S["site"])}</a> &nbsp;|&nbsp; 🐙 <a href="https://github.com/amaurialmeida" target="_blank">GitHub</a></p>
<p style="font-size:12px;opacity:.55;margin:0">© 2026 · Anhanga Environmental Signal</p></div>''', unsafe_allow_html=True)

st.markdown("---")
st.markdown('<div class="kicker">ANHANGA ENVIRONMENTAL SIGNAL · BRAZIL · DATA PROVENANCE FIRST</div>', unsafe_allow_html=True)
st.caption(L["msg"]["updated"].format(t=st.session_state.get("last_fetch", "—")))
