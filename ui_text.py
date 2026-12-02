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


# =====================================================================
# V1.5 — textos adicionais (Notícias do Brasil, globo clicável, Fontes e Créditos)
# =====================================================================
_NEWS = {
"pt": dict(brief="BRIEFING DE 5 MINUTOS", top="AS 5 MANCHETES DO DIA", cov="COBERTURA POR REGIÃO", reg="NOTÍCIAS POR REGIÃO",
  off="FONTES OFICIAIS PARA CONSULTAR", read="Ler notícia original ↗", offlink="Consultar fonte oficial ↗",
  tiers=("OFICIAL", "ESPECIALIZADA", "JORNALISMO"), none="Nenhuma notícia encontrada para esta região agora.",
  srcs="{ok} de {n} fontes responderam", kl=("NOTÍCIAS · 24 H", "REGIÕES COM COBERTURA", "FONTES ATIVAS", "AVISOS OFICIAIS"),
  kn=("últimas 24 horas", "de 6 áreas", "portais brasileiros", "INMET"), mins="≈ {m} min de leitura",
  hint="Notícia é sinal de mídia, não confirmação oficial. Em emergências, consulte sempre os órgãos oficiais.",
  regs=("Nacional", "Norte", "Nordeste", "Centro-Oeste", "Sudeste", "Sul")),
"en": dict(brief="5-MINUTE BRIEFING", top="TODAY'S 5 HEADLINES", cov="COVERAGE BY REGION", reg="NEWS BY REGION",
  off="OFFICIAL SOURCES TO CHECK", read="Read original story ↗", offlink="Check official source ↗",
  tiers=("OFFICIAL", "SPECIALIZED", "NEWS MEDIA"), none="No news found for this region right now.",
  srcs="{ok} of {n} sources responded", kl=("NEWS · 24 H", "REGIONS COVERED", "ACTIVE SOURCES", "OFFICIAL WARNINGS"),
  kn=("last 24 hours", "of 6 areas", "Brazilian outlets", "INMET"), mins="≈ {m} min read",
  hint="News is a media signal, not official confirmation. In emergencies, always check the official agencies.",
  regs=("National", "North", "Northeast", "Central-West", "Southeast", "South")),
"es": dict(brief="BRIEFING DE 5 MINUTOS", top="LOS 5 TITULARES DEL DÍA", cov="COBERTURA POR REGIÓN", reg="NOTICIAS POR REGIÓN",
  off="FUENTES OFICIALES PARA CONSULTAR", read="Leer la noticia original ↗", offlink="Consultar fuente oficial ↗",
  tiers=("OFICIAL", "ESPECIALIZADA", "PERIODISMO"), none="No se encontraron noticias para esta región ahora.",
  srcs="{ok} de {n} fuentes respondieron", kl=("NOTICIAS · 24 H", "REGIONES CON COBERTURA", "FUENTES ACTIVAS", "AVISOS OFICIALES"),
  kn=("últimas 24 horas", "de 6 áreas", "portales brasileños", "INMET"), mins="≈ {m} min de lectura",
  hint="La noticia es una señal de prensa, no una confirmación oficial. En emergencias, consulte siempre a los organismos oficiales.",
  regs=("Nacional", "Norte", "Nordeste", "Centro-Oeste", "Sudeste", "Sur")),
"it": dict(brief="BRIEFING DI 5 MINUTI", top="I 5 TITOLI DEL GIORNO", cov="COPERTURA PER REGIONE", reg="NOTIZIE PER REGIONE",
  off="FONTI UFFICIALI DA CONSULTARE", read="Leggi la notizia originale ↗", offlink="Consulta la fonte ufficiale ↗",
  tiers=("UFFICIALE", "SPECIALIZZATA", "GIORNALISMO"), none="Nessuna notizia trovata per questa regione al momento.",
  srcs="{ok} fonti su {n} hanno risposto", kl=("NOTIZIE · 24 H", "REGIONI COPERTE", "FONTI ATTIVE", "AVVISI UFFICIALI"),
  kn=("ultime 24 ore", "su 6 aree", "portali brasiliani", "INMET"), mins="≈ {m} min di lettura",
  hint="La notizia è un segnale mediatico, non una conferma ufficiale. In caso di emergenza consulta sempre gli enti ufficiali.",
  regs=("Nazionale", "Nord", "Nordest", "Centro-Ovest", "Sudest", "Sud")),
"fr": dict(brief="BRIEFING DE 5 MINUTES", top="LES 5 TITRES DU JOUR", cov="COUVERTURE PAR RÉGION", reg="ACTUALITÉS PAR RÉGION",
  off="SOURCES OFFICIELLES À CONSULTER", read="Lire l'article original ↗", offlink="Consulter la source officielle ↗",
  tiers=("OFFICIELLE", "SPÉCIALISÉE", "PRESSE"), none="Aucune actualité trouvée pour cette région pour le moment.",
  srcs="{ok} sources sur {n} ont répondu", kl=("ACTUALITÉS · 24 H", "RÉGIONS COUVERTES", "SOURCES ACTIVES", "ALERTES OFFICIELLES"),
  kn=("dernières 24 heures", "sur 6 zones", "portails brésiliens", "INMET"), mins="≈ {m} min de lecture",
  hint="Une actualité est un signal médiatique, pas une confirmation officielle. En cas d'urgence, consultez toujours les organismes officiels.",
  regs=("National", "Nord", "Nord-Est", "Centre-Ouest", "Sud-Est", "Sud")),
"de": dict(brief="5-MINUTEN-BRIEFING", top="DIE 5 SCHLAGZEILEN DES TAGES", cov="ABDECKUNG NACH REGION", reg="NACHRICHTEN NACH REGION",
  off="OFFIZIELLE QUELLEN ZUM NACHSCHLAGEN", read="Originalartikel lesen ↗", offlink="Offizielle Quelle ansehen ↗",
  tiers=("OFFIZIELL", "FACHMEDIUM", "JOURNALISMUS"), none="Derzeit keine Nachrichten für diese Region gefunden.",
  srcs="{ok} von {n} Quellen haben geantwortet", kl=("NACHRICHTEN · 24 H", "ABGEDECKTE REGIONEN", "AKTIVE QUELLEN", "OFFIZIELLE WARNUNGEN"),
  kn=("letzte 24 Stunden", "von 6 Gebieten", "brasilianische Portale", "INMET"), mins="≈ {m} Min. Lesezeit",
  hint="Eine Nachricht ist ein Mediensignal, keine offizielle Bestätigung. Im Notfall immer die offiziellen Stellen konsultieren.",
  regs=("National", "Norden", "Nordosten", "Mittelwesten", "Südosten", "Süden")),
"zh": dict(brief="5分钟简报", top="今日5大头条", cov="各地区覆盖情况", reg="按地区查看新闻",
  off="可查阅的官方来源", read="阅读原文 ↗", offlink="查看官方来源 ↗",
  tiers=("官方", "专业媒体", "新闻媒体"), none="目前未找到该地区的新闻。",
  srcs="{n} 个来源中有 {ok} 个响应", kl=("新闻 · 24小时", "覆盖地区", "活跃来源", "官方预警"),
  kn=("过去24小时", "共6个区域", "巴西媒体", "INMET"), mins="约 {m} 分钟阅读",
  hint="新闻只是媒体信号，并非官方确认。紧急情况下请始终以官方机构为准。",
  regs=("全国", "北部", "东北部", "中西部", "东南部", "南部")),
"ar": dict(brief="موجز في 5 دقائق", top="أهم 5 عناوين اليوم", cov="التغطية حسب المنطقة", reg="الأخبار حسب المنطقة",
  off="مصادر رسمية للرجوع إليها", read="اقرأ الخبر الأصلي ↗", offlink="راجع المصدر الرسمي ↗",
  tiers=("رسمي", "متخصص", "صحافة"), none="لم يتم العثور على أخبار لهذه المنطقة الآن.",
  srcs="استجابت {ok} من {n} مصادر", kl=("الأخبار · 24 ساعة", "المناطق المغطاة", "المصادر النشطة", "تحذيرات رسمية"),
  kn=("آخر 24 ساعة", "من 6 مناطق", "مواقع برازيلية", "INMET"), mins="≈ {m} دقيقة قراءة",
  hint="الخبر إشارة إعلامية وليس تأكيدًا رسميًا. في الطوارئ راجع دائمًا الجهات الرسمية.",
  regs=("وطني", "الشمال", "الشمال الشرقي", "الغرب الأوسط", "الجنوب الشرقي", "الجنوب")),
"el": dict(brief="ΕΝΗΜΕΡΩΣΗ 5 ΛΕΠΤΩΝ", top="ΟΙ 5 ΤΙΤΛΟΙ ΤΗΣ ΗΜΕΡΑΣ", cov="ΚΑΛΥΨΗ ΑΝΑ ΠΕΡΙΦΕΡΕΙΑ", reg="ΕΙΔΗΣΕΙΣ ΑΝΑ ΠΕΡΙΦΕΡΕΙΑ",
  off="ΕΠΙΣΗΜΕΣ ΠΗΓΕΣ ΓΙΑ ΕΛΕΓΧΟ", read="Διαβάστε το πρωτότυπο ↗", offlink="Δείτε την επίσημη πηγή ↗",
  tiers=("ΕΠΙΣΗΜΗ", "ΕΞΕΙΔΙΚΕΥΜΕΝΗ", "ΔΗΜΟΣΙΟΓΡΑΦΙΑ"), none="Δεν βρέθηκαν ειδήσεις για αυτή την περιφέρεια αυτή τη στιγμή.",
  srcs="{ok} από {n} πηγές απάντησαν", kl=("ΕΙΔΗΣΕΙΣ · 24 Ω", "ΠΕΡΙΦΕΡΕΙΕΣ ΜΕ ΚΑΛΥΨΗ", "ΕΝΕΡΓΕΣ ΠΗΓΕΣ", "ΕΠΙΣΗΜΕΣ ΠΡΟΕΙΔΟΠΟΙΗΣΕΙΣ"),
  kn=("τελευταίες 24 ώρες", "από 6 περιοχές", "βραζιλιάνικα portals", "INMET"), mins="≈ {m} λεπτά ανάγνωσης",
  hint="Μια είδηση είναι σήμα των μέσων, όχι επίσημη επιβεβαίωση. Σε έκτακτη ανάγκη συμβουλευτείτε πάντα τις επίσημες αρχές.",
  regs=("Εθνικά", "Βορράς", "Βορειοανατολικά", "Κεντροδυτικά", "Νοτιοανατολικά", "Νότος")),
"af": dict(brief="5-MINUTE-OPSOMMING", top="DIE DAG SE 5 opskrifte".upper(), cov="DEKKING PER STREEK", reg="NUUS PER STREEK",
  off="AMPTELIKE BRONNE OM NA TE KYK", read="Lees die oorspronklike berig ↗", offlink="Raadpleeg die amptelike bron ↗",
  tiers=("AMPTELIK", "GESPESIALISEERD", "JOERNALISTIEK"), none="Geen nuus vir hierdie streek op die oomblik nie.",
  srcs="{ok} van {n} bronne het gereageer", kl=("NUUS · 24 U", "STREKE GEDEK", "AKTIEWE BRONNE", "AMPTELIKE WAARSKUWINGS"),
  kn=("laaste 24 uur", "van 6 gebiede", "Brasiliaanse portale", "INMET"), mins="≈ {m} min leestyd",
  hint="Nuus is 'n media-sein, nie amptelike bevestiging nie. Raadpleeg in noodgevalle altyd die amptelike owerhede.",
  regs=("Nasionaal", "Noord", "Noordoos", "Sentraal-Wes", "Suidoos", "Suid")),
}

