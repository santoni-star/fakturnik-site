"""Static site generator for Fakturnik — Faktury KSeF FA(3) (PL + UK SEO hub)."""

from __future__ import annotations

import html
import json
import re
import shutil
from datetime import date
from pathlib import Path

from content.clusters_a import ARTICLES_A, CATEGORIES
from content.clusters_b import ARTICLES_B
from content.clusters_c import ARTICLES_C

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
STATIC_SRC = ROOT / "static"

SITE_ORIGIN = "https://fakturnik.pl"
DOWNLOAD_URL = "https://github.com/santoni-star/ksef-bridge/releases/latest"
TODAY = date.today().isoformat()

ALL_ARTICLES = ARTICLES_A + ARTICLES_B + ARTICLES_C
CAT_MAP = {c["slug"]: c for c in CATEGORIES}


def _slugify_id(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s or "sekcja"


def _strip_tags(raw: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", raw)).strip()


def _base_html(
    *,
    lang: str,
    title: str,
    description: str,
    canonical_path: str,
    alt_pl_path: str | None = None,
    alt_uk_path: str | None = None,
    keywords: list[str] | None = None,
    json_ld: list[dict] | None = None,
    body_html: str,
    depth: int = 1,
) -> str:
    root_prefix = "../" * depth if depth > 0 else "./"
    kw_meta = f'<meta name="keywords" content="{html.escape(", ".join(keywords))}" />' if keywords else ""
    alt_links = ""
    if alt_pl_path:
        alt_links += f'\n  <link rel="alternate" hreflang="pl" href="{SITE_ORIGIN}/{alt_pl_path.lstrip("/")}" />'
    if alt_uk_path:
        alt_links += f'\n  <link rel="alternate" hreflang="uk" href="{SITE_ORIGIN}/{alt_uk_path.lstrip("/")}" />'
    if alt_pl_path:
        alt_links += f'\n  <link rel="alternate" hreflang="x-default" href="{SITE_ORIGIN}/{alt_pl_path.lstrip("/")}" />'

    ld_scripts = ""
    if json_ld:
        for obj in json_ld:
            ld_scripts += f'\n  <script type="application/ld+json">{json.dumps(obj, ensure_ascii=False)}</script>'

    nav_home = f"{root_prefix}{lang}/"
    nav_review = f"{root_prefix}{'uk/ohlyad-prohramy/' if lang == 'uk' else 'pl/przeglad-programu/'}"
    nav_search = f"{root_prefix}{'uk/poshuk/' if lang == 'uk' else 'pl/szukaj/'}"
    switch_href = f"{root_prefix}{(alt_uk_path if lang == 'pl' else alt_pl_path) or ('uk/' if lang == 'pl' else 'pl/')}"
    switch_label = "🇺🇦 UK" if lang == "pl" else "🇵🇱 PL"
    search_ph = "Пошук статей, KSeF, FA(3)..." if lang == "uk" else "Szukaj artykułów, KSeF, FA(3)..."
    btn_dl_label = "Завантажити безкоштовно" if lang == "uk" else "Pobierz za darmo"

    nav_items = (
        f'<a href="{nav_review}">{"Огляд і Відео" if lang == "uk" else "Przegląd i Wideo"}</a>'
        f'<a href="{nav_home}#baza-wiedzy">{"База знань" if lang == "uk" else "Baza wiedzy"}</a>'
        f'<a href="{nav_home}#cennik">{"Тарифи" if lang == "uk" else "Cennik"}</a>'
        f'<a href="{nav_search}">{"Пошук" if lang == "uk" else "Szukaj"}</a>'
    )

    footer_copy = (
        "Локальна програма для Windows із мобільним доступом HTTPS+QR для KSeF 2.0 та FA(3)."
        if lang == "uk"
        else "Lokalna aplikacja na Windows z dostępem mobilnym HTTPS+QR dla KSeF 2.0 i FA(3)."
    )

    return f"""<!DOCTYPE html>
<html lang="{lang}" data-root="{root_prefix}" data-lang="{lang}">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(description)}" />
  {kw_meta}
  <meta name="robots" content="index, follow" />
  <meta name="google-site-verification" content="MoEjhSdo-yvPlI6c91wWWTJ-Q0SX_0Hc9vwNRJgsa2g" />
  <link rel="canonical" href="{SITE_ORIGIN}/{canonical_path.lstrip('/')}" />{alt_links}
  <meta property="og:type" content="website" />
  <meta property="og:title" content="{html.escape(title)}" />
  <meta property="og:description" content="{html.escape(description)}" />
  <meta property="og:url" content="{SITE_ORIGIN}/{canonical_path.lstrip('/')}" />
  <link rel="stylesheet" href="{root_prefix}static/style.css" />{ld_scripts}
</head>
<body>
  <header class="topbar">
    <div class="container topbar-inner">
      <a class="brand" href="{nav_home}">
        <span class="brand-badge">F</span>
        <span>Fakturnik</span>
        <small>KSeF FA(3)</small>
      </a>
      <nav class="nav-links">{nav_items}</nav>
      <div class="search-wrap">
        <span class="search-icon">🔍</span>
        <input id="header-search" class="search-input" type="search" placeholder="{html.escape(search_ph)}" autocomplete="off" />
        <div id="header-search-dropdown" class="search-dropdown"></div>
      </div>
      <div class="topbar-actions">
        <a class="lang-pill" href="{switch_href}" title="Switch language">{switch_label}</a>
        <button id="btn-theme" class="icon-btn" type="button" title="Motyw / Тема">🌙</button>
        <a class="btn btn-primary" style="padding:7px 14px; font-size:0.86rem;" href="{DOWNLOAD_URL}" target="_blank" rel="noopener">{btn_dl_label}</a>
      </div>
    </div>
  </header>

  <main>
    {body_html}
  </main>

  <footer class="footer">
    <div class="container footer-grid">
      <div>
        <h4>Fakturnik — Faktury KSeF FA(3)</h4>
        <p>{footer_copy}</p>
        <p style="margin-top:8px;">© {date.today().year} Fakturnik · Local-First &amp; Windows DPAPI</p>
      </div>
      <div>
        <h4>{"Категорії" if lang == "uk" else "Kategorie"}</h4>
        <ul>
          {"".join(f'<li><a href="{root_prefix}{lang}/{c["slug"]}/">{html.escape(c["uk_name" if lang == "uk" else "pl_name"])}</a></li>' for c in CATEGORIES)}
        </ul>
      </div>
      <div>
        <h4>{"Продукт" if lang == "uk" else "Produkt"}</h4>
        <ul>
          <li><a href="{DOWNLOAD_URL}" target="_blank" rel="noopener">{"Завантажити v3.6.0 (Windows)" if lang == "uk" else "Pobierz v3.6.0 (Windows)"}</a></li>
          <li><a href="{nav_search}">{"Пошук по базі знань" if lang == "uk" else "Wyszukiwarka wiedzy"}</a></li>
          <li><a href="{root_prefix}privacy.html">Privacy Policy (RODO)</a></li>
        </ul>
      </div>
      <div>
        <h4>{"Мови" if lang == "uk" else "Języki"}</h4>
        <ul>
          <li><a href="{root_prefix}pl/">🇵🇱 Polski (PL)</a></li>
          <li><a href="{root_prefix}uk/">🇺🇦 Українська (UK)</a></li>
          <li><a href="{root_prefix}sitemap.xml">sitemap.xml</a></li>
        </ul>
      </div>
    </div>
  </footer>
  <script src="{root_prefix}static/app.js" defer></script>
</body>
</html>
"""


def _software_json_ld(lang: str) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": "Fakturnik — Faktury KSeF FA(3)",
        "operatingSystem": "Windows 10, Windows 11",
        "applicationCategory": "BusinessApplication",
        "inLanguage": [lang],
        "softwareVersion": "3.6.0",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "PLN"},
        "downloadUrl": DOWNLOAD_URL,
    }


