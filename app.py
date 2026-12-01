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

from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
import html
import json
import re
import xml.etree.ElementTree as ET
from urllib.parse import quote

import folium
import pandas as pd
import requests
import streamlit as st
import streamlit.components.v1 as components
from streamlit_folium import st_folium
import plotly.graph_objects as go

from ui_text import UI, CODES, FLAGS, PAGES, TOPIC_KEYS, REGION_KEYS, TERM_KEYS

try:
    from supabase import create_client
except ImportError:
    create_client = None

st.set_page_config(
    page_title="Anhanga Environmental Signal",
    page_icon="🇧🇷",
    layout="wide",
    initial_sidebar_state="expanded",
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

TOPICS = {
    "Todos os eventos": '(enchente OR inundação OR alagamento OR enxurrada OR queimada OR incêndio OR seca OR "chuva intensa" OR tempestade OR granizo OR deslizamento)',
    "Chuvas e inundações": '(enchente OR inundação OR alagamento OR enxurrada OR "chuva intensa" OR deslizamento)',
    "Queimadas e fumaça": '(queimada OR queimadas OR incêndio florestal OR fumaça OR fogo)',
    "Seca e calor": '(seca OR estiagem OR "onda de calor" OR calor extremo OR crise hídrica)',
    "Tempestades": '(tempestade OR granizo OR vendaval OR tornado OR ciclone)',
}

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


@st.cache_data(ttl=600, show_spinner=False)
def fetch_news(topic):
    url = "https://api.gdeltproject.org/api/v2/doc/doc"
    params = {"query": f"{TOPICS[topic]} Brazil sourcecountry:BR", "mode":"ArtList", "format":"json", "maxrecords":24, "sort":"DateDesc", "timespan":"7d"}
    try:
        payload = get(url, timeout=25).json()
        rows = [{"title": i.get("title", "Sem título"), "source": i.get("domain", "Fonte não informada"), "published": i.get("seendate", ""), "url": i.get("url", "")} for i in payload.get("articles", [])]
        return pd.DataFrame(rows, columns=["title", "source", "published", "url"]), None
    except Exception as exc:
        return pd.DataFrame(columns=["title", "source", "published", "url"]), str(exc)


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
    st.markdown(f'<div class="kpi" style="--c:{color}"><div class="l">{safe(label)}</div><div class="v">{safe(str(value))}</div><div class="n">{safe(note)}</div></div>', unsafe_allow_html=True)


def rname(key):
    return L["regions"].get(key, key)


def rfocus(text):
    return " · ".join(L["terms"].get(t.strip(), t.strip()) for t in text.split("·"))


def globe_html(rows):
    """Globo 3D (globe.gl) com o Brasil em destaque e as regiões de referência."""
    data = json.dumps(rows, ensure_ascii=False)
    return """<!doctype html><html><head><meta charset="utf-8"><style>
html,body{margin:0;background:transparent;overflow:hidden;font-family:Manrope,system-ui,sans-serif}
#g{width:100%;height:100vh}
#tip{position:absolute;left:12px;bottom:10px;color:#8da99a;font:11px monospace;letter-spacing:.06em}
</style></head><body><div id="g"></div><div id="tip">__NOTE__</div>
<script src="https://cdn.jsdelivr.net/npm/globe.gl@2.45.3/dist/globe.gl.min.js"></script>
<script>
const R = __DATA__;
const el = document.getElementById('g');
const world = Globe()(el)
  .backgroundColor('rgba(0,0,0,0)')
  .globeImageUrl('https://cdn.jsdelivr.net/npm/three-globe@2.45.7/example/img/earth-blue-marble.jpg')
  .bumpImageUrl('https://cdn.jsdelivr.net/npm/three-globe@2.45.7/example/img/earth-topology.png')
  .atmosphereColor('#63dda0').atmosphereAltitude(0.22)
  .pointsData(R).pointLat('lat').pointLng('lon').pointColor('color').pointAltitude(0.03).pointRadius(0.9)
  .pointLabel(d => '<div style="font:12px sans-serif;background:#0c1d16;color:#edf8f0;padding:6px 9px;border:1px solid '+d.color+';border-radius:8px"><b>'+d.name+'</b><br>'+d.state+'<br>'+d.focus+'</div>')
  .ringsData(R).ringLat('lat').ringLng('lon').ringColor(d => t => d.color.replace('#','rgba(')+'')
  .ringMaxRadius(5).ringPropagationSpeed(1.6).ringRepeatPeriod(1700)
  .htmlElementsData(R).htmlLat('lat').htmlLng('lon').htmlAltitude(0.04)
  .htmlElement(d => { const e = document.createElement('div'); e.textContent = d.name;
    e.style.cssText = 'color:#fff;font:700 12px Arial,sans-serif;text-shadow:0 0 4px #000,0 0 8px #000;pointer-events:none;transform:translate(-50%,-165%);white-space:nowrap'; return e; });
world.ringColor(d => t => { const c = d.color; const r=parseInt(c.slice(1,3),16),g=parseInt(c.slice(3,5),16),b=parseInt(c.slice(5,7),16); return `rgba(${r},${g},${b},${1-t})`; });
fetch('https://raw.githubusercontent.com/vasturiano/globe.gl/master/example/datasets/ne_110m_admin_0_countries.geojson')
  .then(r => r.json()).then(g => {
    world.polygonsData(g.features.filter(f => f.properties.ISO_A3 === 'BRA' || f.properties.ADM0_A3 === 'BRA'))
      .polygonCapColor(() => 'rgba(99,221,160,0.32)').polygonSideColor(() => 'rgba(99,221,160,0.15)')
      .polygonStrokeColor(() => '#8bf0b6').polygonAltitude(0.012);
  }).catch(() => {});
world.pointOfView({lat:-14, lng:-52, altitude:1.7}, 0);
const ctl = world.controls(); ctl.enableZoom = false; ctl.autoRotate = false;
function fit(){ world.width(el.clientWidth).height(el.clientHeight); }
window.addEventListener('resize', fit); fit();
</script></body></html>""".replace("__DATA__", data).replace("__NOTE__", html.escape(L["msg"]["globe_note"]))


def news_charts(df):
    """Gráficos simples com os resultados reais da consulta (GDELT)."""
    if df.empty:
        st.info(L["msg"]["no_data"])
        return
    frame = df.copy()
    frame["dt"] = pd.to_datetime(frame["published"], format="%Y%m%dT%H%M%SZ", errors="coerce")
    base = dict(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=dict(color="#c9ddd0", family="Manrope, Arial, sans-serif"), margin=dict(l=8, r=8, t=8, b=8), height=260)
    c1, c2 = st.columns(2)
    with c1:
        st.markdown(f'<div class="section-label">{safe(L["sec"][3])}</div>', unsafe_allow_html=True)
        days = frame.dropna(subset=["dt"]).groupby(frame["dt"].dt.strftime("%d/%m")).size()
        if len(days):
            fig = go.Figure(go.Bar(x=list(days.index), y=list(days.values), marker=dict(color="#63dda0", line=dict(color="#8bf0b6", width=1))))
            fig.update_layout(**base, xaxis=dict(gridcolor="rgba(255,255,255,.05)"), yaxis=dict(gridcolor="rgba(255,255,255,.08)"))
            st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        else:
            st.info(L["msg"]["no_data"])
    with c2:
        st.markdown(f'<div class="section-label">{safe(L["sec"][4])}</div>', unsafe_allow_html=True)
        top = frame["source"].value_counts().head(6).sort_values()
        fig2 = go.Figure(go.Bar(x=list(top.values), y=list(top.index), orientation="h", marker=dict(color="#41c7e8", line=dict(color="#8be4f6", width=1))))
        fig2.update_layout(**base, xaxis=dict(gridcolor="rgba(255,255,255,.08)"), yaxis=dict(automargin=True))
        st.plotly_chart(fig2, use_container_width=True, config={"displayModeBar": False})


def fmt_pub(value):
    ts = pd.to_datetime(value, format="%Y%m%dT%H%M%SZ", errors="coerce")
    return value if pd.isna(ts) else ts.strftime("%d/%m/%Y %H:%M UTC")


def render_news(df, limit=8):
    if df.empty:
        st.info(L["msg"]["no_news"])
        return
    for row in df.head(limit).itertuples(index=False):
        st.markdown(f'<div class="news-card"><div class="news-title">{safe(row.title)}</div><div class="news-meta">{safe(row.source)} · {safe(fmt_pub(row.published))}</div></div>', unsafe_allow_html=True)
        if row.url:
            st.markdown(f'[{L["msg"]["open"]}]({row.url})')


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
        event_type = st.selectbox("Categoria", ["Enchente / inundação", "Queimada / incêndio", "Seca / calor", "Tempestade", "Deslizamento", "Outro"])
        c1, c2, c3 = st.columns(3)
        city = c1.text_input("Cidade")
        state = c2.text_input("UF", max_chars=2).upper()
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
        st.subheader("Registros existentes")
        st.dataframe(pd.DataFrame(events)[[c for c in ["title", "event_type", "city", "state", "event_date", "published"] if c in events[0]]], use_container_width=True, hide_index=True)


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

with st.expander(L["filt"][0], expanded=(page == "Brazil News")):
    topic = st.selectbox(L["filt"][1], TOPIC_KEYS, format_func=lambda k: L["topics"][k])
    refresh = st.button(L["filt"][2])

if refresh or "news_df" not in st.session_state or st.session_state.get("topic") != topic:
    with st.spinner(L["filt"][3]):
        st.session_state["news_df"], st.session_state["news_error"] = fetch_news(topic)
        st.session_state["topic"] = topic
        st.session_state["last_fetch"] = datetime.now(timezone.utc).strftime("%d/%m/%Y %H:%M UTC")

news = st.session_state.get("news_df", pd.DataFrame(columns=["title", "source", "published", "url"]))
inmet_rows, inmet_url, inmet_error = fetch_inmet()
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
        rows = [{"name": rname(r.name), "state": r.state, "focus": rfocus(r.focus), "lat": r.lat, "lon": r.lon, "color": REGION_COLORS[r.name]} for r in REGIONS.itertuples(index=False)]
        components.html(globe_html(rows), height=470)
        st.caption(L["msg"]["map_note"])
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
            render_news(news, 2)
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
    m = folium.Map(location=[-14.5, -52.5], zoom_start=4, tiles="OpenStreetMap", control_scale=True)
    for row in REGIONS.itertuples(index=False):
        folium.Marker([row.lat, row.lon], tooltip=f"{rname(row.name)} / {row.state}", popup=f"<b>{safe(rname(row.name))}</b><br>{safe(rfocus(row.focus))}", icon=folium.Icon(color="green", icon="info-sign")).add_to(m)
    st_folium(m, height=600, use_container_width=True, returned_objects=[])
    st.info("O mapa usa regiões de referência. Os eventos do caderno ficam na seção pública dedicada.")

elif page == "Caderno de Eventos":
    if events_error: st.warning("Supabase ainda não está configurado. O caderno aparecerá depois que os Secrets e o SQL forem aplicados.")
    render_public_events(public_events)

elif page == "Brazil News":
    st.markdown('<div class="section-label">MEDIA DISCOVERY · NOT OFFICIAL CONFIRMATION</div>', unsafe_allow_html=True)
    render_news(news, 24)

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

elif page == "Administração":
    render_admin()

else:
    st.markdown('<div class="section-label">DATA PROVENANCE FIRST</div>', unsafe_allow_html=True)
    st.markdown("### Camadas do painel")
    st.write("**Oficial / alerta:** publicação de uma instituição competente. **Observação:** produto ou dado instrumental/geoespacial do INPE. **Mídia:** reportagem para contexto e triagem. **Caderno:** registro editorial criado pelo administrador.")
    st.markdown("### Configuração do Supabase")
    st.code("SUPABASE_URL = \"https://seu-projeto.supabase.co\"\nSUPABASE_ANON_KEY = \"sua-chave-anon-public\"\nADMIN_EMAIL = \"seu-email\"", language="toml")
    st.warning("Nunca coloque SUPABASE_SERVICE_ROLE_KEY no Streamlit Cloud.")
    st.markdown("### Limitações")
    st.write("A primeira versão salva links de YouTube/Vimeo, em vez de copiar vídeos para o Storage. Isso reduz custos e problemas de direitos autorais. O SQL fornecido cria a tabela e as políticas de segurança; ele precisa ser executado uma vez no SQL Editor do Supabase.")

st.markdown("---")
st.markdown('<div class="kicker">ANHANGA ENVIRONMENTAL SIGNAL · BRAZIL · DATA PROVENANCE FIRST</div>', unsafe_allow_html=True)
st.caption(L["msg"]["updated"].format(t=st.session_state.get("last_fetch", "—")))
