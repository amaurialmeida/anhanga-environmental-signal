"""Textos da interface do ANHANGA Environmental Signal em 10 idiomas.

Só o que aparece na interface é traduzido (menus, títulos, indicadores, filtros, mensagens).
Notícias, nomes de fontes e dados vêm das fontes originais e não são traduzidos.
"""

LANGS = [
    ("pt", "🇧🇷", "PT"), ("en", "🇺🇸", "EN"), ("es", "🇪🇸", "ES"), ("it", "🇮🇹", "IT"),
    ("fr", "🇫🇷", "FR"), ("de", "🇩🇪", "DE"), ("zh", "🇨🇳", "ZH"), ("ar", "🇸🇦", "AR"),
    ("el", "🇬🇷", "EL"), ("af", "🇿🇦", "AF"),
]
CODES = [c for c, _, _ in LANGS]
FLAGS = {c: f"{flag} {label}" for c, flag, label in LANGS}

PAGES = ["Overview", "Event Radar", "Caderno de Eventos", "Brazil News", "Satellite Desk", "Administração", "Sources & Method"]
TOPIC_KEYS = ["Todos os eventos", "Chuvas e inundações", "Queimadas e fumaça", "Seca e calor", "Tempestades"]
REGION_KEYS = ["Amazônia", "Pantanal", "Centro-Oeste", "Sudeste", "Sul", "Nordeste"]
TERM_KEYS = ["queimadas", "fumaça", "seca", "calor", "fogo", "chuvas", "deslizamentos", "tempestades", "inundações", "chuvas intensas"]


def _t(nav, title, sub, kpi, sec, filt, topics, msgs, regions, terms):
    return {"nav": dict(zip(PAGES, nav)), "title": dict(zip(PAGES, title)), "sub": dict(zip(PAGES, sub)),
            "kpi": kpi, "sec": sec, "filt": filt, "topics": dict(zip(TOPIC_KEYS, topics)), "msg": msgs,
            "regions": dict(zip(REGION_KEYS, regions)), "terms": dict(zip(TERM_KEYS, terms))}