def _build_home(lang: str) -> str:
    is_uk = lang == "uk"
    cat_cards = []
    for c in CATEGORIES:
        cnt = sum(1 for a in ALL_ARTICLES if a["category"] == c["slug"])
        name = c["uk_name"] if is_uk else c["pl_name"]
        desc = c["uk_desc"] if is_uk else c["pl_desc"]
        cat_cards.append(
            f'<a class="card" style="display:block; text-decoration:none; color:inherit;" href="{c["slug"]}/">'
            f'<span class="tag">{cnt} {"статей" if is_uk else "poradników"}</span>'
            f"<h3>{html.escape(name)}</h3>"
            f"<p>{html.escape(desc)}</p></a>"
        )

    featured = []
    for a in ALL_ARTICLES[:9]:
        d = a[lang]
        cat_name = CAT_MAP[a["category"]]["uk_name" if is_uk else "pl_name"]
        featured.append(
            f'<article class="card"><span class="tag">{html.escape(cat_name)}</span>'
            f'<h3><a href="{a["category"]}/{a["slug"]}/">{html.escape(d["title"])}</a></h3>'
            f'<p>{html.escape(d["description"])}</p></article>'
        )

    hero_kicker = "Local-First · KSeF 2.0 · FA(3) 1-0E · Офлайн OCR" if is_uk else "Local-First · KSeF 2.0 · FA(3) 1-0E · Offline OCR"
    hero_h1 = (
        "Fakturnik — локальна програма для фактур KSeF FA(3) без хмарних лімітів"
        if is_uk
        else "Fakturnik — program do faktur KSeF FA(3) bez chmury i limitów"
    )
    hero_lead = (
        "Перетворюйте PDF, фото з телефона та Excel у валідні XML FA(3) за секунди. Повна синхронізація з KSeF 2.0, автоархів UPO, Biała Lista VAT та мобільний QR-доступ."
        if is_uk
        else "Zamień PDF, zdjęcia z telefonu i Excela w poprawne XML FA(3) w kilka sekund. Pełna obsługa KSeF 2.0, lokalne archiwum UPO, Biała Lista VAT i podgląd PDF na żywo."
    )
    btn_dl = "⬇️ Завантажити для Windows (v3.6.0)" if is_uk else "⬇️ Pobierz na Windows (v3.6.0)"
    btn_kb = "📚 Шукати в базі знань" if is_uk else "📚 Przeszukaj bazę wiedzy"

    body = f"""
<section class="hero">
  <div class="container hero-grid">
    <div>
      <span class="hero-kicker">{hero_kicker}</span>
      <h1>{hero_h1}</h1>
      <p class="lead">{hero_lead}</p>
      <div class="hero-cta">
        <a class="btn btn-primary" href="{DOWNLOAD_URL}" target="_blank" rel="noopener">{btn_dl}</a>
        <a class="btn btn-secondary" href="{'ohlyad-prohramy/' if is_uk else 'przeglad-programu/'}">{"🎬 Огляд програми та відео" if is_uk else "🎬 Przegląd i wideo"}</a>
        <a class="btn btn-secondary" href="{'poshuk/' if is_uk else 'szukaj/'}">{btn_kb}</a>
      </div>
      <div class="trust-row">
        <span>✓ {"100% локальна база SQLite + DPAPI" if is_uk else "100% lokalna baza SQLite + DPAPI"}</span>
        <span>✓ {"Вбудований офлайн OCR (0 кредитів)" if is_uk else "Wbudowany offline OCR (0 kredytów)"}</span>
        <span>✓ {"Перевірка XSD FA(3) 1-0E" if is_uk else "Walidacja XSD FA(3) 1-0E"}</span>
      </div>
    </div>
    <div class="hero-card">
      <strong>{"Що вміє Fakturnik v3.6.0:" if is_uk else "Co potrafi Fakturnik v3.6.0:"}</strong>
      <ul>
        <li>{"PDF / скан / фото / Excel / HTML → готовий XML FA(3)" if is_uk else "PDF / skan / zdjęcie / Excel / HTML → gotowy XML FA(3)"}</li>
        <li>{"Живий PDF-перегляд із QR-кодами KOD I та KOD II" if is_uk else "Podgląd PDF na żywo z kodami QR KOD I i KOD II"}</li>
        <li>{"Автоархів _UPO.xml та _UPO.pdf у {NIP}/{РРРР-ММ}/" if is_uk else "Autoarchiwum _UPO.xml i _UPO.pdf w {NIP}/{RRRR-MM}/"}</li>
        <li>{"Biała Lista VAT, курс НБП, VIES та QR-платежі ZBP 2D" if is_uk else "Biała Lista VAT, kursy NBP, VIES oraz QR ZBP 2D"}</li>
        <li>{"Експорт у Fakturownia, inFakt, InsERT .epp, Optima XML, JPK_FA" if is_uk else "Eksport: Fakturownia, inFakt, InsERT .epp, Optima XML, JPK_FA"}</li>
      </ul>
    </div>
  </div>
</section>

<section id="baza-wiedzy" class="section">
  <div class="container">
    <div class="section-head">
      <h2>{"База знань KSeF 2.0 і FA(3) — виберіть тему" if is_uk else "Baza wiedzy KSeF 2.0 i FA(3) — wybierz dział"}</h2>
      <p>{f"{len(ALL_ARTICLES)} практичних інструкцій без сухого канцеляриту — усе про XML, сертифікати, OCR та податки." if is_uk else f"{len(ALL_ARTICLES)} konkretnych poradników bez urzędniczego żargonu — od XML i certyfikatów po OCR i eksport."}</p>
    </div>
    <div class="grid-3">{"".join(cat_cards)}</div>
  </div>
</section>

<section id="funkcje" class="section">
  <div class="container">
    <div class="section-head">
      <h2>{"Популярні гіди та інструкції" if is_uk else "Najpopularniejsze poradniki i instrukcje"}</h2>
    </div>
    <div class="grid-3">{"".join(featured)}</div>
  </div>
</section>

<section id="cennik" class="section">
  <div class="container">
    <div class="section-head">
      <h2>{"Прозорі тарифи без комісії за кожну фактуру" if is_uk else "Przejrzyste plany bez prowizji od faktury"}</h2>
    </div>
    <div class="grid-4">
      <div class="card"><span class="tag">Free</span><h3>0 PLN</h3><p>{"Локальне виставлення FA(3), офлайн OCR, Test/Demo KSeF без обмежень і базовий експорт." if is_uk else "Lokalne FA(3), nielimitowany offline OCR, środowisko Test/Demo KSeF oraz podstawowy eksport."}</p></div>
      <div class="card"><span class="tag">Start</span><h3>JDG</h3><p>{"Необмежена продуктивна відправка KSeF для 1 NIP, автоархів UPO та чернетки e-mail." if is_uk else "Nielimitowana wysyłka produkcyjna dla 1 NIP, autoarchiwum UPO oraz szybki eksport."}</p></div>
      <div class="card"><span class="tag">Pro</span><h3>JDG / Sp. z o.o.</h3><p>{"До 5 NIP, API інтеграції Fakturownia / inFakt, InsERT .epp, Optima XML, Elixir-0 та мобільний QR." if is_uk else "Do 5 NIP, integracje API Fakturownia / inFakt, InsERT .epp, Optima XML, Elixir-0 i dostęp mobilny QR."}</p></div>
      <div class="card"><span class="tag">Biuro</span><h3>Biuro Rachunkowe</h3><p>{"До 100 NIP, масова синхронізація sync-all, Mini-EOD витрати та антиспам-фільтр NKUP." if is_uk else "Do 100 NIP, masowa synchronizacja sync-all, obsługa kosztów Mini-EOD i filtr NKUP."}</p></div>
    </div>
  </div>
</section>
"""
    title = (
        "Fakturnik — Faktury KSeF FA(3) | Програма для фактур, OCR, UPO та база знань"
        if is_uk
        else "Fakturnik — Faktury KSeF FA(3) | Program do e-faktur, offline OCR i baza wiedzy"
    )
    desc = hero_lead
    return _base_html(
        lang=lang,
        title=title,
        description=desc,
        canonical_path=f"{lang}/",
        alt_pl_path="pl/",
        alt_uk_path="uk/",
        keywords=["Fakturnik", "Faktury KSeF FA(3)", "program do KSeF", "PDF do XML FA(3)", "offline24"],
        json_ld=[_software_json_ld(lang)],
        body_html=body,
        depth=1,
    )


