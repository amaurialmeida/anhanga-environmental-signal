# 🇧🇷 ANHANGA Environmental Signal — Brasil

[![Streamlit App](https://img.shields.io/badge/Streamlit-Live_App-FF4B4B?logo=streamlit&logoColor=white)](https://anhanga-environmental-signal.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Version](https://img.shields.io/badge/Versão-V1.6-2ea44f)](#)
[![License: Academic](https://img.shields.io/badge/Licença-Acadêmica-blue.svg)]()
[![Status](https://img.shields.io/badge/Status-Ativo-brightgreen)]()

🌐 **Idiomas:** [English](README.md) | Português | [Español](README.es.md) — a interface do app está disponível em 10 idiomas (PT, EN, ES, IT, FR, DE, ZH, AR, EL, AF).

**Roteador de Inteligência Ambiental — Brasil**
Sinais oficiais, observação por satélite e cobertura jornalística de eventos climáticos no Brasil.
**Autor:** Amauri Almeida de Souza Junior · Atualizado em nov/2026

🔗 **App ao vivo:** https://anhanga-environmental-signal.streamlit.app/
🔗 **Também acessível pelo portfólio:** o botão amarelo *ROTEADOR 🇧🇷 / SIGNAL 🇧🇷* no card do Environmental Signal Router desliza até este app, como um carrossel.

---

## ❓ O que é

O ANHANGA é um app Streamlit independente, inspirado na linguagem visual e no conceito modular do [Environmental Signal Router](https://environmental-dashboard-portfolio.streamlit.app/signal-router), agora voltado ao **Brasil e à América do Sul**. A regra é **procedência dos dados em primeiro lugar**: cada camada diz se é um aviso oficial, uma observação instrumental ou uma notícia.

> **Importante:** resultados de notícias não são confirmação oficial de eventos. O mapa mostra regiões de referência, não ocorrências ativas. O app não detecta tornados nem supercélulas e **não** é um serviço de alerta de emergência. Em emergências, siga INMET, CEMADEN e Defesa Civil.

---

## 🧭 Páginas

| Página | O que mostra |
|---|---|
| **Overview** | Quatro indicadores (regiões de referência, eventos no caderno, avisos do INMET, fontes oficiais), globo 3D do Brasil com as seis regiões de referência, status oficial, gráficos de menções na imprensa e cartões das regiões |
| **Event Radar** | Mapa de seis regiões de referência: Amazônia, Pantanal, Centro-Oeste, Sudeste, Sul e Nordeste, cada uma com seu foco de risco |
| **Caderno de Eventos** | Eventos públicos cadastrados pelo autor (título, tipo, cidade, estado, data, resumo, fonte e link de vídeo) |
| **Brazil News** | Notícias recentes via GDELT, por categoria (chuvas e inundações, queimadas e fumaça, seca e calor, tempestades), sempre rotuladas como *mídia* |
| **Satellite Desk** | Três módulos: animação GOES-19, focos ativos da NASA FIRMS e imagens globais NASA Worldview/GIBS |
| **Administração** | Área protegida (Supabase Auth) para cadastrar eventos, notícias e links de vídeo |
| **Sources & Method** | Camadas de dados, configuração do Supabase e limitações |

### 🛰️ Satellite Desk

- **GOES-19 · Atmosfera:** animação NOAA/NESDIS sobre a América do Sul (setor norte ou sul), com GeoColor, infravermelho (Banda 13), vapor d'água (Banda 08) e visível (Banda 02), em janelas de 2 ou 4 horas.
- **NASA FIRMS · Focos ativos:** detecções térmicas sobre o Brasil. Precisa de uma `FIRMS_MAP_KEY` gratuita nos secrets. As detecções são anomalias térmicas, **não** perímetros de incêndio nem confirmação automática.
- **NASA Worldview · Global:** camadas NASA GIBS (VIIRS Suomi-NPP, NOAA-20, NOAA-21, MODIS Terra em cor real e aerossóis) para qualquer data. Produtos diários podem não existir para a data mais recente.

---

## 📡 Fontes de dados

| Fonte | Uso | Tipo |
|---|---|---|
| [INMET · Avisos](https://alertas2.inmet.gov.br/) | Avisos meteorológicos oficiais (feed público, quando disponível) | Oficial |
| [CEMADEN](https://www.gov.br/cemaden/pt-br/assuntos/mapa-interativo) | Pluviômetros, radar e risco de desastres | Oficial |
| [ANA · HidroWeb](https://www.snirh.gov.br/hidroweb/) | Dados hidrológicos e estações | Oficial |
| [INPE · Queimadas](https://data.inpe.br/queimadas/dados-abertos/) | Focos de calor e incêndios florestais | Observação |
| [INPE · TerraBrasilis](https://terrabrasilis.dpi.inpe.br/) | Desmatamento e uso da terra | Observação |
| [INPE/CPTEC · DSAT](https://www.cptec.inpe.br/dsat/) | Produtos meteorológicos por satélite | Observação |
| [NOAA GOES-19](https://www.goes.noaa.gov/) | Animações da atmosfera | Observação |
| [NASA FIRMS](https://firms.modaps.eosdis.nasa.gov/) | Focos ativos | Observação |
| [NASA GIBS / Worldview](https://worldview.earthdata.nasa.gov/) | Imagens globais | Observação |
| [GDELT DOC API](https://api.gdeltproject.org/api/v2/doc/doc) | Descoberta de notícias | Mídia |

---

## 🔬 Princípios metodológicos

1. Preservar fonte, data/hora e URL original de cada registro.
2. Separar avisos oficiais, observações, reportagens e análises derivadas.
3. Nunca rotular um tornado, supercélula ou microexplosão como confirmado apenas por uma manchete.
4. Mostrar a atualidade dos dados e avisar sobre quedas, em vez de exibir informação desatualizada em silêncio.
5. Respeitar licenças, atribuição e termos de reuso de imagens de satélite e produtos de terceiros.

---

## 🛠️ Stack

Python · Streamlit · Folium / streamlit-folium · pandas · requests · Supabase (banco de dados e autenticação).

---

## ▶️ Executar localmente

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

O app abre sem nenhuma chave. Os recursos opcionais usam secrets (`.streamlit/secrets.toml` localmente, ou *Secrets* no Streamlit Community Cloud):

```toml
SUPABASE_URL = "https://seu-projeto.supabase.co"
SUPABASE_ANON_KEY = "sua-chave-anon-publica"
ADMIN_EMAIL = "seu-email"
FIRMS_MAP_KEY = "sua-chave-gratuita-nasa-firms"   # opcional: focos ativos
CARTO_API_KEY = "sua-chave-carto"                 # opcional: mapa-base escuro
```

> ⚠️ **Nunca** coloque `SUPABASE_SERVICE_ROLE_KEY` no Streamlit Cloud. Use apenas a chave pública *anon*.

### Supabase (caderno de eventos)

1. Crie um projeto em [supabase.com](https://supabase.com/) e um usuário administrador em *Auth*.
2. Abra o `supabase_schema.sql`, troque `SEU_EMAIL_ADMIN` por esse e-mail e execute uma única vez no *SQL Editor*. Ele cria a tabela `environmental_events` com segurança por linha: o público lê, só o administrador escreve.
3. Adicione os secrets acima. Sem o Supabase o app continua funcionando; só o caderno de eventos fica vazio.

Os vídeos são salvos como links do YouTube/Vimeo, e não copiados para o armazenamento, para reduzir custos e problemas de direitos autorais.

---

## 🧭 Roadmap

- **V1 (concluída):** descoberta de notícias, regiões de referência, diretório de satélites.
- **V1.3:** GOES-19, NASA FIRMS e Worldview, caderno de eventos com Supabase.
- **V1.6 (atual):** nova aba Território (hexágonos de ≈25 km sobre os focos de calor do INPE; lentes de fogo, risco de fogo, dias sem chuva, fogo por bioma e sinais; conselheiros do território e detalhes do hexágono).
- **V1.5:** globo 3D clicável (regiões + eventos do caderno), pontos do Radar também no globo, editar/ocultar/excluir eventos na Administração, notícias só de fontes brasileiras por região (briefing de 5 minutos, RSS), página Fontes e Créditos, fontes maiores no celular.
- **V1.4:** interface em 10 idiomas, Overview redesenhada com globo 3D do Brasil, gráficos de menções na imprensa e cartões coloridos das regiões, navegação maior.
- **V2:** ingestão de alertas oficiais, observações de estações do INMET, dados de chuva e nível de rios.
- **V3:** camadas de satélite com dimensão temporal, sujeitas aos termos dos provedores.
- **V4:** deduplicação de eventos, extração de município, status de evidência e análises históricas.

---

## 📂 Repositório

```
app.py                # app Streamlit
ui_text.py            # textos da interface em 10 idiomas
requirements.txt
supabase_schema.sql   # tabela, políticas de segurança e função de administrador
.streamlit/config.toml
.devcontainer/        # contêiner de desenvolvimento
```

---

Parte do [Environmental Portfolio](https://amaurialmeida.github.io/environmental-portfolio/) de **Amauri Almeida**.