# globo clicável + legenda + painel
_GLOBE = {
"pt": dict(note="Arraste para girar · toque num ponto para ver os detalhes", reg="Região de referência", ev="Evento do caderno", open="Abrir fonte ↗", noloc="{n} evento(s) sem UF não aparecem no mapa."),
"en": dict(note="Drag to rotate · tap a point for details", reg="Reference region", ev="Notebook event", open="Open source ↗", noloc="{n} event(s) without a state are not on the map."),
"es": dict(note="Arrastra para girar · toca un punto para ver detalles", reg="Región de referencia", ev="Evento del cuaderno", open="Abrir fuente ↗", noloc="{n} evento(s) sin estado no aparecen en el mapa."),
"it": dict(note="Trascina per ruotare · tocca un punto per i dettagli", reg="Regione di riferimento", ev="Evento del quaderno", open="Apri la fonte ↗", noloc="{n} evento/i senza stato non compaiono sulla mappa."),
"fr": dict(note="Faites glisser pour tourner · touchez un point pour les détails", reg="Région de référence", ev="Événement du carnet", open="Ouvrir la source ↗", noloc="{n} événement(s) sans État n'apparaissent pas sur la carte."),
"de": dict(note="Ziehen zum Drehen · Punkt antippen für Details", reg="Referenzregion", ev="Ereignis aus dem Notizbuch", open="Quelle öffnen ↗", noloc="{n} Ereignis(se) ohne Bundesstaat erscheinen nicht auf der Karte."),
"zh": dict(note="拖动旋转 · 点击圆点查看详情", reg="参考区域", ev="记事本事件", open="打开来源 ↗", noloc="{n} 个未填写州的事件不会显示在地图上。"),
"ar": dict(note="اسحب للتدوير · المس نقطة لعرض التفاصيل", reg="منطقة مرجعية", ev="حدث من الدفتر", open="افتح المصدر ↗", noloc="{n} حدث بدون ولاية لا يظهر على الخريطة."),
"el": dict(note="Σύρετε για περιστροφή · πατήστε ένα σημείο για λεπτομέρειες", reg="Περιοχή αναφοράς", ev="Συμβάν σημειωματαρίου", open="Άνοιγμα πηγής ↗", noloc="{n} συμβάν(τα) χωρίς πολιτεία δεν εμφανίζονται στον χάρτη."),
"af": dict(note="Sleep om te draai · tik 'n punt vir besonderhede", reg="Verwysingstreek", ev="Notaboek-gebeurtenis", open="Maak bron oop ↗", noloc="{n} gebeurtenis(se) sonder staat verskyn nie op die kaart nie."),
}