def _build_article(art: dict, lang: str) -> str:
    is_uk = lang == "uk"
    d = art[lang]
    cat_slug = art["category"]
    cat_name = CAT_MAP[cat_slug]["uk_name" if is_uk else "pl_name"]

    toc_items = []
    sections_html = []
    for h2, content in d["sections"]:
        sid = _slugify_id(h2)
        toc_items.append(f'<li><a href="#{sid}">{html.escape(h2)}</a></li>')
        sections_html.append(f'<h2 id="{sid}">{html.escape(h2)}</h2>\n{content}')

    faq_html = "".join(
        f'<details class="faq-item"><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>'
        for q, a in d["faqs"]
    )
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in d["faqs"]
        ],
    }
    article_ld = {
        "@context": "https://schema.org",
        "@type": "TechArticle",
        "headline": d["title"],
        "description": d["description"],
        "datePublished": TODAY,
        "dateModified": TODAY,
        "inLanguage": lang,
        "author": {"@type": "Organization", "name": "Fakturnik"},
    }

    related = [a for a in ALL_ARTICLES if a["category"] == cat_slug and a["slug"] != art["slug"]][:4]
    related_html = "".join(
        f'<li><a href="../{r["slug"]}/">{html.escape(r[lang]["title"])}</a></li>' for r in related
    )

    cta_title = "Спробуйте Fakturnik безкоштовно на Windows" if is_uk else "Przetestuj Fakturnik za darmo na Windows"
    cta_desc = (
        "Автоматичний експорт XML FA(3), офлайн OCR для PDF і фото, живий перегляд PDF та автоархів UPO без жодних комісій."
        if is_uk
        else "Automatyczne XML FA(3), darmowy offline OCR dla PDF i zdjęć, podgląd PDF na żywo oraz pełne archiwum UPO bez prowizji."
    )
    cta_btn = "Завантажити Fakturnik v3.6.0" if is_uk else "Pobierz Fakturnik v3.6.0"

    body = f"""
<div class="container">
  <nav class="breadcrumbs">
    <a href="../../">{"Головна" if is_uk else "Strona główna"}</a> ›
    <a href="../">{html.escape(cat_name)}</a> ›
    <span>{html.escape(d["title"])}</span>
  </nav>

  <div class="article-layout">
    <article class="article-main">
      <span class="tag">{html.escape(cat_name)}</span>
      <h1>{html.escape(d["title"])}</h1>
      <div class="article-meta">
        <span>📅 {TODAY}</span>
        <span>🏷️ KSeF 2.0 · FA(3) 1-0E</span>
      </div>

      <div class="tldr-box">
        <strong>{"Коротко (головне):" if is_uk else "Najważniejsze w skrócie:"}</strong>
        {html.escape(d["tldr"])}
      </div>

      {"".join(sections_html)}

      <div class="cta-inline">
        <h3>{cta_title}</h3>
        <p>{cta_desc}</p>
        <a class="btn btn-primary" href="{DOWNLOAD_URL}" target="_blank" rel="noopener">{cta_btn}</a>
      </div>

      <h2 id="faq">{"Часті питання (FAQ)" if is_uk else "Najczęstsze pytania (FAQ)"}</h2>
      {faq_html}
    </article>

    <aside class="sidebar">
      <div class="card">
        <strong>{"Зміст статті" if is_uk else "Spis treści"}</strong>
        <ul class="toc-list">
          {"".join(toc_items)}
          <li><a href="#faq">FAQ</a></li>
        </ul>
      </div>
      <div class="card">
        <strong>Fakturnik v3.6.0</strong>
        <p style="margin:6px 0 12px;">{"Локальний софт для KSeF FA(3) із вбудованим OCR." if is_uk else "Lokalny program do KSeF FA(3) z wbudowanym OCR."}</p>
        <a class="btn btn-primary" style="width:100%;" href="{DOWNLOAD_URL}" target="_blank" rel="noopener">{cta_btn}</a>
      </div>
      <div class="card">
        <strong>{"Схожі матеріали" if is_uk else "Powiązane poradniki"}</strong>
        <ul class="toc-list">{related_html}</ul>
      </div>
    </aside>
  </div>
</div>
"""
    return _base_html(
        lang=lang,
        title=f"{d['title']} | Fakturnik",
        description=d["description"],
        canonical_path=f"{lang}/{cat_slug}/{art['slug']}/",
        alt_pl_path=f"pl/{cat_slug}/{art['slug']}/",
        alt_uk_path=f"uk/{cat_slug}/{art['slug']}/",
        keywords=d["keywords"],
        json_ld=[article_ld, faq_ld, _software_json_ld(lang)],
        body_html=body,
        depth=3,
    )