# kpi: (regiões, eventos, avisos, fontes) rótulos + notas
# sec: (territorial, status oficial, eventos recentes, menções por dia, principais fontes, regiões, globo)
# filt: (expander, categoria, atualizar, consultando)
# msgs: (inmet_ok{n}, inmet_err, sem_noticias, sem_eventos, nota_mapa, nota_globo, side1, side2, atualizado{t}, aviso, abrir_materia, sem_dados, idioma, ao_vivo)
UI = {
"pt": _t(
 ["Visão geral", "Radar de eventos", "Caderno de eventos", "Notícias do Brasil", "Central de satélites", "Administração", "Fontes e método"],
 ["SINAL AMBIENTAL DO BRASIL", "RADAR DE EVENTOS", "CADERNO DE EVENTOS", "SINAL DAS NOTÍCIAS", "CENTRAL DE SATÉLITES", "ADMINISTRAÇÃO", "FONTES E MÉTODO"],
 ["Sinais oficiais, observações e cobertura jornalística sobre eventos climáticos no Brasil.", "Mapa de regiões de referência para leitura territorial.", "Acervo público de acontecimentos documentados.", "Descoberta de notícias recentes. Mídia não é confirmação oficial.", "Atmosfera, focos de calor e observação global.", "Cadastro de eventos, notícias e vídeos.", "Camadas de dados, configuração e limitações."],
 {"l": ["REGIÕES DE REFERÊNCIA", "EVENTOS NO CADERNO", "AVISOS DO INMET", "FONTES OFICIAIS"], "n": ["território brasileiro", "registros públicos", "feed público quando disponível", "INPE · CEMADEN · INMET · ANA"]},
 ["01 / SINAL TERRITORIAL", "02 / STATUS OFICIAL", "03 / EVENTOS RECENTES", "MENÇÕES NA IMPRENSA · POR DIA", "PRINCIPAIS FONTES", "REGIÕES DE REFERÊNCIA", "GLOBO · BRASIL"],
 ["FILTROS DE SINAIS", "CATEGORIA", "↻ COLETAR SINAIS MAIS RECENTES", "Consultando fontes públicas…"],
 ["Todos os eventos", "Chuvas e inundações", "Queimadas e fumaça", "Seca e calor", "Tempestades"],
 {"inmet_ok": "{n} itens encontrados no feed público do INMET.", "inmet_err": "O feed automático do INMET não respondeu nesta sessão.", "no_news": "Nenhuma menção encontrada para este filtro.", "no_events": "Ainda não existem eventos publicados no caderno.", "map_note": "As marcações representam regiões de referência, não focos ativos nem alertas confirmados.", "globe_note": "Arraste para girar. Pontos = regiões de referência.", "side1": "V1.4 · Brasil · NOAA + NASA", "side2": "Notícias não são confirmação oficial.", "updated": "Atualização da consulta: {t} · Consulte sempre os órgãos oficiais para instruções de emergência.", "open": "Abrir matéria original ↗", "no_data": "Sem dados suficientes agora.", "lang": "Idioma", "live": "AO VIVO"},
 ["Amazônia", "Pantanal", "Centro-Oeste", "Sudeste", "Sul", "Nordeste"],
 ["queimadas", "fumaça", "seca", "calor", "fogo", "chuvas", "deslizamentos", "tempestades", "inundações", "chuvas intensas"]),
"en": _t(
 ["Overview", "Event Radar", "Events Notebook", "Brazil News", "Satellite Desk", "Administration", "Sources & Method"],
 ["BRAZIL ENVIRONMENTAL SIGNAL", "EVENT RADAR", "EVENTS NOTEBOOK", "BRAZIL NEWS SIGNAL", "SATELLITE DESK", "ADMINISTRATION", "SOURCES & METHOD"],
 ["Official signals, observations and press coverage of climate events in Brazil.", "Reference-region map for territorial reading.", "Public record of documented events.", "Recent news discovery. Media is not official confirmation.", "Atmosphere, fire hotspots and global observation.", "Register events, news and videos.", "Data layers, setup and limitations."],
 {"l": ["REFERENCE REGIONS", "EVENTS IN NOTEBOOK", "INMET WARNINGS", "OFFICIAL SOURCES"], "n": ["Brazilian territory", "public records", "public feed when available", "INPE · CEMADEN · INMET · ANA"]},
 ["01 / TERRITORIAL SIGNAL", "02 / OFFICIAL STATUS", "03 / RECENT EVENTS", "PRESS MENTIONS · PER DAY", "TOP SOURCES", "REFERENCE REGIONS", "GLOBE · BRAZIL"],
 ["SIGNAL FILTERS", "CATEGORY", "↻ COLLECT LATEST SIGNALS", "Querying public sources…"],
 ["All events", "Rain and floods", "Fires and smoke", "Drought and heat", "Storms"],
 {"inmet_ok": "{n} items found in the public INMET feed.", "inmet_err": "The automatic INMET feed did not respond in this session.", "no_news": "No mentions found for this filter.", "no_events": "No events have been published in the notebook yet.", "map_note": "Markers are reference regions, not active fires or confirmed alerts.", "globe_note": "Drag to rotate. Points = reference regions.", "side1": "V1.4 · Brazil · NOAA + NASA", "side2": "News is not official confirmation.", "updated": "Last query: {t} · Always check official agencies for emergency instructions.", "open": "Open original article ↗", "no_data": "Not enough data right now.", "lang": "Language", "live": "LIVE"},
 ["Amazon", "Pantanal", "Center-West", "Southeast", "South", "Northeast"],
 ["wildfires", "smoke", "drought", "heat", "fire", "rain", "landslides", "storms", "floods", "heavy rain"]),
"es": _t(
 ["Resumen", "Radar de eventos", "Cuaderno de eventos", "Noticias de Brasil", "Centro satelital", "Administración", "Fuentes y método"],
 ["SEÑAL AMBIENTAL DE BRASIL", "RADAR DE EVENTOS", "CUADERNO DE EVENTOS", "SEÑAL DE NOTICIAS", "CENTRO SATELITAL", "ADMINISTRACIÓN", "FUENTES Y MÉTODO"],
 ["Señales oficiales, observaciones y cobertura periodística de eventos climáticos en Brasil.", "Mapa de regiones de referencia para lectura territorial.", "Registro público de eventos documentados.", "Descubrimiento de noticias recientes. Los medios no son confirmación oficial.", "Atmósfera, focos de calor y observación global.", "Registro de eventos, noticias y videos.", "Capas de datos, configuración y limitaciones."],
 {"l": ["REGIONES DE REFERENCIA", "EVENTOS EN EL CUADERNO", "AVISOS DE INMET", "FUENTES OFICIALES"], "n": ["territorio brasileño", "registros públicos", "feed público cuando está disponible", "INPE · CEMADEN · INMET · ANA"]},
 ["01 / SEÑAL TERRITORIAL", "02 / ESTADO OFICIAL", "03 / EVENTOS RECIENTES", "MENCIONES EN PRENSA · POR DÍA", "PRINCIPALES FUENTES", "REGIONES DE REFERENCIA", "GLOBO · BRASIL"],
 ["FILTROS DE SEÑALES", "CATEGORÍA", "↻ RECOGER SEÑALES MÁS RECIENTES", "Consultando fuentes públicas…"],
 ["Todos los eventos", "Lluvias e inundaciones", "Quemas y humo", "Sequía y calor", "Tormentas"],
 {"inmet_ok": "{n} elementos encontrados en el feed público de INMET.", "inmet_err": "El feed automático de INMET no respondió en esta sesión.", "no_news": "No se encontraron menciones para este filtro.", "no_events": "Aún no hay eventos publicados en el cuaderno.", "map_note": "Las marcas son regiones de referencia, no focos activos ni alertas confirmadas.", "globe_note": "Arrastra para girar. Puntos = regiones de referencia.", "side1": "V1.4 · Brasil · NOAA + NASA", "side2": "Las noticias no son confirmación oficial.", "updated": "Última consulta: {t} · Consulta siempre a los organismos oficiales para instrucciones de emergencia.", "open": "Abrir nota original ↗", "no_data": "Sin datos suficientes ahora.", "lang": "Idioma", "live": "EN VIVO"},
 ["Amazonia", "Pantanal", "Centro-Oeste", "Sudeste", "Sur", "Nordeste"],
 ["quemas", "humo", "sequía", "calor", "fuego", "lluvias", "deslizamientos", "tormentas", "inundaciones", "lluvias intensas"]),
"it": _t(
 ["Panoramica", "Radar eventi", "Quaderno eventi", "Notizie dal Brasile", "Centro satellitare", "Amministrazione", "Fonti e metodo"],
 ["SEGNALE AMBIENTALE DEL BRASILE", "RADAR EVENTI", "QUADERNO EVENTI", "SEGNALE NOTIZIE", "CENTRO SATELLITARE", "AMMINISTRAZIONE", "FONTI E METODO"],
 ["Segnali ufficiali, osservazioni e copertura giornalistica degli eventi climatici in Brasile.", "Mappa delle regioni di riferimento per la lettura territoriale.", "Archivio pubblico di eventi documentati.", "Scoperta di notizie recenti. I media non sono conferma ufficiale.", "Atmosfera, focolai di calore e osservazione globale.", "Registrazione di eventi, notizie e video.", "Livelli di dati, configurazione e limiti."],
 {"l": ["REGIONI DI RIFERIMENTO", "EVENTI NEL QUADERNO", "AVVISI INMET", "FONTI UFFICIALI"], "n": ["territorio brasiliano", "registri pubblici", "feed pubblico quando disponibile", "INPE · CEMADEN · INMET · ANA"]},
 ["01 / SEGNALE TERRITORIALE", "02 / STATO UFFICIALE", "03 / EVENTI RECENTI", "MENZIONI SULLA STAMPA · AL GIORNO", "FONTI PRINCIPALI", "REGIONI DI RIFERIMENTO", "GLOBO · BRASILE"],
 ["FILTRI DEI SEGNALI", "CATEGORIA", "↻ RACCOGLI I SEGNALI PIÙ RECENTI", "Consultazione delle fonti pubbliche…"],
 ["Tutti gli eventi", "Piogge e alluvioni", "Incendi e fumo", "Siccità e caldo", "Tempeste"],
 {"inmet_ok": "{n} elementi trovati nel feed pubblico INMET.", "inmet_err": "Il feed automatico INMET non ha risposto in questa sessione.", "no_news": "Nessuna menzione trovata per questo filtro.", "no_events": "Nessun evento ancora pubblicato nel quaderno.", "map_note": "I marcatori sono regioni di riferimento, non focolai attivi né allerte confermate.", "globe_note": "Trascina per ruotare. Punti = regioni di riferimento.", "side1": "V1.4 · Brasile · NOAA + NASA", "side2": "Le notizie non sono conferma ufficiale.", "updated": "Ultima consultazione: {t} · Consulta sempre gli enti ufficiali per le istruzioni di emergenza.", "open": "Apri l'articolo originale ↗", "no_data": "Dati insufficienti al momento.", "lang": "Lingua", "live": "LIVE"},
 ["Amazzonia", "Pantanal", "Centro-Ovest", "Sud-Est", "Sud", "Nord-Est"],
 ["incendi", "fumo", "siccità", "caldo", "fuoco", "piogge", "frane", "tempeste", "alluvioni", "piogge intense"]),
"fr": _t(
 ["Vue d'ensemble", "Radar d'événements", "Carnet d'événements", "Actualités du Brésil", "Centre satellite", "Administration", "Sources et méthode"],
 ["SIGNAL ENVIRONNEMENTAL DU BRÉSIL", "RADAR D'ÉVÉNEMENTS", "CARNET D'ÉVÉNEMENTS", "SIGNAL D'ACTUALITÉS", "CENTRE SATELLITE", "ADMINISTRATION", "SOURCES ET MÉTHODE"],
 ["Signaux officiels, observations et couverture médiatique des événements climatiques au Brésil.", "Carte des régions de référence pour une lecture territoriale.", "Archive publique d'événements documentés.", "Découverte d'actualités récentes. Les médias ne sont pas une confirmation officielle.", "Atmosphère, foyers de chaleur et observation globale.", "Enregistrement d'événements, d'actualités et de vidéos.", "Couches de données, configuration et limites."],
 {"l": ["RÉGIONS DE RÉFÉRENCE", "ÉVÉNEMENTS DU CARNET", "ALERTES INMET", "SOURCES OFFICIELLES"], "n": ["territoire brésilien", "enregistrements publics", "flux public si disponible", "INPE · CEMADEN · INMET · ANA"]},
 ["01 / SIGNAL TERRITORIAL", "02 / STATUT OFFICIEL", "03 / ÉVÉNEMENTS RÉCENTS", "MENTIONS DANS LA PRESSE · PAR JOUR", "PRINCIPALES SOURCES", "RÉGIONS DE RÉFÉRENCE", "GLOBE · BRÉSIL"],
 ["FILTRES DE SIGNAUX", "CATÉGORIE", "↻ COLLECTER LES SIGNAUX RÉCENTS", "Consultation des sources publiques…"],
 ["Tous les événements", "Pluies et inondations", "Incendies et fumée", "Sécheresse et chaleur", "Tempêtes"],
 {"inmet_ok": "{n} éléments trouvés dans le flux public de l'INMET.", "inmet_err": "Le flux automatique de l'INMET n'a pas répondu pendant cette session.", "no_news": "Aucune mention trouvée pour ce filtre.", "no_events": "Aucun événement publié dans le carnet pour le moment.", "map_note": "Les repères sont des régions de référence, pas des foyers actifs ni des alertes confirmées.", "globe_note": "Faites glisser pour tourner. Points = régions de référence.", "side1": "V1.4 · Brésil · NOAA + NASA", "side2": "Les actualités ne sont pas une confirmation officielle.", "updated": "Dernière requête : {t} · Consultez toujours les organismes officiels pour les consignes d'urgence.", "open": "Ouvrir l'article original ↗", "no_data": "Pas assez de données pour l'instant.", "lang": "Langue", "live": "EN DIRECT"},
 ["Amazonie", "Pantanal", "Centre-Ouest", "Sud-Est", "Sud", "Nord-Est"],
 ["incendies", "fumée", "sécheresse", "chaleur", "feu", "pluies", "glissements de terrain", "tempêtes", "inondations", "fortes pluies"]),
"de": _t(
 ["Übersicht", "Ereignisradar", "Ereignisheft", "Nachrichten aus Brasilien", "Satellitenzentrale", "Verwaltung", "Quellen & Methode"],
 ["UMWELTSIGNAL BRASILIEN", "EREIGNISRADAR", "EREIGNISHEFT", "NACHRICHTENSIGNAL", "SATELLITENZENTRALE", "VERWALTUNG", "QUELLEN & METHODE"],
 ["Offizielle Signale, Beobachtungen und Medienberichte zu Klimaereignissen in Brasilien.", "Karte der Referenzregionen zur räumlichen Einordnung.", "Öffentliches Archiv dokumentierter Ereignisse.", "Suche nach aktuellen Nachrichten. Medien sind keine offizielle Bestätigung.", "Atmosphäre, Hitzepunkte und globale Beobachtung.", "Erfassung von Ereignissen, Nachrichten und Videos.", "Datenebenen, Einrichtung und Grenzen."],
 {"l": ["REFERENZREGIONEN", "EREIGNISSE IM HEFT", "INMET-WARNUNGEN", "OFFIZIELLE QUELLEN"], "n": ["brasilianisches Gebiet", "öffentliche Einträge", "öffentlicher Feed, wenn verfügbar", "INPE · CEMADEN · INMET · ANA"]},
 ["01 / RÄUMLICHES SIGNAL", "02 / OFFIZIELLER STATUS", "03 / AKTUELLE EREIGNISSE", "PRESSEERWÄHNUNGEN · PRO TAG", "WICHTIGSTE QUELLEN", "REFERENZREGIONEN", "GLOBUS · BRASILIEN"],
 ["SIGNALFILTER", "KATEGORIE", "↻ NEUESTE SIGNALE ABRUFEN", "Öffentliche Quellen werden abgefragt…"],
 ["Alle Ereignisse", "Regen und Überschwemmungen", "Brände und Rauch", "Dürre und Hitze", "Stürme"],
 {"inmet_ok": "{n} Einträge im öffentlichen INMET-Feed gefunden.", "inmet_err": "Der automatische INMET-Feed hat in dieser Sitzung nicht geantwortet.", "no_news": "Keine Erwähnungen für diesen Filter gefunden.", "no_events": "Im Heft sind noch keine Ereignisse veröffentlicht.", "map_note": "Die Markierungen sind Referenzregionen, keine aktiven Brände und keine bestätigten Warnungen.", "globe_note": "Ziehen zum Drehen. Punkte = Referenzregionen.", "side1": "V1.4 · Brasilien · NOAA + NASA", "side2": "Nachrichten sind keine offizielle Bestätigung.", "updated": "Letzte Abfrage: {t} · Bei Notfällen immer die offiziellen Stellen konsultieren.", "open": "Originalartikel öffnen ↗", "no_data": "Derzeit nicht genug Daten.", "lang": "Sprache", "live": "LIVE"},
 ["Amazonas", "Pantanal", "Mittelwesten", "Südosten", "Süden", "Nordosten"],
 ["Brände", "Rauch", "Dürre", "Hitze", "Feuer", "Regen", "Erdrutsche", "Stürme", "Überschwemmungen", "Starkregen"]),
"zh": _t(
 ["概览", "事件雷达", "事件记录", "巴西新闻", "卫星中心", "管理", "来源与方法"],
 ["巴西环境信号", "事件雷达", "事件记录", "新闻信号", "卫星中心", "管理", "来源与方法"],
 ["巴西气候事件的官方信号、观测与媒体报道。", "用于区域解读的参考区域地图。", "已记录事件的公开档案。", "发现最新新闻。媒体报道不等于官方确认。", "大气、热点与全球观测。", "登记事件、新闻和视频。", "数据层、设置与局限。"],
 {"l": ["参考区域", "记录中的事件", "INMET 预警", "官方来源"], "n": ["巴西领土", "公开记录", "可用时的公开数据源", "INPE · CEMADEN · INMET · ANA"]},
 ["01 / 区域信号", "02 / 官方状态", "03 / 近期事件", "媒体提及 · 每日", "主要来源", "参考区域", "地球仪 · 巴西"],
 ["信号筛选", "类别", "↻ 获取最新信号", "正在查询公开来源…"],
 ["全部事件", "降雨与洪水", "火灾与烟雾", "干旱与高温", "风暴"],
 {"inmet_ok": "在 INMET 公开数据源中找到 {n} 条。", "inmet_err": "本次会话中 INMET 自动数据源没有响应。", "no_news": "该筛选条件下未找到相关报道。", "no_events": "记录中尚无已发布的事件。", "map_note": "标记为参考区域，并非活跃火点或已确认的预警。", "globe_note": "拖动旋转。点 = 参考区域。", "side1": "V1.4 · 巴西 · NOAA + NASA", "side2": "新闻不等于官方确认。", "updated": "最近查询：{t} · 紧急情况请始终以官方机构的指示为准。", "open": "打开原文 ↗", "no_data": "目前数据不足。", "lang": "语言", "live": "实时"},
 ["亚马孙", "潘塔纳尔", "中西部", "东南部", "南部", "东北部"],
 ["火灾", "烟雾", "干旱", "高温", "火", "降雨", "山体滑坡", "风暴", "洪水", "强降雨"]),
"ar": _t(
 ["نظرة عامة", "رادار الأحداث", "سجل الأحداث", "أخبار البرازيل", "مركز الأقمار الصناعية", "الإدارة", "المصادر والمنهجية"],
 ["الإشارة البيئية للبرازيل", "رادار الأحداث", "سجل الأحداث", "إشارة الأخبار", "مركز الأقمار الصناعية", "الإدارة", "المصادر والمنهجية"],
 ["إشارات رسمية ومشاهدات وتغطية صحفية للأحداث المناخية في البرازيل.", "خريطة المناطق المرجعية للقراءة الإقليمية.", "أرشيف عام للأحداث الموثقة.", "اكتشاف الأخبار الحديثة. الإعلام ليس تأكيدًا رسميًا.", "الغلاف الجوي وبؤر الحرارة والرصد العالمي.", "تسجيل الأحداث والأخبار والفيديوهات.", "طبقات البيانات والإعداد والقيود."],
 {"l": ["المناطق المرجعية", "أحداث في السجل", "تحذيرات INMET", "المصادر الرسمية"], "n": ["الأراضي البرازيلية", "سجلات عامة", "خلاصة عامة عند توفرها", "INPE · CEMADEN · INMET · ANA"]},
 ["01 / الإشارة الإقليمية", "02 / الحالة الرسمية", "03 / أحداث حديثة", "الإشارات في الصحافة · يوميًا", "أهم المصادر", "المناطق المرجعية", "الكرة الأرضية · البرازيل"],
 ["مرشحات الإشارات", "الفئة", "↻ جمع أحدث الإشارات", "جارٍ الاستعلام عن المصادر العامة…"],
 ["جميع الأحداث", "الأمطار والفيضانات", "الحرائق والدخان", "الجفاف والحرارة", "العواصف"],
 {"inmet_ok": "تم العثور على {n} عنصرًا في الخلاصة العامة لـ INMET.", "inmet_err": "لم تستجب الخلاصة الآلية لـ INMET في هذه الجلسة.", "no_news": "لم يتم العثور على إشارات لهذا المرشح.", "no_events": "لا توجد أحداث منشورة في السجل بعد.", "map_note": "العلامات مناطق مرجعية، وليست حرائق نشطة ولا تنبيهات مؤكدة.", "globe_note": "اسحب للتدوير. النقاط = مناطق مرجعية.", "side1": "V1.4 · البرازيل · NOAA + NASA", "side2": "الأخبار ليست تأكيدًا رسميًا.", "updated": "آخر استعلام: {t} · ارجع دائمًا إلى الجهات الرسمية لتعليمات الطوارئ.", "open": "فتح المقال الأصلي ↗", "no_data": "لا توجد بيانات كافية الآن.", "lang": "اللغة", "live": "مباشر"},
 ["الأمازون", "بانتانال", "الوسط الغربي", "الجنوب الشرقي", "الجنوب", "الشمال الشرقي"],
 ["الحرائق", "الدخان", "الجفاف", "الحرارة", "النار", "الأمطار", "الانهيارات الأرضية", "العواصف", "الفيضانات", "الأمطار الغزيرة"]),
"el": _t(
 ["Επισκόπηση", "Ραντάρ συμβάντων", "Ημερολόγιο συμβάντων", "Ειδήσεις Βραζιλίας", "Κέντρο δορυφόρων", "Διαχείριση", "Πηγές και μέθοδος"],
 ["ΠΕΡΙΒΑΛΛΟΝΤΙΚΟ ΣΗΜΑ ΒΡΑΖΙΛΙΑΣ", "ΡΑΝΤΑΡ ΣΥΜΒΑΝΤΩΝ", "ΗΜΕΡΟΛΟΓΙΟ ΣΥΜΒΑΝΤΩΝ", "ΣΗΜΑ ΕΙΔΗΣΕΩΝ", "ΚΕΝΤΡΟ ΔΟΡΥΦΟΡΩΝ", "ΔΙΑΧΕΙΡΙΣΗ", "ΠΗΓΕΣ ΚΑΙ ΜΕΘΟΔΟΣ"],
 ["Επίσημα σήματα, παρατηρήσεις και δημοσιογραφική κάλυψη κλιματικών συμβάντων στη Βραζιλία.", "Χάρτης περιοχών αναφοράς για χωρική ανάγνωση.", "Δημόσιο αρχείο τεκμηριωμένων συμβάντων.", "Ανακάλυψη πρόσφατων ειδήσεων. Τα μέσα δεν αποτελούν επίσημη επιβεβαίωση.", "Ατμόσφαιρα, εστίες θερμότητας και παγκόσμια παρατήρηση.", "Καταχώριση συμβάντων, ειδήσεων και βίντεο.", "Επίπεδα δεδομένων, ρύθμιση και περιορισμοί."],
 {"l": ["ΠΕΡΙΟΧΕΣ ΑΝΑΦΟΡΑΣ", "ΣΥΜΒΑΝΤΑ ΣΤΟ ΗΜΕΡΟΛΟΓΙΟ", "ΠΡΟΕΙΔΟΠΟΙΗΣΕΙΣ INMET", "ΕΠΙΣΗΜΕΣ ΠΗΓΕΣ"], "n": ["βραζιλιάνικο έδαφος", "δημόσιες εγγραφές", "δημόσια ροή όταν υπάρχει", "INPE · CEMADEN · INMET · ANA"]},
 ["01 / ΧΩΡΙΚΟ ΣΗΜΑ", "02 / ΕΠΙΣΗΜΗ ΚΑΤΑΣΤΑΣΗ", "03 / ΠΡΟΣΦΑΤΑ ΣΥΜΒΑΝΤΑ", "ΑΝΑΦΟΡΕΣ ΣΤΟΝ ΤΥΠΟ · ΑΝΑ ΗΜΕΡΑ", "ΚΥΡΙΕΣ ΠΗΓΕΣ", "ΠΕΡΙΟΧΕΣ ΑΝΑΦΟΡΑΣ", "ΥΔΡΟΓΕΙΟΣ · ΒΡΑΖΙΛΙΑ"],
 ["ΦΙΛΤΡΑ ΣΗΜΑΤΩΝ", "ΚΑΤΗΓΟΡΙΑ", "↻ ΣΥΛΛΟΓΗ ΠΡΟΣΦΑΤΩΝ ΣΗΜΑΤΩΝ", "Αναζήτηση δημόσιων πηγών…"],
 ["Όλα τα συμβάντα", "Βροχές και πλημμύρες", "Πυρκαγιές και καπνός", "Ξηρασία και ζέστη", "Καταιγίδες"],
 {"inmet_ok": "Βρέθηκαν {n} στοιχεία στη δημόσια ροή του INMET.", "inmet_err": "Η αυτόματη ροή του INMET δεν απάντησε σε αυτή τη συνεδρία.", "no_news": "Δεν βρέθηκαν αναφορές για αυτό το φίλτρο.", "no_events": "Δεν υπάρχουν ακόμη δημοσιευμένα συμβάντα στο ημερολόγιο.", "map_note": "Οι σημάνσεις είναι περιοχές αναφοράς, όχι ενεργές εστίες ούτε επιβεβαιωμένες ειδοποιήσεις.", "globe_note": "Σύρετε για περιστροφή. Σημεία = περιοχές αναφοράς.", "side1": "V1.4 · Βραζιλία · NOAA + NASA", "side2": "Οι ειδήσεις δεν αποτελούν επίσημη επιβεβαίωση.", "updated": "Τελευταίο ερώτημα: {t} · Συμβουλευτείτε πάντα τους επίσημους φορείς για οδηγίες έκτακτης ανάγκης.", "open": "Άνοιγμα αρχικού άρθρου ↗", "no_data": "Δεν υπάρχουν αρκετά δεδομένα αυτή τη στιγμή.", "lang": "Γλώσσα", "live": "ΖΩΝΤΑΝΑ"},
 ["Αμαζονία", "Παντανάλ", "Κεντροδυτική", "Νοτιοανατολική", "Νότια", "Βορειοανατολική"],
 ["πυρκαγιές", "καπνός", "ξηρασία", "ζέστη", "φωτιά", "βροχές", "κατολισθήσεις", "καταιγίδες", "πλημμύρες", "έντονες βροχές"]),
"af": _t(
 ["Oorsig", "Gebeurtenisradar", "Gebeurtenisboek", "Nuus uit Brasilië", "Satellietsentrum", "Administrasie", "Bronne en metode"],
 ["BRASILIË SE OMGEWINGSSEIN", "GEBEURTENISRADAR", "GEBEURTENISBOEK", "NUUSSEIN", "SATELLIETSENTRUM", "ADMINISTRASIE", "BRONNE EN METODE"],
 ["Amptelike seine, waarnemings en mediadekking van klimaatgebeure in Brasilië.", "Kaart van verwysingsgebiede vir ruimtelike lees.", "Openbare argief van gedokumenteerde gebeure.", "Ontdekking van onlangse nuus. Media is nie amptelike bevestiging nie.", "Atmosfeer, hitte-kolle en wêreldwye waarneming.", "Registrasie van gebeure, nuus en video's.", "Datalae, opstelling en beperkings."],
 {"l": ["VERWYSINGSGEBIEDE", "GEBEURE IN DIE BOEK", "INMET-WAARSKUWINGS", "AMPTELIKE BRONNE"], "n": ["Brasiliaanse gebied", "openbare rekords", "openbare voer indien beskikbaar", "INPE · CEMADEN · INMET · ANA"]},
 ["01 / RUIMTELIKE SEIN", "02 / AMPTELIKE STATUS", "03 / ONLANGSE GEBEURE", "PERSMELDINGS · PER DAG", "BELANGRIKSTE BRONNE", "VERWYSINGSGEBIEDE", "GLOBE · BRASILIË"],
 ["SEINFILTERS", "KATEGORIE", "↻ SAAMLEES NUUTSTE SEINE", "Raadpleeg openbare bronne…"],
 ["Alle gebeure", "Reën en vloede", "Brande en rook", "Droogte en hitte", "Storms"],
 {"inmet_ok": "{n} items gevind in die openbare INMET-voer.", "inmet_err": "Die outomatiese INMET-voer het nie in hierdie sessie gereageer nie.", "no_news": "Geen meldings gevind vir hierdie filter nie.", "no_events": "Nog geen gebeure is in die boek gepubliseer nie.", "map_note": "Die merkers is verwysingsgebiede, nie aktiewe brande of bevestigde waarskuwings nie.", "globe_note": "Sleep om te draai. Kolle = verwysingsgebiede.", "side1": "V1.4 · Brasilië · NOAA + NASA", "side2": "Nuus is nie amptelike bevestiging nie.", "updated": "Laaste navraag: {t} · Raadpleeg altyd die amptelike instansies vir noodinstruksies.", "open": "Maak oorspronklike artikel oop ↗", "no_data": "Nou nie genoeg data nie.", "lang": "Taal", "live": "LEWENDIG"},
 ["Amasone", "Pantanal", "Sentraal-Wes", "Suidoos", "Suid", "Noordoos"],
 ["brande", "rook", "droogte", "hitte", "vuur", "reën", "grondskuiwe", "storms", "vloede", "swaar reën"]),
}