# página Fontes e Créditos (modelo do El Niño ML Forecast)
_SRC = {
"pt": dict(nav="Fontes e créditos", label="FONTES E CRÉDITOS", title="Fontes e bases de dados", tech="TECNOLOGIAS UTILIZADAS",
  ftitle="ANHANGA ENVIRONMENTAL SIGNAL", fdesc="Painel de sinais ambientais do Brasil. Combina fontes oficiais, observação por satélite, jornalismo brasileiro e registros editoriais, sempre separados por tipo de informação.",
  flinks="Projeto de", site="Portfólio"),
"en": dict(nav="Sources & credits", label="SOURCES & CREDITS", title="Sources & databases", tech="TECHNOLOGIES USED",
  ftitle="ANHANGA ENVIRONMENTAL SIGNAL", fdesc="Brazil environmental signal dashboard. It combines official sources, satellite observation, Brazilian journalism and editorial records, always kept apart by type of information.",
  flinks="Project by", site="Portfolio"),
"es": dict(nav="Fuentes y créditos", label="FUENTES Y CRÉDITOS", title="Fuentes y bases de datos", tech="TECNOLOGÍAS UTILIZADAS",
  ftitle="ANHANGA ENVIRONMENTAL SIGNAL", fdesc="Panel de señales ambientales de Brasil. Combina fuentes oficiales, observación satelital, periodismo brasileño y registros editoriales, siempre separados por tipo de información.",
  flinks="Proyecto de", site="Portafolio"),
"it": dict(nav="Fonti e crediti", label="FONTI E CREDITI", title="Fonti e banche dati", tech="TECNOLOGIE UTILIZZATE",
  ftitle="ANHANGA ENVIRONMENTAL SIGNAL", fdesc="Pannello di segnali ambientali del Brasile. Combina fonti ufficiali, osservazione satellitare, giornalismo brasiliano e registri editoriali, sempre separati per tipo di informazione.",
  flinks="Progetto di", site="Portfolio"),
"fr": dict(nav="Sources et crédits", label="SOURCES ET CRÉDITS", title="Sources et bases de données", tech="TECHNOLOGIES UTILISÉES",
  ftitle="ANHANGA ENVIRONMENTAL SIGNAL", fdesc="Tableau de bord des signaux environnementaux du Brésil. Il combine sources officielles, observation satellitaire, journalisme brésilien et registres éditoriaux, toujours séparés par type d'information.",
  flinks="Projet de", site="Portfolio"),
"de": dict(nav="Quellen & Credits", label="QUELLEN & CREDITS", title="Quellen & Datenbanken", tech="VERWENDETE TECHNOLOGIEN",
  ftitle="ANHANGA ENVIRONMENTAL SIGNAL", fdesc="Dashboard für Umweltsignale in Brasilien. Es verbindet offizielle Quellen, Satellitenbeobachtung, brasilianischen Journalismus und redaktionelle Einträge, stets nach Informationsart getrennt.",
  flinks="Projekt von", site="Portfolio"),
"zh": dict(nav="来源与致谢", label="来源与致谢", title="来源与数据库", tech="使用的技术",
  ftitle="ANHANGA ENVIRONMENTAL SIGNAL", fdesc="巴西环境信号面板。整合官方来源、卫星观测、巴西新闻报道和编辑记录，并始终按信息类型分开呈现。",
  flinks="项目作者", site="作品集"),
"ar": dict(nav="المصادر والاعتمادات", label="المصادر والاعتمادات", title="المصادر وقواعد البيانات", tech="التقنيات المستخدمة",
  ftitle="ANHANGA ENVIRONMENTAL SIGNAL", fdesc="لوحة الإشارات البيئية في البرازيل. تجمع بين المصادر الرسمية والرصد بالأقمار الصناعية والصحافة البرازيلية والسجلات التحريرية، مع الفصل دائمًا بين أنواع المعلومات.",
  flinks="مشروع من", site="الحقيبة"),
"el": dict(nav="Πηγές & πιστώσεις", label="ΠΗΓΕΣ & ΠΙΣΤΩΣΕΙΣ", title="Πηγές & βάσεις δεδομένων", tech="ΤΕΧΝΟΛΟΓΙΕΣ ΠΟΥ ΧΡΗΣΙΜΟΠΟΙΗΘΗΚΑΝ",
  ftitle="ANHANGA ENVIRONMENTAL SIGNAL", fdesc="Πίνακας περιβαλλοντικών σημάτων της Βραζιλίας. Συνδυάζει επίσημες πηγές, δορυφορική παρατήρηση, βραζιλιάνικη δημοσιογραφία και συντακτικές καταχωρίσεις, πάντα χωριστά ανά τύπο πληροφορίας.",
  flinks="Έργο του", site="Χαρτοφυλάκιο"),
"af": dict(nav="Bronne en erkennings", label="BRONNE EN ERKENNINGS", title="Bronne en databasisse", tech="TEGNOLOGIEË GEBRUIK",
  ftitle="ANHANGA ENVIRONMENTAL SIGNAL", fdesc="Brasilië se omgewingsseinpaneel. Dit kombineer amptelike bronne, satellietwaarneming, Brasiliaanse joernalistiek en redaksionele rekords, altyd geskei volgens tipe inligting.",
  flinks="Projek deur", site="Portefeulje"),
}