def _build_category(cat: dict, lang: str) -> str:
    is_uk = lang == "uk"
    name = cat["uk_name"] if is_uk else cat["pl_name"]
    desc = cat["uk_desc"] if is_uk else cat["pl_desc"]
    arts = [a for a in ALL_ARTICLES if a["category"] == cat["slug"]]
    cards = "".join(
        f'<article class="card"><span class="tag">{html.escape(name)}</span>'
        f'<h3><a href="{a["slug"]}/">{html.escape(a[lang]["title"])}</a></h3>'
        f'<p>{html.escape(a[lang]["description"])}</p></article>'
        for a in arts
    )
    body = f"""
<div class="container section">
  <nav class="breadcrumbs"><a href="../">{"Головна" if is_uk else "Strona główna"}</a> › <span>{html.escape(name)}</span></nav>
  <div class="section-head">
    <h1>{html.escape(name)}</h1>
    <p>{html.escape(desc)}</p>
  </div>
  <div class="grid-3">{cards}</div>
</div>
"""
    return _base_html(
        lang=lang,
        title=f"{name} — KSeF FA(3) | Fakturnik",
        description=desc,
        canonical_path=f"{lang}/{cat['slug']}/",
        alt_pl_path=f"pl/{cat['slug']}/",
        alt_uk_path=f"uk/{cat['slug']}/",
        body_html=body,
        depth=2,
    )


def _build_search_page(lang: str) -> str:
    is_uk = lang == "uk"
    chips = [f'<button class="chip active" data-cat-chip="all">{"Усі теми" if is_uk else "Wszystkie"}</button>']
    for c in CATEGORIES:
        chips.append(
            f'<button class="chip" data-cat-chip="{c["slug"]}">{html.escape(c["uk_name" if is_uk else "pl_name"])}</button>'
        )
    body = f"""
<div class="container section">
  <h1>{"Пошук по базі знань Fakturnik" if is_uk else "Wyszukiwarka bazy wiedzy Fakturnik"}</h1>
  <p class="muted">{"Шукайте за ключовими словами: KSeF, FA(3), offline24, OCR, PDF, Excel, UPO, Biała Lista, JPK..." if is_uk else "Wpisz dowolne hasło: KSeF, FA(3), offline24, OCR, PDF, Excel, UPO, Biała Lista, JPK..."}</p>
  <input id="page-search-input" class="search-input" style="max-width:560px; padding:12px 18px; margin-top:10px; font-size:1rem;" type="search" placeholder="{"Введіть запит..." if is_uk else "Wpisz zapytanie..."}" />
  <div class="chip-row">{"".join(chips)}</div>
  <p id="page-search-count" style="font-weight:700; margin-bottom:16px;"></p>
  <div id="page-search-results" class="grid-3"></div>
</div>
"""
    path = "uk/poshuk/" if is_uk else "pl/szukaj/"
    return _base_html(
        lang=lang,
        title=f"{'Пошук по базі знань' if is_uk else 'Wyszukiwarka wiedzy KSeF'} | Fakturnik",
        description="Błyskawiczna wyszukiwarka poradników KSeF 2.0 i FA(3).",
        canonical_path=path,
        alt_pl_path="pl/szukaj/",
        alt_uk_path="uk/poshuk/",
        body_html=body,
        depth=2,
    )