# fontes e créditos: (sigla, nome, {pt,en,es}, cor) — outros idiomas usam o texto em inglês
SOURCE_CREDITS = [
 ("INPE", "INPE — Programa Queimadas", {
   "pt": "Focos de calor e incêndios detectados por satélite, quase em tempo real. data.inpe.br/queimadas",
   "en": "Heat spots and fires detected by satellite, almost in real time. data.inpe.br/queimadas",
   "es": "Focos de calor e incendios detectados por satélite, casi en tiempo real. data.inpe.br/queimadas"}, "#e5533d"),
 ("TERRABRASILIS", "INPE — TerraBrasilis (PRODES / DETER)", {
   "pt": "Desmatamento e uso da terra por bioma. terrabrasilis.dpi.inpe.br",
   "en": "Deforestation and land use by biome. terrabrasilis.dpi.inpe.br",
   "es": "Deforestación y uso de la tierra por bioma. terrabrasilis.dpi.inpe.br"}, "#2f9e63"),
 ("CEMADEN", "CEMADEN — Mapa interativo", {
   "pt": "Chuva, pluviômetros, radar e risco de desastres naturais. gov.br/cemaden",
   "en": "Rainfall, rain gauges, radar and natural-disaster risk. gov.br/cemaden",
   "es": "Lluvia, pluviómetros, radar y riesgo de desastres naturales. gov.br/cemaden"}, "#1f78b4"),
 ("INMET", "INMET — Avisos meteorológicos", {
   "pt": "Avisos oficiais por área e severidade (feed público). alertas2.inmet.gov.br",
   "en": "Official warnings by area and severity (public feed). alertas2.inmet.gov.br",
   "es": "Avisos oficiales por área y severidad (feed público). alertas2.inmet.gov.br"}, "#d98a1c"),
 ("ANA", "ANA — HidroWeb", {
   "pt": "Dados hidrológicos e estações de monitoramento de rios e reservatórios. snirh.gov.br/hidroweb",
   "en": "Hydrological data and monitoring stations for rivers and reservoirs. snirh.gov.br/hidroweb",
   "es": "Datos hidrológicos y estaciones de monitoreo de ríos y embalses. snirh.gov.br/hidroweb"}, "#0b7285"),
 ("NASA FIRMS", "NASA FIRMS — Active Fires", {
   "pt": "Detecções térmicas VIIRS/MODIS para triagem territorial. firms.modaps.eosdis.nasa.gov",
   "en": "VIIRS/MODIS thermal detections for territorial screening. firms.modaps.eosdis.nasa.gov",
   "es": "Detecciones térmicas VIIRS/MODIS para el análisis territorial. firms.modaps.eosdis.nasa.gov"}, "#c2410c"),
 ("NOAA GOES-19", "NOAA / NESDIS — GOES-19", {
   "pt": "Imagens geoestacionárias da América do Sul (GeoColor, infravermelho, vapor d'água). goes.noaa.gov",
   "en": "Geostationary imagery of South America (GeoColor, infrared, water vapor). goes.noaa.gov",
   "es": "Imágenes geoestacionarias de Sudamérica (GeoColor, infrarrojo, vapor de agua). goes.noaa.gov"}, "#3b5bdb"),
 ("NASA GIBS", "NASA GIBS / Worldview", {
   "pt": "Imagens globais em camadas (VIIRS, MODIS). worldview.earthdata.nasa.gov",
   "en": "Global layered imagery (VIIRS, MODIS). worldview.earthdata.nasa.gov",
   "es": "Imágenes globales por capas (VIIRS, MODIS). worldview.earthdata.nasa.gov"}, "#5f3dc4"),
 ("JORNALISMO", "Agência Brasil · G1 · UOL · R7", {
   "pt": "Jornalismo nacional e regional sobre clima, queimadas, enchentes e meio ambiente. Notícia é sinal de mídia, não confirmação oficial.",
   "en": "National and regional journalism on climate, fires, floods and the environment. News is a media signal, not official confirmation.",
   "es": "Periodismo nacional y regional sobre clima, incendios, inundaciones y medio ambiente. La noticia es una señal de prensa, no una confirmación oficial."}, "#a16207"),
 ("ESPECIALIZADA", "((o))eco · Agência Pública · Mongabay Brasil · ClimaInfo", {
   "pt": "Jornalismo ambiental especializado: Amazônia, biodiversidade, mineração, conflitos socioambientais, energia e clima.",
   "en": "Specialized environmental journalism: Amazon, biodiversity, mining, socio-environmental conflicts, energy and climate.",
   "es": "Periodismo ambiental especializado: Amazonía, biodiversidad, minería, conflictos socioambientales, energía y clima."}, "#2b8a3e"),
 ("CADERNO", "Caderno de Eventos (Supabase)", {
   "pt": "Registros editoriais do autor, com fonte e vídeo, publicados após conferência.",
   "en": "Editorial records by the author, with source and video, published after checking.",
   "es": "Registros editoriales del autor, con fuente y video, publicados tras su verificación."}, "#6741d9"),
 ("AUTORIA", "Amauri Almeida", {
   "pt": "Concepção, curadoria dos dados e desenvolvimento do painel.",
   "en": "Concept, data curation and dashboard development.",
   "es": "Concepción, curaduría de datos y desarrollo del panel."}, "#0d3b6e"),
]
TECH_BADGES = ["Python", "Streamlit", "Plotly", "Folium", "globe.gl", "Pandas", "Supabase", "RSS", "INPE", "NASA FIRMS", "GOES-19", "INMET"]

for _c in CODES:
    UI[_c]["news"] = _NEWS[_c]
    UI[_c]["globe"] = _GLOBE[_c]
    UI[_c]["src"] = _SRC[_c]
    UI[_c]["nav"]["Sources & Method"] = _SRC[_c]["nav"]
    UI[_c]["title"]["Sources & Method"] = _SRC[_c]["nav"].upper()
    UI[_c]["msg"]["side1"] = UI[_c]["msg"]["side1"].replace("V1.4", "V1.5")
    UI[_c]["msg"]["globe_note"] = _GLOBE[_c]["note"]

for _c in CODES:
    UI[_c]["sub"]["Sources & Method"] = _SRC[_c]["fdesc"].split(". ")[0].rstrip(".") + "."


# =====================================================================
# V1.6 — aba Território (hexágonos de ≈25 km; lentes de fogo, risco, seca, bioma e sinais)
# =====================================================================
PAGES = PAGES[:5] + ["Territory"] + PAGES[5:]

_BIOMES = {  # amazonia, cerrado, mata atlantica, caatinga, pampa, pantanal
 "pt": ("Amazônia", "Cerrado", "Mata Atlântica", "Caatinga", "Pampa", "Pantanal"),
 "en": ("Amazon", "Cerrado", "Atlantic Forest", "Caatinga", "Pampa", "Pantanal"),
 "es": ("Amazonía", "Cerrado", "Mata Atlántica", "Caatinga", "Pampa", "Pantanal"),
 "it": ("Amazzonia", "Cerrado", "Foresta Atlantica", "Caatinga", "Pampa", "Pantanal"),
 "fr": ("Amazonie", "Cerrado", "Forêt atlantique", "Caatinga", "Pampa", "Pantanal"),
 "de": ("Amazonas", "Cerrado", "Atlantischer Regenwald", "Caatinga", "Pampa", "Pantanal"),
 "zh": ("亚马孙", "塞拉多", "大西洋森林", "卡廷加", "潘帕", "潘塔纳尔"),
 "ar": ("الأمازون", "السيرادو", "الغابة الأطلسية", "الكاتينغا", "البامبا", "بانتانال"),
 "el": ("Αμαζονία", "Σεράδο", "Ατλαντικό Δάσος", "Κατίνγκα", "Πάμπα", "Παντανάλ"),
 "af": ("Amasone", "Cerrado", "Atlantiese Woud", "Caatinga", "Pampa", "Pantanal"),
}
BIOME_KEYS = ["amazonia", "cerrado", "mata atlantica", "caatinga", "pampa", "pantanal"]