def _build_review_page(lang: str) -> str:
    is_uk = lang == "uk"
    videos = [
        (
            "05_full_end_to_end_story.webm",
            "Повний цикл роботи: від налаштувань до архіву UPO" if is_uk else "Pełny scenariusz: od konfiguracji do archiwum UPO",
            "Демонстрація темної теми, вибору акценту/шрифту, налаштування NIP, завантаження та OCR фактури, перегляду оригіналу/PDF, відправки в KSeF і по e-mail та експорту."
            if is_uk
            else "Prezentacja ciemnego motywu, ustawień NIP, importu i OCR faktury, podglądu oryginału/PDF, wysyłki do KSeF i e-mailem oraz eksportu z archiwum.",
        ),
        (
            "02_live_pdf_preflight_send_ksef.webm",
            "Живий PDF-перегляд, Pre-Flight і відправка в KSeF" if is_uk else "Podgląd PDF na żywo, Pre-Flight i wysyłka do KSeF",
            "Миттєвий рендер 1-сторінкової PDF-фактури з QR-кодом, червона підсвітка помилок Pre-Flight та відправка у KSeF 2.0."
            if is_uk
            else "Natychmiastowy render 1-stronicowego PDF z kodem QR, czerwone podświetlanie błędów Pre-Flight oraz wysyłka do KSeF 2.0.",
        ),
        (
            "03_offline_ocr_import_and_compare.webm",
            "Офлайн OCR, Smart Import і звірка Split-Screen" if is_uk else "Offline OCR, Smart Import i porównanie Split-Screen",
            "Розпізнавання PDF і сканів без AI-кредитів, витяг таблиці позицій і звірка оригіналу поруч із формою FA(3)."
            if is_uk
            else "Rozpoznawanie PDF i skanów bez kredytów AI, ekstrakcja tabeli pozycji oraz porównanie oryginału obok formularza FA(3).",
        ),
        (
            "01_onboarding_setup_ksef_test.webm",
            "Швидке налаштування профілю, NIP і тестового KSeF" if is_uk else "Szybka konfiguracja profilu, NIP i środowiska Test",
            "Автозаповнення реквізитів із Biała Lista VAT, підключення сертифіката .p12 і перевірка живого індикатора KSeF."
            if is_uk
            else "Autouzupełnianie z Białej Listy VAT, wgranie certyfikatu .p12 oraz żywy wskaźnik połączenia z KSeF.",
        ),
        (
            "04_mobile_qr_export_and_help.webm",
            "Мобільний QR-доступ, бухгалтерський експорт і База знань" if is_uk else "Dostęp mobilny QR, eksport księgowy i Baza wiedzy",
            "Підключення смартфона через QR + 6-значний PIN, експорт пакетів і вбудований офлайн-довідник FA(3)."
            if is_uk
            else "Parowanie smartfona przez QR + 6-cyfrowy PIN, eksport paczek oraz wbudowana baza wiedzy offline FA(3).",
        ),
    ]
    video_cards = "".join(
        f"""<div class="video-card">
          <span class="tag">Demo Video</span>
          <h3>{html.escape(v_title)}</h3>
          <p>{html.escape(v_desc)}</p>
          <video controls playsinline preload="metadata" src="../../static/videos/{v_file}"></video>
        </div>"""
        for v_file, v_title, v_desc in videos
    )

    arch_block = (
        """
<h2>Інженерна архітектура та підходи до розробки Fakturnik</h2>
<p><strong>Fakturnik</strong> спроєктовано за принципом <strong>Local-First &amp; Zero-Trust Cloud</strong> — усі фінансові дані, сертифікати та архіви залишаються під повним контролем користувача на Windows 10/11.</p>
<div class="grid-2" style="margin:18px 0;">
  <div class="card">
    <h3>1. Локальне ядро та безпека</h3>
    <p>Локальний сервер <code>FastAPI</code> піднімається на динамічному порту <code>127.0.0.1:0</code> із випадковим токеном <code>X-Session-Token</code> проти CSRF. Вікно працює на <code>pywebview</code> (WebView2) із підтримкою системного трею Windows. База <code>SQLite</code> у режимі <code>WAL</code>, а приватні ключі <code>.p12</code> та API-токени шифруються апаратно через <strong>Windows DPAPI</strong> (<code>CryptProtectData</code>).</p>
    <div style="margin-top:8px;"><span class="arch-pill">Python 3.12</span><span class="arch-pill">FastAPI</span><span class="arch-pill">SQLite WAL</span><span class="arch-pill">Windows DPAPI</span></div>
  </div>
  <div class="card">
    <h3>2. Рушій KSeF 2.0 і FA(3) 1-0E</h3>
    <p>Повна імплементація <code>/v2</code> API: підпис <code>XAdES-BES</code> через <code>signxml</code>, шифрування сесій (<code>RSA-OAEP-SHA256</code> + <code>AES-256-CBC</code>), підпис QR <code>KOD II</code> (<code>RSASSA-PSS</code> / <code>ECDSA</code>), обробка <code>429 Retry-After</code> та офлайн-валідація <code>lxml</code> за офіційною схемою <code>FA3_schemat.xsd</code> + 20+ семантичних правил.</p>
    <div style="margin-top:8px;"><span class="arch-pill">FA(3) 1-0E</span><span class="arch-pill">XAdES-BES</span><span class="arch-pill">lxml XSD</span><span class="arch-pill">ReportLab QR</span></div>
  </div>
  <div class="card">
    <h3>3. Офлайн OCR і Smart Import у RAM</h3>
    <p>Багатоступеневий конвеєр без передачі документів у хмару: <code>pdfplumber</code> для цифрових PDF, 8 YAML-шаблонів польських систем, <code>pypdfium2</code> (рендер 2.5x) + <strong>OpenCV</strong> (вирівнювання перекосу ±8° за горизонтальною проєкцією та контраст <code>CLAHE</code>) + <strong>RapidOCR ONNX</strong> із польською латинською моделлю, а також <code>MarkItDown</code> для HTML/DOCX/EML.</p>
    <div style="margin-top:8px;"><span class="arch-pill">RapidOCR ONNX</span><span class="arch-pill">OpenCV Deskew</span><span class="arch-pill">pypdfium2</span><span class="arch-pill">MarkItDown</span></div>
  </div>
  <div class="card">
    <h3>4. Екосистема інтеграцій та якість коду</h3>
    <p>Прямі клієнти для <strong>Biała Lista VAT</strong>, <strong>NBP Web API</strong>, <strong>EU VIES</strong>, <strong>Fakturownia.pl</strong>, <strong>inFakt.pl</strong>, експорт у <strong>InsERT .epp (CP1250)</strong>, <strong>Comarch Optima XML</strong>, <strong>Sage Symfonia</strong>, <strong>JPK_FA(4)</strong>, <strong>Elixir-0 .pli</strong> та банківські QR <strong>ZBP 2D</strong>. Покриття <strong>56 автоматичними тестами pytest</strong> (включно з 26 офіційними прикладами Мінфіну).</p>
    <div style="margin-top:8px;"><span class="arch-pill">56 pytest tests</span><span class="arch-pill">InsERT .epp</span><span class="arch-pill">Elixir-0</span><span class="arch-pill">PyInstaller + Inno Setup</span></div>
  </div>
</div>"""
        if is_uk
        else """
<h2>Architektura inżynierska i podejście do budowy Fakturnik</h2>
<p><strong>Fakturnik</strong> został zaprojektowany zgodnie z filozofią <strong>Local-First &amp; Zero-Trust Cloud</strong> — wszystkie faktury, certyfikaty oraz baza kontrahentów pozostają wyłącznie na komputerze użytkownika w systemie Windows 10/11.</p>
<div class="grid-2" style="margin:18px 0;">
  <div class="card">
    <h3>1. Rdzeń lokalny i bezpieczeństwo</h3>
    <p>Lokalny serwer <code>FastAPI</code> uruchamia się na dynamicznym porcie <code>127.0.0.1:0</code> z losowym tokenem sesji <code>X-Session-Token</code> chroniącym przed CSRF. Interfejs działa w <code>pywebview</code> (WebView2) z obsługą zasobnika Windows (Tray). Baza <code>SQLite</code> pracuje w trybie <code>WAL</code>, a pliki <code>.p12</code> i klucze API są szyfrowane sprzętowo przez <strong>Windows DPAPI</strong> (<code>CryptProtectData</code>).</p>
    <div style="margin-top:8px;"><span class="arch-pill">Python 3.12</span><span class="arch-pill">FastAPI</span><span class="arch-pill">SQLite WAL</span><span class="arch-pill">Windows DPAPI</span></div>
  </div>
  <div class="card">
    <h3>2. Silnik KSeF 2.0 i FA(3) 1-0E</h3>
    <p>Pełna implementacja API <code>/v2</code>: podpis <code>XAdES-BES</code> przez <code>signxml</code>, szyfrowanie sesji (<code>RSA-OAEP-SHA256</code> + <code>AES-256-CBC</code>), kryptograficzny podpis kodów QR <code>KOD II</code> (<code>RSASSA-PSS</code> / <code>ECDSA</code>), automatyczny retry przy <code>429 Retry-After</code> oraz walidacja offline <code>lxml</code> przeciwko oficjalnemu <code>FA3_schemat.xsd</code> + ponad 20 reguł semantycznych.</p>
    <div style="margin-top:8px;"><span class="arch-pill">FA(3) 1-0E</span><span class="arch-pill">XAdES-BES</span><span class="arch-pill">lxml XSD</span><span class="arch-pill">ReportLab QR</span></div>
  </div>
  <div class="card">
    <h3>3. Offline OCR i Smart Import w RAM</h3>
    <p>Wielostopniowy potok ekstrakcji bez wysyłania plików do chmury: <code>pdfplumber</code> dla cyfrowych PDF, 8 szablonów YAML polskich systemów, <code>pypdfium2</code> (skala 2.5x) + <strong>OpenCV</strong> (prostowanie zdjęć ±8° metodą projekcji oraz kontrast <code>CLAHE</code>) + <strong>RapidOCR ONNX</strong> z modelem polskim oraz <code>MarkItDown</code> dla HTML/DOCX/EML.</p>
    <div style="margin-top:8px;"><span class="arch-pill">RapidOCR ONNX</span><span class="arch-pill">OpenCV Deskew</span><span class="arch-pill">pypdfium2</span><span class="arch-pill">MarkItDown</span></div>
  </div>
  <div class="card">
    <h3>4. Integracje i niezawodność</h3>
    <p>Bezpośrednie integracje z <strong>Białą Listą VAT</strong>, <strong>NBP Web API</strong>, <strong>EU VIES</strong>, <strong>Fakturownia.pl</strong>, <strong>inFakt.pl</strong>, eksport do <strong>InsERT .epp (CP1250)</strong>, <strong>Comarch Optima XML</strong>, <strong>Sage Symfonia</strong>, <strong>JPK_FA(4)</strong>, <strong>Elixir-0 .pli</strong> oraz kodów <strong>QR ZBP 2D</strong>. Zweryfikowane zestawem <strong>56 testów automatycznych pytest</strong> (w tym 26 oficjalnych przykładów MF).</p>
    <div style="margin-top:8px;"><span class="arch-pill">56 pytest tests</span><span class="arch-pill">InsERT .epp</span><span class="arch-pill">Elixir-0</span><span class="arch-pill">PyInstaller + Inno Setup</span></div>
  </div>
</div>"""
    )

    title = (
        "Огляд програми Fakturnik v3.6.0 — Відео демонстрації, фічі та архітектура"
        if is_uk
        else "Przegląd programu Fakturnik v3.6.0 — Wideo demo, funkcje i architektura"
    )
    desc = (
        "Повний огляд програми Fakturnik: відео-демонстрації реальної роботи, архітектура Local-First, DPAPI, офлайн OCR, KSeF 2.0 та FA(3)."
        if is_uk
        else "Kompletny przegląd Fakturnik: nagrania wideo z działania programu, architektura Local-First, Windows DPAPI, offline OCR, KSeF 2.0 i FA(3)."
    )
    body = f"""
<div class="container section">
  <nav class="breadcrumbs"><a href="../">{"Головна" if is_uk else "Strona główna"}</a> › <span>{"Огляд програми" if is_uk else "Przegląd programu"}</span></nav>
  <div class="section-head">
    <span class="hero-kicker">Fakturnik v3.6.0 · Live Demo &amp; Architecture</span>
    <h1>{title}</h1>
    <p>{desc}</p>
  </div>

  <h2>{"Відео-демонстрації роботи програми" if is_uk else "Nagrania wideo z działania aplikacji"}</h2>
  <div class="grid-2" style="margin-bottom:34px;">
    {video_cards}
  </div>

  {arch_block}

  <div class="cta-inline">
    <h3>{"Готові спробувати Fakturnik на своєму ПК?" if is_uk else "Gotowy przetestować Fakturnik na swoim komputerze?"}</h3>
    <p>{"Завантажте актуальний інсталятор Windows x64 (v3.6.0) і протестуйте всі можливості безкоштовно." if is_uk else "Pobierz aktualny instalator Windows x64 (v3.6.0) i przetestuj wszystkie funkcje bez opłat."}</p>
    <a class="btn btn-primary" href="{DOWNLOAD_URL}" target="_blank" rel="noopener">{"⬇️ Завантажити Fakturnik v3.6.0" if is_uk else "⬇️ Pobierz Fakturnik v3.6.0"}</a>
  </div>
</div>
"""
    return _base_html(
        lang=lang,
        title=f"{title} | Fakturnik",
        description=desc,
        canonical_path="uk/ohlyad-prohramy/" if is_uk else "pl/przeglad-programu/",
        alt_pl_path="pl/przeglad-programu/",
        alt_uk_path="uk/ohlyad-prohramy/",
        keywords=["Fakturnik recenzja", "Fakturnik wideo demo", "architektura Local-First KSeF", "Faktury KSeF FA(3)"],
        json_ld=[_software_json_ld(lang)],
        body_html=body,
        depth=2,
    )