_TERR = {
"pt": dict(nav="Território", title="TERRITÓRIO", sub="O Brasil em hexágonos de ≈25 km: onde o fogo, a seca e os sinais se concentram.",
  lens=("Focos de calor", "Risco de fogo", "Dias sem chuva", "Fogo por bioma", "Sinais"), days="{d} dia(s)", period="PERÍODO", lens_lbl="LENTE",
  kl=("FOCOS NO PERÍODO", "HEXÁGONOS ATIVOS", "BIOMA LÍDER", "ESTADO LÍDER"), adv="CONSELHEIROS DO TERRITÓRIO",
  a1="{b} concentra {p}% dos focos ({n}).", a2="{s} lidera entre os estados, com {n} focos ({p}%).",
  a3="Nos focos com medição, a média é de {d} dias sem chuva e risco de fogo {r} (escala de 0 a 1).",
  a4="O hexágono mais quente tem {n} focos, perto de {w}.", a5="{n} notícias e avisos citam {s}. Veja a lente Sinais.",
  caveat="Foco de calor é detecção por satélite, não confirmação de incêndio. Consulte os órgãos oficiais.",
  pick="Toque num hexágono para ver os detalhes.", pick_alt="Ou escolha um dos hexágonos mais quentes", sel="HEXÁGONO SELECIONADO",
  f=("Focos", "Bioma", "Estado", "Município", "Risco de fogo", "Dias sem chuva", "Potência radiativa (MW)"),
  near_ev="Eventos do Caderno por perto", near_news="Notícias da região", no_ev="Nenhum evento do Caderno por perto.", open_inpe="Abrir no INPE Queimadas ↗",
  nodata="Os dados de focos de calor não responderam agora. A lente Sinais continua disponível.", lo="menos", hi="mais",
  src="Fonte: INPE Queimadas (focos de calor por satélite) · hexágonos de ≈25 km · últimos {d} dia(s) completos.", tip="{n} focos · {b}", sig_tip="{s}: {n} sinais", ev_tip="Evento do Caderno",
  sig_note="Círculos = estados com notícias e avisos citados. Pontos vermelhos = eventos do Caderno."),
"en": dict(nav="Territory", title="TERRITORY", sub="Brazil in ≈25 km hexagons: where fire, drought and signals concentrate.",
  lens=("Fire hotspots", "Fire risk", "Days without rain", "Fire by biome", "Signals"), days="{d} day(s)", period="PERIOD", lens_lbl="LENS",
  kl=("HOTSPOTS IN PERIOD", "ACTIVE HEXAGONS", "TOP BIOME", "TOP STATE"), adv="TERRITORY ADVISORS",
  a1="{b} holds {p}% of the hotspots ({n}).", a2="{s} leads among states, with {n} hotspots ({p}%).",
  a3="Among hotspots with measurements, the average is {d} days without rain and a fire risk of {r} (scale 0 to 1).",
  a4="The hottest hexagon has {n} hotspots, near {w}.", a5="{n} news items and warnings mention {s}. See the Signals lens.",
  caveat="A heat hotspot is a satellite detection, not a confirmed fire. Check the official agencies.",
  pick="Tap a hexagon to see its details.", pick_alt="Or pick one of the hottest hexagons", sel="SELECTED HEXAGON",
  f=("Hotspots", "Biome", "State", "Municipality", "Fire risk", "Days without rain", "Radiative power (MW)"),
  near_ev="Notebook events nearby", near_news="News from the region", no_ev="No notebook events nearby.", open_inpe="Open in INPE Queimadas ↗",
  nodata="Fire hotspot data did not respond right now. The Signals lens is still available.", lo="less", hi="more",
  src="Source: INPE Queimadas (satellite heat hotspots) · ≈25 km hexagons · last {d} complete day(s).", tip="{n} hotspots · {b}", sig_tip="{s}: {n} signals", ev_tip="Notebook event",
  sig_note="Circles = states mentioned in news and warnings. Red dots = notebook events."),
"es": dict(nav="Territorio", title="TERRITORIO", sub="Brasil en hexágonos de ≈25 km: dónde se concentran el fuego, la sequía y las señales.",
  lens=("Focos de calor", "Riesgo de fuego", "Días sin lluvia", "Fuego por bioma", "Señales"), days="{d} día(s)", period="PERÍODO", lens_lbl="LENTE",
  kl=("FOCOS EN EL PERÍODO", "HEXÁGONOS ACTIVOS", "BIOMA LÍDER", "ESTADO LÍDER"), adv="CONSEJEROS DEL TERRITORIO",
  a1="{b} concentra el {p}% de los focos ({n}).", a2="{s} lidera entre los estados, con {n} focos ({p}%).",
  a3="En los focos con medición, el promedio es de {d} días sin lluvia y riesgo de fuego {r} (escala de 0 a 1).",
  a4="El hexágono más caliente tiene {n} focos, cerca de {w}.", a5="{n} noticias y avisos mencionan {s}. Mira la lente Señales.",
  caveat="Un foco de calor es una detección satelital, no un incendio confirmado. Consulte los organismos oficiales.",
  pick="Toca un hexágono para ver los detalles.", pick_alt="O elige uno de los hexágonos más calientes", sel="HEXÁGONO SELECCIONADO",
  f=("Focos", "Bioma", "Estado", "Municipio", "Riesgo de fuego", "Días sin lluvia", "Potencia radiativa (MW)"),
  near_ev="Eventos del cuaderno cercanos", near_news="Noticias de la región", no_ev="Ningún evento del cuaderno cerca.", open_inpe="Abrir en INPE Queimadas ↗",
  nodata="Los datos de focos de calor no respondieron ahora. La lente Señales sigue disponible.", lo="menos", hi="más",
  src="Fuente: INPE Queimadas (focos de calor por satélite) · hexágonos de ≈25 km · últimos {d} día(s) completos.", tip="{n} focos · {b}", sig_tip="{s}: {n} señales", ev_tip="Evento del cuaderno",
  sig_note="Círculos = estados citados en noticias y avisos. Puntos rojos = eventos del cuaderno."),
"it": dict(nav="Territorio", title="TERRITORIO", sub="Il Brasile in esagoni da ≈25 km: dove si concentrano fuoco, siccità e segnali.",
  lens=("Focolai di calore", "Rischio incendio", "Giorni senza pioggia", "Fuoco per bioma", "Segnali"), days="{d} giorno/i", period="PERIODO", lens_lbl="LENTE",
  kl=("FOCOLAI NEL PERIODO", "ESAGONI ATTIVI", "BIOMA PRINCIPALE", "STATO PRINCIPALE"), adv="CONSIGLIERI DEL TERRITORIO",
  a1="{b} concentra il {p}% dei focolai ({n}).", a2="{s} guida tra gli stati, con {n} focolai ({p}%).",
  a3="Nei focolai con misurazione, la media è di {d} giorni senza pioggia e rischio incendio {r} (scala da 0 a 1).",
  a4="L'esagono più caldo ha {n} focolai, vicino a {w}.", a5="{n} notizie e avvisi citano {s}. Vedi la lente Segnali.",
  caveat="Un focolaio di calore è un rilevamento satellitare, non un incendio confermato. Consulta gli enti ufficiali.",
  pick="Tocca un esagono per vedere i dettagli.", pick_alt="Oppure scegli uno degli esagoni più caldi", sel="ESAGONO SELEZIONATO",
  f=("Focolai", "Bioma", "Stato", "Comune", "Rischio incendio", "Giorni senza pioggia", "Potenza radiativa (MW)"),
  near_ev="Eventi del quaderno vicini", near_news="Notizie della regione", no_ev="Nessun evento del quaderno vicino.", open_inpe="Apri in INPE Queimadas ↗",
  nodata="I dati sui focolai non hanno risposto ora. La lente Segnali resta disponibile.", lo="meno", hi="più",
  src="Fonte: INPE Queimadas (focolai di calore da satellite) · esagoni da ≈25 km · ultimi {d} giorno/i completi.", tip="{n} focolai · {b}", sig_tip="{s}: {n} segnali", ev_tip="Evento del quaderno",
  sig_note="Cerchi = stati citati in notizie e avvisi. Punti rossi = eventi del quaderno."),
"fr": dict(nav="Territoire", title="TERRITOIRE", sub="Le Brésil en hexagones de ≈25 km : où se concentrent le feu, la sécheresse et les signaux.",
  lens=("Foyers de chaleur", "Risque d'incendie", "Jours sans pluie", "Feu par biome", "Signaux"), days="{d} jour(s)", period="PÉRIODE", lens_lbl="LENTILLE",
  kl=("FOYERS SUR LA PÉRIODE", "HEXAGONES ACTIFS", "BIOME PRINCIPAL", "ÉTAT PRINCIPAL"), adv="CONSEILLERS DU TERRITOIRE",
  a1="{b} concentre {p} % des foyers ({n}).", a2="{s} est en tête parmi les États, avec {n} foyers ({p} %).",
  a3="Pour les foyers mesurés, la moyenne est de {d} jours sans pluie et un risque d'incendie de {r} (échelle de 0 à 1).",
  a4="L'hexagone le plus chaud compte {n} foyers, près de {w}.", a5="{n} articles et alertes citent {s}. Voir la lentille Signaux.",
  caveat="Un foyer de chaleur est une détection par satellite, pas un incendie confirmé. Consultez les organismes officiels.",
  pick="Touchez un hexagone pour voir les détails.", pick_alt="Ou choisissez l'un des hexagones les plus chauds", sel="HEXAGONE SÉLECTIONNÉ",
  f=("Foyers", "Biome", "État", "Commune", "Risque d'incendie", "Jours sans pluie", "Puissance radiative (MW)"),
  near_ev="Événements du carnet à proximité", near_news="Actualités de la région", no_ev="Aucun événement du carnet à proximité.", open_inpe="Ouvrir dans INPE Queimadas ↗",
  nodata="Les données de foyers n'ont pas répondu pour le moment. La lentille Signaux reste disponible.", lo="moins", hi="plus",
  src="Source : INPE Queimadas (foyers de chaleur par satellite) · hexagones de ≈25 km · {d} dernier(s) jour(s) complet(s).", tip="{n} foyers · {b}", sig_tip="{s} : {n} signaux", ev_tip="Événement du carnet",
  sig_note="Cercles = États cités dans les actualités et alertes. Points rouges = événements du carnet."),
"de": dict(nav="Territorium", title="TERRITORIUM", sub="Brasilien in Sechsecken von ≈25 km: wo sich Feuer, Dürre und Signale konzentrieren.",
  lens=("Hitzeherde", "Brandrisiko", "Tage ohne Regen", "Feuer nach Biom", "Signale"), days="{d} Tag(e)", period="ZEITRAUM", lens_lbl="LINSE",
  kl=("HERDE IM ZEITRAUM", "AKTIVE SECHSECKE", "FÜHRENDES BIOM", "FÜHRENDER STAAT"), adv="BERATER DES TERRITORIUMS",
  a1="{b} vereint {p} % der Herde ({n}).", a2="{s} führt unter den Staaten mit {n} Herden ({p} %).",
  a3="Bei Herden mit Messwerten liegt der Durchschnitt bei {d} Tagen ohne Regen und einem Brandrisiko von {r} (Skala 0 bis 1).",
  a4="Das heißeste Sechseck hat {n} Herde, nahe {w}.", a5="{n} Nachrichten und Warnungen nennen {s}. Siehe die Linse Signale.",
  caveat="Ein Hitzeherd ist eine Satellitenerkennung, kein bestätigter Brand. Offizielle Stellen konsultieren.",
  pick="Tippen Sie auf ein Sechseck, um Details zu sehen.", pick_alt="Oder wählen Sie eines der heißesten Sechsecke", sel="AUSGEWÄHLTES SECHSECK",
  f=("Herde", "Biom", "Staat", "Gemeinde", "Brandrisiko", "Tage ohne Regen", "Strahlungsleistung (MW)"),
  near_ev="Ereignisse aus dem Notizbuch in der Nähe", near_news="Nachrichten aus der Region", no_ev="Keine Notizbuch-Ereignisse in der Nähe.", open_inpe="In INPE Queimadas öffnen ↗",
  nodata="Die Hitzeherd-Daten haben gerade nicht geantwortet. Die Linse Signale bleibt verfügbar.", lo="weniger", hi="mehr",
  src="Quelle: INPE Queimadas (Hitzeherde per Satellit) · Sechsecke von ≈25 km · letzte {d} volle(r) Tag(e).", tip="{n} Herde · {b}", sig_tip="{s}: {n} Signale", ev_tip="Notizbuch-Ereignis",
  sig_note="Kreise = in Nachrichten und Warnungen genannte Staaten. Rote Punkte = Notizbuch-Ereignisse."),
"zh": dict(nav="国土", title="国土", sub="以约25公里六边形呈现巴西：火情、干旱与信号集中在哪里。",
  lens=("热点", "火险", "无雨天数", "按生物群系的火情", "信号"), days="{d} 天", period="时间段", lens_lbl="图层",
  kl=("时段内热点", "活跃六边形", "热点最多的生物群系", "热点最多的州"), adv="国土顾问",
  a1="{b} 集中了 {p}% 的热点（{n} 个）。", a2="{s} 在各州中居首，有 {n} 个热点（{p}%）。",
  a3="在有测量数据的热点中，平均无雨天数为 {d} 天，火险为 {r}（0 到 1 的量表）。",
  a4="最热的六边形有 {n} 个热点，靠近 {w}。", a5="有 {n} 条新闻和预警提到 {s}。请查看“信号”图层。",
  caveat="热点是卫星探测结果，并非已确认的火灾。请以官方机构为准。",
  pick="点按六边形查看详情。", pick_alt="或选择最热的六边形之一", sel="已选六边形",
  f=("热点", "生物群系", "州", "市", "火险", "无雨天数", "辐射功率 (MW)"),
  near_ev="附近的记事本事件", near_news="本地区新闻", no_ev="附近没有记事本事件。", open_inpe="在 INPE Queimadas 中打开 ↗",
  nodata="热点数据暂时没有响应。“信号”图层仍可使用。", lo="少", hi="多",
  src="来源：INPE Queimadas（卫星热点）· 约25公里六边形 · 最近 {d} 个完整日。", tip="{n} 个热点 · {b}", sig_tip="{s}：{n} 条信号", ev_tip="记事本事件",
  sig_note="圆圈 = 新闻和预警中提到的州。红点 = 记事本事件。"),
"ar": dict(nav="الإقليم", title="الإقليم", sub="البرازيل في مضلعات سداسية بطول ≈25 كم: أين يتركز الحريق والجفاف والإشارات.",
  lens=("بؤر الحرارة", "خطر الحريق", "أيام بلا مطر", "الحريق حسب النظام الحيوي", "الإشارات"), days="{d} يوم", period="الفترة", lens_lbl="العدسة",
  kl=("البؤر في الفترة", "سداسيات نشطة", "النظام الحيوي الأول", "الولاية الأولى"), adv="مستشارو الإقليم",
  a1="يضم {b} نسبة {p}% من البؤر ({n}).", a2="تتصدر {s} الولايات بـ {n} بؤرة ({p}%).",
  a3="في البؤر التي لها قياسات، المتوسط {d} يومًا بلا مطر وخطر حريق {r} (مقياس من 0 إلى 1).",
  a4="أسخن سداسي فيه {n} بؤرة، قرب {w}.", a5="تذكر {n} أخبار وتحذيرات {s}. انظر عدسة الإشارات.",
  caveat="بؤرة الحرارة رصد بالأقمار الصناعية وليست حريقًا مؤكدًا. راجع الجهات الرسمية.",
  pick="المس سداسيًا لعرض التفاصيل.", pick_alt="أو اختر أحد أسخن السداسيات", sel="السداسي المحدد",
  f=("البؤر", "النظام الحيوي", "الولاية", "البلدية", "خطر الحريق", "أيام بلا مطر", "القدرة الإشعاعية (ميغاواط)"),
  near_ev="أحداث من الدفتر قريبة", near_news="أخبار المنطقة", no_ev="لا توجد أحداث من الدفتر قريبة.", open_inpe="افتح في INPE Queimadas ↗",
  nodata="لم تستجب بيانات بؤر الحرارة الآن. عدسة الإشارات ما زالت متاحة.", lo="أقل", hi="أكثر",
  src="المصدر: INPE Queimadas (بؤر الحرارة بالأقمار الصناعية) · سداسيات ≈25 كم · آخر {d} يوم كامل.", tip="{n} بؤرة · {b}", sig_tip="{s}: {n} إشارة", ev_tip="حدث من الدفتر",
  sig_note="الدوائر = الولايات المذكورة في الأخبار والتحذيرات. النقاط الحمراء = أحداث الدفتر."),
"el": dict(nav="Επικράτεια", title="ΕΠΙΚΡΑΤΕΙΑ", sub="Η Βραζιλία σε εξάγωνα ≈25 χλμ.: πού συγκεντρώνονται η φωτιά, η ξηρασία και τα σήματα.",
  lens=("Εστίες θερμότητας", "Κίνδυνος πυρκαγιάς", "Ημέρες χωρίς βροχή", "Φωτιά ανά βίωμα", "Σήματα"), days="{d} ημέρα(ες)", period="ΠΕΡΙΟΔΟΣ", lens_lbl="ΦΑΚΟΣ",
  kl=("ΕΣΤΙΕΣ ΣΤΗΝ ΠΕΡΙΟΔΟ", "ΕΝΕΡΓΑ ΕΞΑΓΩΝΑ", "ΚΥΡΙΟ ΒΙΟΜΑ", "ΚΥΡΙΑ ΠΟΛΙΤΕΙΑ"), adv="ΣΥΜΒΟΥΛΟΙ ΤΗΣ ΕΠΙΚΡΑΤΕΙΑΣ",
  a1="Το {b} συγκεντρώνει το {p}% των εστιών ({n}).", a2="Η {s} προηγείται μεταξύ των πολιτειών, με {n} εστίες ({p}%).",
  a3="Στις εστίες με μετρήσεις, ο μέσος όρος είναι {d} ημέρες χωρίς βροχή και κίνδυνος πυρκαγιάς {r} (κλίμακα 0 έως 1).",
  a4="Το θερμότερο εξάγωνο έχει {n} εστίες, κοντά στο {w}.", a5="{n} ειδήσεις και προειδοποιήσεις αναφέρουν {s}. Δείτε τον φακό Σήματα.",
  caveat="Μια εστία θερμότητας είναι δορυφορική ανίχνευση, όχι επιβεβαιωμένη πυρκαγιά. Συμβουλευτείτε τις επίσημες αρχές.",
  pick="Πατήστε ένα εξάγωνο για λεπτομέρειες.", pick_alt="Ή επιλέξτε ένα από τα θερμότερα εξάγωνα", sel="ΕΠΙΛΕΓΜΕΝΟ ΕΞΑΓΩΝΟ",
  f=("Εστίες", "Βίωμα", "Πολιτεία", "Δήμος", "Κίνδυνος πυρκαγιάς", "Ημέρες χωρίς βροχή", "Ακτινοβολούμενη ισχύς (MW)"),
  near_ev="Κοντινά συμβάντα του σημειωματαρίου", near_news="Ειδήσεις της περιοχής", no_ev="Κανένα κοντινό συμβάν του σημειωματαρίου.", open_inpe="Άνοιγμα στο INPE Queimadas ↗",
  nodata="Τα δεδομένα εστιών δεν απάντησαν τώρα. Ο φακός Σήματα παραμένει διαθέσιμος.", lo="λιγότερο", hi="περισσότερο",
  src="Πηγή: INPE Queimadas (εστίες θερμότητας από δορυφόρο) · εξάγωνα ≈25 χλμ. · τελευταίες {d} πλήρεις ημέρα(ες).", tip="{n} εστίες · {b}", sig_tip="{s}: {n} σήματα", ev_tip="Συμβάν σημειωματαρίου",
  sig_note="Κύκλοι = πολιτείες που αναφέρονται σε ειδήσεις και προειδοποιήσεις. Κόκκινες κουκκίδες = συμβάντα σημειωματαρίου."),
"af": dict(nav="Gebied", title="GEBIED", sub="Brasilië in seshoeke van ≈25 km: waar vuur, droogte en seine saamtrek.",
  lens=("Hitte-kolle", "Brandrisiko", "Dae sonder reën", "Vuur per bioom", "Seine"), days="{d} dag(e)", period="TYDPERK", lens_lbl="LENS",
  kl=("KOLLE IN TYDPERK", "AKTIEWE SESHOEKE", "TOPBIOOM", "TOPSTAAT"), adv="GEBIEDSRAADGEWERS",
  a1="{b} bevat {p}% van die kolle ({n}).", a2="{s} lei onder die state, met {n} kolle ({p}%).",
  a3="By kolle met metings is die gemiddeld {d} dae sonder reën en 'n brandrisiko van {r} (skaal 0 tot 1).",
  a4="Die warmste seshoek het {n} kolle, naby {w}.", a5="{n} nuusitems en waarskuwings noem {s}. Sien die lens Seine.",
  caveat="'n Hitte-kol is 'n satellietwaarneming, nie 'n bevestigde brand nie. Raadpleeg die amptelike owerhede.",
  pick="Tik op 'n seshoek vir besonderhede.", pick_alt="Of kies een van die warmste seshoeke", sel="GEKIESTE SESHOEK",
  f=("Kolle", "Bioom", "Staat", "Munisipaliteit", "Brandrisiko", "Dae sonder reën", "Stralingskrag (MW)"),
  near_ev="Notaboek-gebeurtenisse naby", near_news="Nuus uit die streek", no_ev="Geen notaboek-gebeurtenisse naby nie.", open_inpe="Maak oop in INPE Queimadas ↗",
  nodata="Die hitte-kol-data het nou nie gereageer nie. Die lens Seine bly beskikbaar.", lo="minder", hi="meer",
  src="Bron: INPE Queimadas (hitte-kolle per satelliet) · seshoeke van ≈25 km · laaste {d} volledige dag(e).", tip="{n} kolle · {b}", sig_tip="{s}: {n} seine", ev_tip="Notaboek-gebeurtenis",
  sig_note="Sirkels = state genoem in nuus en waarskuwings. Rooi kolle = notaboek-gebeurtenisse."),
}
for _c in CODES:
    _d = dict(_TERR[_c]); _d["biomes"] = dict(zip(BIOME_KEYS, _BIOMES[_c]))
    UI[_c]["terr"] = _d
    UI[_c]["nav"]["Territory"] = _d["nav"]
    UI[_c]["title"]["Territory"] = _d["title"]
    UI[_c]["sub"]["Territory"] = _d["sub"]