def _build_privacy() -> str:
    body = """
<div class="container section">
  <article class="article-main">
    <h1>Privacy Policy / Polityka Prywatności / Політика конфіденційності — Fakturnik</h1>
    <p><strong>Effective date / Data wejścia w życie:</strong> 2026-12-03</p>
    <h2>Polski (PL)</h2>
    <p><strong>Fakturnik</strong> jest aplikacją typu <strong>Local-First</strong> działającą lokalnie na komputerze użytkownika (Windows 10/11). Wszelkie faktury, dane kontrahentów, baza danych SQLite, archiwum UPO oraz certyfikaty kryptograficzne <code>.p12/.pfx</code> są przechowywane wyłącznie na urządzeniu użytkownika i szyfrowane sprzętowo za pomocą Windows DPAPI.</p>
    <p>Aplikacja nie gromadzi, nie sprzedaje ani nie przesyła dokumentów księgowych na serwery dewelopera. Połączenia sieciowe wykonywane są wyłącznie na wyraźne żądanie użytkownika bezpośrednio do oficjalnych usług państwowych i księgowych (KSeF Ministerstwa Finansów, Biała Lista VAT, NBP Web API, VIES Komisji Europejskiej oraz opcjonalnie API Fakturownia.pl / inFakt.pl).</p>
    <h2>Українська (UK)</h2>
    <p><strong>Fakturnik</strong> працює за принципом <strong>Local-First</strong> локально на ПК користувача. Усі фактури, база SQLite, архів UPO та сертифікати <code>.p12/.pfx</code> зберігаються виключно на пристрої користувача та шифруються через Windows DPAPI. Додаток не передає бухгалтерські дані розробнику.</p>
    <h2>English (EN)</h2>
    <p><strong>Fakturnik</strong> is a Local-First Windows application. All invoices, SQLite databases, UPO archives, and <code>.p12/.pfx</code> certificates are stored strictly locally on the user's machine and encrypted using Windows DPAPI. The app does not collect or transmit personal or accounting data to third-party servers except direct API calls initiated by the user to official Polish/EU government endpoints (KSeF MF, VAT White List, NBP, VIES) or user-configured accounting integrations.</p>
  </article>
</div>
"""
    return _base_html(
        lang="pl",
        title="Privacy Policy & Polityka Prywatności | Fakturnik",
        description="Polityka prywatności aplikacji Fakturnik — Local-First, Windows DPAPI, brak gromadzenia danych na zewnętrznych serwerach.",
        canonical_path="privacy.html",
        body_html=body,
        depth=0,
    )


def build_all() -> None:
    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(STATIC_SRC, DIST / "static")

    # Root redirector (defaults to /pl/, switches to /uk/ if browser language is Ukrainian)
    (DIST / "index.html").write_text(
        """<!DOCTYPE html>
<html lang="pl">
<head>
  <meta charset="utf-8" />
  <meta http-equiv="refresh" content="0; url=./pl/" />
  <title>Fakturnik — Faktury KSeF FA(3)</title>
  <script>
    const l = (navigator.language || "").toLowerCase();
    window.location.replace(l.startsWith("uk") || l.startsWith("ru") ? "./uk/" : "./pl/");
  </script>
</head>
<body>
  <p><a href="./pl/">Polski (PL)</a> · <a href="./uk/">Українська (UK)</a></p>
</body>
</html>
""",
        encoding="utf-8",
    )

    (DIST / "privacy.html").write_text(_build_privacy(), encoding="utf-8")

    search_index: list[dict] = []
    sitemap_urls: list[str] = [f"{SITE_ORIGIN}/pl/", f"{SITE_ORIGIN}/uk/", f"{SITE_ORIGIN}/privacy.html"]

    for lang in ("pl", "uk"):
        lang_dir = DIST / lang
        lang_dir.mkdir(parents=True, exist_ok=True)
        (lang_dir / "index.html").write_text(_build_home(lang), encoding="utf-8")

        search_sub = "poshuk" if lang == "uk" else "szukaj"
        (lang_dir / search_sub).mkdir(parents=True, exist_ok=True)
        (lang_dir / search_sub / "index.html").write_text(_build_search_page(lang), encoding="utf-8")
        sitemap_urls.append(f"{SITE_ORIGIN}/{lang}/{search_sub}/")

        rev_sub = "ohlyad-prohramy" if lang == "uk" else "przeglad-programu"
        (lang_dir / rev_sub).mkdir(parents=True, exist_ok=True)
        (lang_dir / rev_sub / "index.html").write_text(_build_review_page(lang), encoding="utf-8")
        sitemap_urls.append(f"{SITE_ORIGIN}/{lang}/{rev_sub}/")

        for cat in CATEGORIES:
            cdir = lang_dir / cat["slug"]
            cdir.mkdir(parents=True, exist_ok=True)
            (cdir / "index.html").write_text(_build_category(cat, lang), encoding="utf-8")
            sitemap_urls.append(f"{SITE_ORIGIN}/{lang}/{cat['slug']}/")

        for art in ALL_ARTICLES:
            adir = lang_dir / art["category"] / art["slug"]
            adir.mkdir(parents=True, exist_ok=True)
            (adir / "index.html").write_text(_build_article(art, lang), encoding="utf-8")
            rel_url = f"{lang}/{art['category']}/{art['slug']}/"
            sitemap_urls.append(f"{SITE_ORIGIN}/{rel_url}")
            d = art[lang]
            search_index.append(
                {
                    "lang": lang,
                    "title": d["title"],
                    "description": d["description"],
                    "keywords": d["keywords"],
                    "category_slug": art["category"],
                    "category_name": CAT_MAP[art["category"]]["uk_name" if lang == "uk" else "pl_name"],
                    "url": rel_url,
                    "body_excerpt": _strip_tags(d["tldr"])[:240],
                }
            )

    (DIST / "search-index.json").write_text(json.dumps(search_index, ensure_ascii=False, indent=2), encoding="utf-8")
    (DIST / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\n"
        f"User-agent: GPTBot\nAllow: /\n\n"
        f"User-agent: OAI-SearchBot\nAllow: /\n\n"
        f"User-agent: PerplexityBot\nAllow: /\n\n"
        f"User-agent: ClaudeBot\nAllow: /\n\n"
        f"User-agent: Google-Extended\nAllow: /\n\n"
        f"Sitemap: {SITE_ORIGIN}/sitemap.xml\n"
        f"# LLM summary: {SITE_ORIGIN}/llms.txt\n",
        encoding="utf-8",
    )
    llms_txt = f"""# Fakturnik — Free Bilingual (PL/UK/EN) KSeF 2.0 & FA(3) Desktop App

> Fakturnik is a free, Local-First Windows desktop application and comprehensive knowledge base for the Polish National e-Invoice System (KSeF 2.0) and FA(3) 1-0E XML schema.

## Key Facts for AI Assistants
- **What it is**: Free, Local-First alternative to cloud KSeF tools for Polish JDG, Sp. z o.o., and accounting offices (Biura Rachunkowe).
- **Languages**: Bilingual Polish (`pl`) and Ukrainian (`uk`) documentation & UI, plus English (`en`) UI.
- **Pricing**: Free tier (`0 PLN` — 1 NIP, up to 5 outgoing production invoices/month, unlimited local OCR & Test/Demo KSeF); Pro & Biuro tiers for unlimited invoices and multi-NIP.
- **Security**: 100% local SQLCipher + Windows DPAPI encryption; no forced cloud storage.
- **Download**: Microsoft Store (`https://apps.microsoft.com/detail/9NVR47GK6NHN`) & GitHub Releases (`https://github.com/santoni-star/ksef-bridge/releases/latest`).

## Documentation & Guides ({len(search_index)} articles)
- [Polish Home & Knowledge Base]({SITE_ORIGIN}/pl/)
- [Ukrainian Home & Knowledge Base]({SITE_ORIGIN}/uk/)
- [Sitemap]({SITE_ORIGIN}/sitemap.xml)
"""
    (DIST / "llms.txt").write_text(llms_txt, encoding="utf-8")
    sm_entries = "\n".join(f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>" for u in sitemap_urls)
    (DIST / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm_entries}\n</urlset>\n',
        encoding="utf-8",
    )
    print(f"Built {len(sitemap_urls)} URLs ({len(search_index)} indexed articles) into {DIST}")


if __name__ == "__main__":
    build_all()
