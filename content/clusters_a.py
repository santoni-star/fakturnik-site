"""SEO-optimized bilingual (PL + UK) article clusters 1-3 for Fakturnik."""

CATEGORIES = [
    {
        "slug": "podstawy-fa3",
        "pl_name": "Podstawy KSeF i FA(3)",
        "uk_name": "Основи KSeF та FA(3)",
        "pl_desc": "Wszystko o strukturze XML FA(3) 1-0E, terminach KSeF 2.0, korektach KOR i wystawianiu e-faktur.",
        "uk_desc": "Усе про структуру XML FA(3) 1-0E, терміни KSeF 2.0, коректи KOR і виставлення е-фактур.",
    },
    {
        "slug": "ocr-i-konwersja",
        "pl_name": "OCR, PDF i Excel → FA(3)",
        "uk_name": "OCR, PDF і Excel → FA(3)",
        "pl_desc": "Konwersja PDF, skanów, zdjęć z telefonu, Excela, CSV oraz faktur HTML/DOCX do KSeF.",
        "uk_desc": "Конвертація PDF, сканів, фото з телефона, Excel, CSV та HTML/DOCX у формат KSeF.",
    },
    {
        "slug": "offline-i-certyfikaty",
        "pl_name": "Offline24, Certyfikaty i QR",
        "uk_name": "Offline24, Сертифікати та QR",
        "pl_desc": "Tryb offline24, kody QR KOD I i KOD II, certyfikaty .p12 Typ 1/2, Profil Zaufany i ZAW-FA.",
        "uk_desc": "Режим offline24, QR-коди KOD I та KOD II, сертифікати .p12 Тип 1/2, Profil Zaufany і ZAW-FA.",
    },
    {
        "slug": "podatki-i-walidacja",
        "pl_name": "Walidacja, Biała Lista i NBP",
        "uk_name": "Валідація, Biała Lista та НБП",
        "pl_desc": "Walidacja XSD FA(3), Biała Lista VAT, kursy NBP, Split Payment (MPP), GTU oraz VIES.",
        "uk_desc": "Валідація XSD FA(3), Biała Lista VAT, курси НБП, Split Payment (MPP), GTU та VIES.",
    },
    {
        "slug": "ksiegowosc-i-archiwum",
        "pl_name": "Księgowość, UPO i JPK",
        "uk_name": "Бухгалтерія, UPO та JPK",
        "pl_desc": "Archiwum UPO, eksport do Fakturownia, inFakt, InsERT .epp, Comarch Optima, JPK_FA(4) i Elixir-0.",
        "uk_desc": "Архів UPO, експорт у Fakturownia, inFakt, InsERT .epp, Comarch Optima, JPK_FA(4) і Elixir-0.",
    },
    {
        "slug": "dla-ukraincow-w-polsce",
        "pl_name": "Biznes UA w Polsce (JDG / Sp. z o.o.)",
        "uk_name": "Бізнес у Польщі (JDG / Sp. z o.o.)",
        "pl_desc": "Praktyczne poradniki KSeF 2.0 po polsku i ukraińsku dla przedsiębiorców prowadzących JDG lub spółkę.",
        "uk_desc": "Практичні гайди по KSeF 2.0 для українських підприємців із JDG або Sp. z o.o. у Польщі.",
    },
    {
        "slug": "branze-i-scenariusze",
        "pl_name": "Branże i scenariusze specjalne",
        "uk_name": "Галузі та спецсценарії",
        "pl_desc": "KSeF dla IT B2B, e-commerce Allegro, budownictwa (MPP), transportu, zaliczek, marży i B2C.",
        "uk_desc": "KSeF для IT B2B, e-commerce Allegro, будівництва (MPP), транспорту, авансів, маржі та B2C.",
    },
    {
        "slug": "praktyka-ksef-i-prawo",
        "pl_name": "Praktyka KSeF, błędy i bezpieczeństwo",
        "uk_name": "Практика KSeF, помилки та безпека",
        "pl_desc": "Pobieranie kosztów, limity 429, nota korygująca, anulowanie faktur, DPAPI i migracja bazy.",
        "uk_desc": "Завантаження витрат, ліміти 429, коригуючі ноти, скасування фактур, DPAPI та міграція бази.",
    },
]


def _art(
    slug: str,
    cat: str,
    pl_title: str,
    uk_title: str,
    pl_desc: str,
    uk_desc: str,
    pl_kw: list[str],
    uk_kw: list[str],
    pl_tldr: str,
    uk_tldr: str,
    pl_sections: list[tuple[str, str]],
    uk_sections: list[tuple[str, str]],
    pl_faqs: list[tuple[str, str]],
    uk_faqs: list[tuple[str, str]],
) -> dict:
    return {
        "slug": slug,
        "category": cat,
        "pl": {
            "title": pl_title,
            "description": pl_desc,
            "keywords": pl_kw,
            "tldr": pl_tldr,
            "sections": pl_sections,
            "faqs": pl_faqs,
        },
        "uk": {
            "title": uk_title,
            "description": uk_desc,
            "keywords": uk_kw,
            "tldr": uk_tldr,
            "sections": uk_sections,
            "faqs": uk_faqs,
        },
    }


ARTICLES_A = [
    # --- CLUSTER 1: podstawy-fa3 ---
    _art(
        "faktury-ksef-fa3-przewodnik-2026",
        "podstawy-fa3",
        "Faktury KSeF FA(3) — kompletny przewodnik po strukturze 1-0E (2026)",
        "Фактури KSeF FA(3) — повний гід зі структури 1-0E (2026)",
        "Czym jest struktura FA(3) 1-0E w KSeF 2.0? Poznaj główne sekcje XML (Naglowek, Podmiot1, Podmiot2, Fa, FaWiersz) oraz szybki sposób na wystawianie e-faktur bez błędów.",
        "Що таке структура FA(3) 1-0E у KSeF 2.0? Розбираємо головні секції XML (Naglowek, Podmiot1, Podmiot2, Fa, FaWiersz) та простий спосіб виставляти е-фактури без помилок.",
        ["Faktury KSeF FA(3)", "struktura FA(3) 1-0E", "KSeF 2.0 XML", "Naglowek Podmiot1 Podmiot2"],
        ["Faktury KSeF FA(3)", "структура FA(3) 1-0E", "KSeF 2.0 XML", "електронні фактури Польща"],
        "FA(3) w wersji 1-0E to obowiązująca od 2026 roku struktura logiczna e-faktury XML dla Krajowego Systemu e-Faktur (KSeF 2.0). Składa się z 5 głównych bloków: Naglowek, Podmiot1 (sprzedawca), Podmiot2 (nabywca), Fa (dane dokumentu i pozycje FaWiersz) oraz opcjonalnej Stopki.",
        "FA(3) версії 1-0E — це обов’язкова з 2026 року логічна структура XML е-фактури для польської системи KSeF 2.0. Вона складається з 5 ключових блоків: Naglowek, Podmiot1 (продавець), Podmiot2 (покупець), Fa (реквізити й позиції FaWiersz) та опційної Stopka.",
        [
            ("Główne elementy struktury XML FA(3)", """
<p>Zamiast czytać 173-stronicową broszurę Ministerstwa Finansów, wystarczy znać pięć bloków, z których składa się każda e-faktura ustrukturyzowana:</p>
<table>
  <thead><tr><th>Sekcja XML</th><th>Znaczenie</th><th>Kluczowe pola</th></tr></thead>
  <tbody>
    <tr><td><code>Naglowek</code></td><td>Metadane schematu FA(3)</td><td><code>KodFormularza (FA (3))</code>, <code>WariantFormularza (3)</code>, <code>DataWytworzeniaFa</code></td></tr>
    <tr><td><code>Podmiot1</code></td><td>Dane sprzedawcy</td><td><code>NIP</code>, <code>Nazwa</code>, <code>AdresL1 / AdresL2</code>, <code>KodKraju</code></td></tr>
    <tr><td><code>Podmiot2</code></td><td>Dane nabywcy</td><td><code>NIP</code> lub <code>NrVatUE</code> / <code>BrakID</code>, znaczniki <code>JST</code> i <code>GV</code></td></tr>
    <tr><td><code>Fa</code></td><td>Treść faktury i pozycje</td><td><code>P_1</code> (data), <code>P_1M</code> (miejsce), <code>P_2</code> (numer), <code>P_15</code> (brutto), <code>FaWiersz</code></td></tr>
    <tr><td><code>Stopka</code></td><td>Rejestry i uwagi</td><td><code>KRS</code>, <code>REGON</code>, <code>BDO</code>, <code>StopkaFaktury</code></td></tr>
  </tbody>
</table>"""),
            ("Co zmieniło się w FA(3) względem FA(2)?", """
<ul>
  <li><strong>Obowiązkowe znaczniki <code>JST</code> i <code>GV</code> w Podmiot2:</strong> każda faktura musi jednoznacznie określać, czy nabywca jest jednostką samorządu terytorialnego lub członkiem grupy VAT.</li>
  <li><strong>Rozszerzone <code>DodatkowyOpis</code> i płatności:</strong> łatwiejsze dodawanie opisów powiązanych z konkretnym wierszem faktury (<code>NrWierszaFa</code>) oraz statusu zapłaty.</li>
  <li><strong>Kody QR KOD I i KOD II:</strong> wydruk lub PDF dla klienta wymaga kodu weryfikacyjnego KSeF (a w trybie <code>offline24</code> również drugiego kodu z podpisem certyfikatu Typ 2).</li>
</ul>"""),
            ("Jak generować prawidłowe faktury FA(3) bez znajomości XML?", """
<p>W aplikacji desktopowej <strong>Fakturnik</strong> wypełniasz prosty formularz lub wrzucasz gotowy PDF / skan / Excel, a program automatycznie buduje XML zgodny ze schematem <code>FA3_schemat.xsd</code>, sprawdza ponad 20 reguł semantycznych i generuje 1-stronicowy PDF z wymaganym kodem QR.</p>"""),
        ],
        [
            ("Головні елементи структури XML FA(3)", """
<p>Замість 173-сторінкової брошури Мінфіну достатньо знати п’ять блоків, із яких складається кожна фактура FA(3):</p>
<table>
  <thead><tr><th>Секція XML</th><th>Призначення</th><th>Ключові поля</th></tr></thead>
  <tbody>
    <tr><td><code>Naglowek</code></td><td>Метадані схеми</td><td><code>KodFormularza (FA (3))</code>, <code>WariantFormularza (3)</code>, <code>DataWytworzeniaFa</code></td></tr>
    <tr><td><code>Podmiot1</code></td><td>Дані продавця</td><td><code>NIP</code>, <code>Nazwa</code>, <code>AdresL1 / AdresL2</code>, <code>KodKraju</code></td></tr>
    <tr><td><code>Podmiot2</code></td><td>Дані покупця</td><td><code>NIP</code> або <code>NrVatUE</code> / <code>BrakID</code>, прапорці <code>JST</code> і <code>GV</code></td></tr>
    <tr><td><code>Fa</code></td><td>Зміст і позиції</td><td><code>P_1</code> (дата), <code>P_1M</code> (місце), <code>P_2</code> (номер), <code>P_15</code> (брутто), <code>FaWiersz</code></td></tr>
    <tr><td><code>Stopka</code></td><td>Реєстри та примітки</td><td><code>KRS</code>, <code>REGON</code>, <code>BDO</code>, <code>StopkaFaktury</code></td></tr>
  </tbody>
</table>"""),
            ("Що змінилося у FA(3) порівняно з FA(2)?", """
<ul>
  <li><strong>Обов’язкові поля <code>JST</code> та <code>GV</code> у Podmiot2:</strong> для кожного покупця потрібно явно вказати статус (зазвичай «ні»).</li>
  <li><strong>Гнучкі додаткові описи (<code>DodatkowyOpis</code>):</strong> можна прив’язувати примітки до окремих рядків фактури.</li>
  <li><strong>Обов’язкові QR-коди KOD I та KOD II:</strong> при видачі PDF/друку клієнту поза KSeF (або в режимі <code>offline24</code>) фактура повинна містити верифікаційний QR-код.</li>
</ul>"""),
            ("Як формувати фактури FA(3) без ручного XML?", """
<p>У десктопній програмі <strong>Fakturnik</strong> ви заповнюєте звичну форму або завантажуєте PDF/скан/Excel — програма сама збирає валідний XML за схемою <code>FA3_schemat.xsd</code>, перевіряє понад 20 податкових правил і рендерить 1-сторінковий PDF із QR-кодом.</p>"""),
        ],
        [
            ("Czy faktura FA(3) może być wysłana jako PDF?", "Nie. Do KSeF trafia wyłącznie plik XML zgodny ze schematem FA(3). PDF z kodem QR służy jako wizualizacja dla klienta lub potwierdzenie poza KSeF."),
            ("Czy Fakturnik obsługuje najnowszą wersję FA(3) 1-0E?", "Tak, wbudowany generator i walidator XSD w programie Fakturnik są w 100% oparte na oficjalnym schemacie MF FA(3) 1-0E."),
        ],
        [
            ("Чи можна відправити в KSeF звичайний PDF?", "Ні. У KSeF передається виключно XML за схемою FA(3). PDF із QR-кодом використовується для клієнта або друку."),
            ("Чи підтримує Fakturnik офіційну схему FA(3) 1-0E?", "Так, вбудований генератор і XSD-валідатор у Fakturnik працюють безпосередньо на офіційній схемі Мінфіну Польщі FA(3) 1-0E."),
        ],
    ),
    _art(
        "jak-wystawic-fakture-ksef-za-darmo",
        "podstawy-fa3",
        "Jak wystawić i wysłać fakturę do KSeF za darmo w 2026 roku",
        "Як виставити і відправити фактуру в KSeF безкоштовно у 2026 році",
        "Porównanie darmowych sposobów wysyłki faktur do KSeF: Aplikacja Podatnika MF vs lokalny program Fakturnik z OCR, archiwum UPO i PDF.",
        "Порівняння безкоштовних способів відправки фактур у KSeF: Aplikacja Podatnika Мінфіну проти локальної програми Fakturnik з OCR, архівом UPO та PDF.",
        ["darmowy program do KSeF", "jak wysłać fakturę do KSeF za darmo", "KSeF bez opłat"],
        ["безкоштовна програма KSeF", "як відправити фактуру KSeF безкоштовно", "KSeF без абонплати"],
        "Fakturę do KSeF wyślesz bezpłatnie przez rządową Aplikację Podatnika lub lokalnym programem Fakturnik (darmowy plan Free). Fakturnik dodaje jednak błyskawiczny import PDF/Excel, podgląd PDF na żywo, sprawdzanie Białej Listy VAT oraz lokalne archiwum UPO.",
        "Відправити фактуру в KSeF безкоштовно можна через державну Aplikację Podatnika або локальну програму Fakturnik (безкоштовний тариф Free). На відміну від веб-порталу Мінфіну, Fakturnik має офлайн OCR для PDF/фото, миттєвий PDF-перегляд і автоархів UPO.",
        [
            ("Darmowe opcje dla małych firm i JDG", """
<table>
  <thead><tr><th>Funkcja</th><th>Aplikacja Podatnika MF</th><th>Fakturnik (Plan Free)</th></tr></thead>
  <tbody>
    <tr><td>Wysyłka XML FA(3) i pobranie UPO</td><td>Tak (ręcznie w przeglądarce)</td><td>Tak + automatyczny zapis UPO XML i PDF</td></tr>
    <tr><td>Import PDF / skanu / Excela</td><td>Brak</td><td>Tak (wbudowany offline OCR 0 kredytów AI)</td></tr>
    <tr><td>Praca na komputerze bez chmury</td><td>Nie (tylko online w przeglądarce)</td><td>Tak (Local-First SQLite + Windows DPAPI)</td></tr>
    <tr><td>Walidacja XSD + Biała Lista + NBP</td><td>Podstawowa</td><td>Pełny Pre-Flight + automatyczny kurs NBP</td></tr>
  </tbody>
</table>"""),
            ("Wystawienie pierwszej faktury w 4 krokach", """
<ol>
  <li>Pobierz <strong>Fakturnik</strong> i wpisz swój NIP w Ustawieniach (dane firmy pobiorą się automatycznie z Białej Listy).</li>
  <li>Wgraj certyfikat KSeF <code>.p12</code> lub zaloguj się przez Profil Zaufany.</li>
  <li>Kliknij <em>Nowa faktura</em> — wypełnij pozycje lub upuść stary PDF, aby OCR wypełnił pola automatycznie.</li>
  <li>Sprawdź zielony status <code>✓ Gotowa do KSeF</code> i kliknij <strong>Wyślij do KSeF</strong>.</li>
</ol>"""),
        ],
        [
            ("Безкоштовні варіанти для ФОП (JDG) і малих фірм", """
<table>
  <thead><tr><th>Функція</th><th>Державна Aplikacja Podatnika</th><th>Fakturnik (тариф Free)</th></tr></thead>
  <tbody>
    <tr><td>Відправка XML FA(3) і UPO</td><td>Так (вручну в браузері)</td><td>Так + автозбереження UPO у XML і PDF</td></tr>
    <tr><td>Імпорт PDF / фото / Excel</td><td>Немає</td><td>Так (вбудований офлайн OCR)</td></tr>
    <tr><td>Локальне збереження даних</td><td>Ні (тільки сайт)</td><td>Так (SQLite на ПК + шифрування DPAPI)</td></tr>
    <tr><td>Перевірка помилок і курс НБП</td><td>Базова</td><td>Повний Pre-Flight + автокурс НБП</td></tr>
  </tbody>
</table>"""),
            ("4 кроки до першої відправленої фактури", """
<ol>
  <li>Завантажте <strong>Fakturnik</strong> і введіть свій NIP у Налаштуваннях — реквізити підтягнуться з Biała Lista.</li>
  <li>Додайте сертифікат KSeF <code>.p12</code> або авторизуйтесь через Profil Zaufany.</li>
  <li>Натисніть <em>Нова фактура</em> або перетягніть готовий PDF/скан для автозаповнення.</li>
  <li>Переконайтеся, що горить <code>✓ Gotowa do KSeF</code>, і натисніть <strong>Відправити в KSeF</strong>.</li>
</ol>"""),
        ],
        [("Czy w darmowej wersji Fakturnik jest limit na środowisko testowe?", "Nie. Środowisko Test i Demo KSeF oraz lokalne generowanie PDF/XML są nielimitowane."),],
        [("Чи є ліміти на тестове середовище KSeF у Fakturnik?", "Ні. Тестове й демо-середовище KSeF, а також локальна генерація PDF/XML працюють без обмежень."),],
    ),
    _art(
        "obowiazkowy-ksef-2026-terminy-kogo-dotyczy",
        "podstawy-fa3",
        "Obowiązkowy KSeF 2026 — terminy wdrożenia i kogo dotyczy",
        "Обов’язковий KSeF 2026 — терміни впровадження та кого стосується",
        "Harmonogram obowiązkowego KSeF w 2026 roku: duże firmy od lutego, pozostali przedsiębiorcy od kwietnia. Sprawdź wyjątki i jak przygotować firmę.",
        "Графік обов’язкового KSeF у 2026 році: великі компанії з лютого, решта підприємців із квітня. Дізнайтесь про винятки та підготовку.",
        ["obowiązkowy KSeF 2026", "kiedy KSeF obowiązkowy", "terminy KSeF"],
        ["обов'язковий KSeF 2026", "терміни KSeF Польща", "коли KSeF обов'язковий"],
        "Obowiązkowy KSeF wchodzi etapami w 2026 roku (od 1 lutego 2026 r. dla największych podatników o obrotach powyżej 200 mln PLN, a od 1 kwietnia 2026 r. dla pozostałych firm). Odbieranie faktur przez KSeF dotyczy wszystkich przedsiębiorców już od pierwszego etapu.",
        "Обов’язковий KSeF запроваджується поетапно у 2026 році: з 1 лютого 2026 року для великого бізнесу (>200 млн PLN), а з 1 квітня 2026 року — для решти підприємців. Водночас отримувати вхідні фактури через KSeF потрібно вже з першого етапу.",
        [
            ("Etapy wdrażania KSeF 2.0", """
<ul>
  <li><strong>1 lutego 2026 r.:</strong> obowiązek wystawiania e-faktur dla podmiotów z obrotem powyżej 200 mln PLN w 2024 r.</li>
  <li><strong>1 kwietnia 2026 r.:</strong> obowiązek dla pozostałych czynnych podatników VAT oraz firm zwolnionych z VAT.</li>
  <li><strong>Odbiór faktur zakupowych:</strong> nawet najmniejsza JDG powinna mieć dostęp do KSeF, ponieważ kontrahenci (np. operatorzy telekomunikacyjni, dostawcy paliw) zaczną wystawiać faktury wyłącznie w KSeF.</li>
</ul>"""),
            ("Jak przygotować firmę bez kosztów migracji?", """
<p>Zainstaluj <strong>Fakturnik</strong> na środowisku <em>Test</em> lub <em>Demo</em> już dziś — przetestujesz synchronizację faktur kosztowych, sprawdzisz poprawność NIP oraz wygenerujesz pierwsze XML FA(3) przed wejściem obowiązku.</p>"""),
        ],
        [
            ("Етапи запуску обов’язкового KSeF 2.0", """
<ul>
  <li><strong>1 лютого 2026 р.:</strong> обов’язкове виставлення е-фактур для компаній з оборотом понад 200 млн PLN.</li>
  <li><strong>1 квітня 2026 р.:</strong> обов’язок для всіх інших платників VAT і підприємців, звільнених від VAT.</li>
  <li><strong>Отримання витратних фактур:</strong> навіть невеликий ФОП (JDG) повинен підключити прийом із KSeF раніше, адже великі постачальники (зв’язок, паливо, софт) перейдуть у KSeF першими.</li>
</ul>"""),
            ("Як підготуватись заздалегідь?", """
<p>Підключіть <strong>Fakturnik</strong> у тестовому режимі <em>Test</em> або <em>Demo</em> вже зараз: перевірите синхронізацію вхідних фактур, сертифікат і валідацію XML FA(3) без жодного ризику.</p>"""),
        ],
        [("Czy firmy zwolnione z VAT też muszą używać KSeF?", "Tak, obowiązek obejmuje zarówno czynnych podatników VAT, jak i podatników zwolnionych z VAT (w relacjach B2B)."),],
        [("Чи стосується KSeF підприємців без VAT (zwolniony z VAT)?", "Так, у B2B-операціях обов’язок поширюється і на платників, звільнених від VAT."),],
    ),
    _art(
        "struktura-xml-fa3-pola-obowiazkowe",
        "podstawy-fa3",
        "Pola obowiązkowe i opcjonalne w FA(3): P_1, P_1M, P_2, P_6, P_15",
        "Обов’язкові та опційні поля FA(3): P_1, P_1M, P_2, P_6, P_15",
        "Dokładna mapa najważniejszych pól faktury KSeF FA(3): data wystawienia P_1, miejsce P_1M, numer P_2, data sprzedaży P_6 i kwota brutto P_15.",
        "Детальна карта головних полів фактури KSeF FA(3): дата виставлення P_1, місце P_1M, номер P_2, дата продажу P_6 та сума брутто P_15.",
        ["P_1 P_1M P_2 P_15 FA(3)", "pola obowiązkowe KSeF", "Miejsce wystawienia P_1M"],
        ["P_1 P_1M P_2 P_15 FA(3)", "обов'язкові поля KSeF", "Miejsce wystawienia P_1M"],
        "W schemacie FA(3) pola P_1 (data wystawienia), P_2 (numer faktury), KodWaluty oraz P_15 (kwota należności ogółem) są bezwzględnie wymagane. Pole P_1M (miejsce wystawienia) jest opcjonalne w XSD, ale często wymagane w praktyce księgowej.",
        "У схемі FA(3) поля P_1 (дата виставлення), P_2 (номер фактури), KodWaluty та P_15 (загальна сума брутто) є суворо обов’язковими. Поле P_1M (місце виставлення) у XSD опційне, але звичне для польського документообігу.",
        [
            ("Najważniejsze znaczniki w sekcji &lt;Fa&gt;", """
<table>
  <thead><tr><th>Tag XML</th><th>Nazwa w edytorze</th><th>Wymagalność</th></tr></thead>
  <tbody>
    <tr><td><code>KodWaluty</code></td><td>Waluta faktury (np. PLN, EUR)</td><td>Obowiązkowe</td></tr>
    <tr><td><code>P_1</code></td><td>Data wystawienia (RRRR-MM-DD)</td><td>Obowiązkowe</td></tr>
    <tr><td><code>P_1M</code></td><td>Miejsce wystawienia (np. Warszawa)</td><td>Opcjonalne (auto z adresu w Fakturnik)</td></tr>
    <tr><td><code>P_2</code></td><td>Kolejny numer faktury</td><td>Obowiązkowe</td></tr>
    <tr><td><code>P_6</code></td><td>Data dostawy / wykonania usługi</td><td>Opcjonalne, jeśli tożsama z P_1</td></tr>
    <tr><td><code>P_15</code></td><td>Kwota należności ogółem (brutto)</td><td>Obowiązkowe</td></tr>
  </tbody>
</table>"""),
            ("Automatyczna kontrola pól w Fakturnik", """
<p>Podczas edycji <strong>Fakturnik</strong> na bieżąco podświetla brakujące pola na dole ekranu (np. <code>Brakuje: P_2, NIP nabywcy</code>), a po kliknięciu <em>Sprawdź wstępnie</em> zaznacza błędne pola czerwoną ramką.</p>"""),
        ],
        [
            ("Головні теги всередині секції &lt;Fa&gt;", """
<table>
  <thead><tr><th>XML-тег</th><th>Назва в редакторі</th><th>Обов’язковість</th></tr></thead>
  <tbody>
    <tr><td><code>KodWaluty</code></td><td>Валюта (PLN, EUR тощо)</td><td>Обов’язкове</td></tr>
    <tr><td><code>P_1</code></td><td>Дата виставлення (РРРР-ММ-ДД)</td><td>Обов’язкове</td></tr>
    <tr><td><code>P_1M</code></td><td>Місце виставлення (напр. Warszawa)</td><td>Опційне (автопідстановка у Fakturnik)</td></tr>
    <tr><td><code>P_2</code></td><td>Порядковий номер фактури</td><td>Обов’язкове</td></tr>
    <tr><td><code>P_6</code></td><td>Дата постачання / послуги</td><td>Опційне, якщо збігається з P_1</td></tr>
    <tr><td><code>P_15</code></td><td>Загальна сума до сплати (брутто)</td><td>Обов’язкове</td></tr>
  </tbody>
</table>"""),
            ("Миттєвий контроль у Fakturnik", """
<p>Під час заповнення <strong>Fakturnik</strong> у реальному часі показує статус готовності (<code>✓ Gotowa do KSeF</code> або перелік відсутніх полів), а при перевірці підсвічує проблемні інпути червоною рамкою.</p>"""),
        ],
        [("Czy P_1M jest obowiązkowe w KSeF?", "Technicznie w XSD FA(3) P_1M jest opcjonalne, ale wielu kontrahentów oczekuje go na wydruku PDF. Fakturnik automatycznie podpowiada miasto z profilu firmy."),],
        [("Чи обов’язкове поле P_1M для KSeF?", "Технічно в XSD FA(3) поле P_1M опційне, але контрагенти часто очікують його на PDF. Fakturnik підставляє місто автоматично."),],
    ),
    _art(
        "faktura-korygujaca-kor-ksef-stanprzed",
        "podstawy-fa3",
        "Faktura korygująca (KOR) w KSeF FA(3): tryb StanPrzed=1 i DaneFaKorygowanej",
        "Коригуюча фактура (KOR) у KSeF FA(3): режим StanPrzed=1 і DaneFaKorygowanej",
        "Jak poprawnie wystawić fakturę korygującą w KSeF 2.0? Zasady podawania numeru KSeF faktury pierwotnej, PrzyczynaKorekty oraz wierszy StanPrzed=1.",
        "Як правильно виставити коригуючу фактуру (KOR) у KSeF 2.0? Номер KSeF первинної фактури, PrzyczynaKorekty та рядки StanPrzed=1.",
        ["faktura korygująca KSeF FA(3)", "StanPrzed=1", "DaneFaKorygowanej", "korekta KOR KSeF"],
        ["коригуюча фактура KSeF", "StanPrzed=1", "коректа KOR FA(3)"],
        "Korekta (KOR) w FA(3) musi zawierać blok DaneFaKorygowanej (z datą, numerem oraz NrKSeFFaKorygowanej, jeśli oryginał był w KSeF), przyczynę korekty oraz pary pozycji: wiersz przed korektą (StanPrzed=1) i wiersz po korekcie.",
        "Коректа (KOR) у FA(3) обов’язково містить блок DaneFaKorygowanej (дата, номер і NrKSeFFaKorygowanej, якщо оригінал був у KSeF), причину корекції та парні позиції: рядок «до» (StanPrzed=1) і рядок «після».",
        [
            ("Kiedy używamy StanPrzed=1?", """
<p>W schemacie FA(3) zamiast ręcznie liczyć różnicę w jednym wierszu, najczytelniejszą metodą jest wykazanie pary wierszy dla korygowanej pozycji: pierwszy z atrybutem <code>&lt;StanPrzed&gt;1&lt;/StanPrzed&gt;</code> (wartości pierwotne), a drugi bez niego (wartości prawidłowe po korekcie).</p>"""),
            ("Korekta w 1 kliknięcie w Fakturnik", """
<p>Otwórz wysłaną fakturę w archiwum <strong>Fakturnik</strong> i kliknij <strong>Wystaw korektę (KOR)</strong>. Program sam skopiuje numer KSeF oryginału, wygeneruje pary wierszy «przed / po» i pozwoli poprawić tylko zmienioną cenę lub ilość.</p>"""),
        ],
        [
            ("Як працює режим StanPrzed=1?", """
<p>У FA(3) найнадійніший спосіб корекції — передати пару рядків: спершу позицію з тегом <code>&lt;StanPrzed&gt;1&lt;/StanPrzed&gt;</code> (стан до виправлення), а одразу за нею — виправлену позицію (стан після).</p>"""),
            ("Створення коректи в 1 клік у Fakturnik", """
<p>Знайдіть відправлену фактуру у <strong>Fakturnik</strong> та натисніть <strong>Створити коректу (KOR)</strong> — програма автоматично підставить номер KSeF оригіналу, сформує парні рядки «до / після» і перевірить баланс за схемою FA(3).</p>"""),
        ],
        [("Czy korektę do faktury sprzed wejścia KSeF też wysyła się do KSeF?", "Tak, jeśli w momencie wystawiania korekty podatnik podlega już pod KSeF — wówczas w DaneFaKorygowanej zaznacza się brak numeru KSeF faktury pierwotnej."),],
        [("Чи потрібно відправляти в KSeF коректу до старої фактури, виставленої до KSeF?", "Так, але в блоці DaneFaKorygowanej вказується, що первинна фактура була виставлена поза KSeF."),],
    ),
    _art(
        "ksef-dla-zwolnionych-z-vat-jdg",
        "podstawy-fa3",
        "KSeF dla zwolnionych z VAT i małych JDG — jak wystawiać faktury bez VAT",
        "KSeF для звільнених від VAT та малих JDG — фактури зі ставкою zw",
        "Prowadzisz JDG zwolnioną z VAT (art. 113)? Zobacz, jak poprawnie wypełnić P_19, podstawę prawną zwolnienia i stawkę zw w strukturze FA(3).",
        "Маєте JDG зі звільненням від VAT (art. 113)? Дізнайтеся, як заповнити P_19, підставу звільнення та ставку zw у структурі FA(3).",
        ["KSeF zwolniony z VAT", "faktura zw FA(3)", "P_19A KSeF", "JDG bez VAT KSeF"],
        ["KSeF без VAT", "zwolniony z VAT KSeF", "ставка zw FA(3)"],
        "Podatnik zwolniony z VAT w KSeF FA(3) używa stawki 'zw' na pozycjach faktury oraz wypełnia w sekcji Adnotacje/Zwolnienie znacznik P_19=1 wraz z podstawą prawną (np. P_19A: art. 113 ust. 1 ustawy o VAT).",
        "Підприємець, звільнений від VAT, у KSeF FA(3) вказує ставку 'zw' у позиціях і заповнює в секції Adnotacje/Zwolnienie прапорець P_19=1 із посиланням на закон (наприклад, P_19A: art. 113 ust. 1).",
        [
            ("Najczęstszy błąd firm zwolnionych z VAT", """
<p>Samo wpisanie stawki <code>zw</code> w wierszu faktury nie przejdzie walidacji XSD ani kontroli merytorycznej, jeśli w sekcji zwolnień zabraknie podstawy prawnej (<code>P_19A</code>, <code>P_19B</code> lub <code>P_19C</code>).</p>"""),
            ("Gotowy szablon w Fakturnik", """
<p>W edytorze <strong>Fakturnik</strong> wystarczy wybrać stawkę <code>zw</code> — walidator Pre-Flight automatycznie przypomni o uzupełnieniu podstawy zwolnienia lub wstawi standardową klauzulę art. 113 ust. 1.</p>"""),
        ],
        [
            ("Головна помилка при виставленні фактур зі ставкою zw", """
<p>Самого лише зазначення ставки <code>zw</code> у рядку недостатньо: схема FA(3) вимагає вказати законну підставу звільнення (<code>P_19A</code>, <code>P_19B</code> або <code>P_19C</code>).</p>"""),
            ("Підказки у Fakturnik", """
<p>У <strong>Fakturnik</strong> при виборі ставки <code>zw</code> вбудована перевірка Pre-Flight одразу підказує заповнити підставу звільнення, щоб документ не був відхилений.</p>"""),
        ],
        [("Czy faktura ze stawką 0% to to samo co zw?", "Nie. Stawka 0% dotyczy np. eksportu/WDT, a 'zw' oznacza zwolnienie podmiotowe lub przedmiotowe z VAT."),],
        [("Чи ставка 0% та zw — це одне й те саме?", "Ні. Ставка 0% застосовується для експорту/WDT, а 'zw' — для звільнених від VAT операцій або фірм на art. 113."),],
    ),

    # --- CLUSTER 2: ocr-i-konwersja ---
    _art(
        "pdf-do-ksef-xml-fa3-konwerter",
        "ocr-i-konwersja",
        "PDF do KSeF XML FA(3) — jak skonwertować fakturę bez przepisywania",
        "PDF у KSeF XML FA(3) — як конвертувати фактуру без ручного вводу",
        "Wystawiasz faktury w Wordzie, Excelu lub innym programie i zapisujesz jako PDF? Zobacz, jak lokalny konwerter PDF → XML FA(3) w Fakturnik automatyzuje wysyłkę do KSeF.",
        "Створюєте фактури в Word, Excel або іншій програмі в PDF? Дізнайтесь, як локальний конвертер PDF → XML FA(3) у Fakturnik автоматизує відправку в KSeF.",
        ["PDF do KSeF XML", "konwerter PDF na FA(3)", "PDF na XML KSeF"],
        ["PDF в XML KSeF", "конвертер PDF FA(3)", "імпорт PDF KSeF"],
        "Konwersja PDF do XML FA(3) pozwala dalej wystawiać faktury w dotychczasowym programie, a wysyłkę do KSeF zautomatyzować. Fakturnik odczytuje warstwę tekstową PDF lub uruchamia offline OCR i mapuje pozycje, NIP oraz VAT bezpośrednio na formularz FA(3).",
        "Конвертація PDF у XML FA(3) дозволяє не ламати звичний процес виставлення рахунків: Fakturnik локально зчитує текстовий шар PDF (або запускає офлайн OCR), витягує NIP, суми та позиції й формує готовий XML для KSeF.",
        [
            ("Jak działa Smart Import w Fakturnik?", """
<ol>
  <li><strong>Cyfrowy PDF:</strong> program błyskawicznie wyciąga tekst i tabele przez <code>pdfplumber</code> z zachowaniem współrzędnych kolumn.</li>
  <li><strong>Szablony polskich programów:</strong> 8 wbudowanych szablonów YAML rozpoznaje układy m.in. Fakturownia, inFakt, wFirma, Comarch Optima, InsERT Subiekt i Symfonia.</li>
  <li><strong>Podgląd Split-Screen:</strong> po lewej widzisz swój oryginalny PDF, a po prawej edytowalne pola FA(3) gotowe do wysyłki.</li>
</ol>"""),
        ],
        [
            ("Як працює Smart Import у Fakturnik?", """
<ol>
  <li><strong>Цифровий PDF:</strong> програма миттєво витягує текст і таблицю товарів зі збереженням колонок.</li>
  <li><strong>8 шаблонів польських систем:</strong> автоматично розпізнає верстку Fakturownia, inFakt, wFirma, Comarch Optima, InsERT Subiekt, Symfonia та універсальні рахунки.</li>
  <li><strong>Звірка Split-Screen:</strong> зліва оригінал документа, справа заповнені поля FA(3) і кнопка відправки в KSeF.</li>
</ol>"""),
        ],
        [("Czy moje faktury PDF są wysyłane na zewnętrzne serwery?", "Nie. Całe rozpoznawanie PDF i OCR w Fakturnik działa w 100% lokalnie w pamięci RAM Twojego komputera."),],
        [("Чи завантажуються мої PDF на сторонні сервери під час конвертації?", "Ні. Усе розпізнавання PDF та OCR у Fakturnik працює на 100% локально в оперативній пам’яті вашого ПК."),],
    ),
    _art(
        "skan-i-zdjecie-faktury-ocr-ksef",
        "ocr-i-konwersja",
        "Skan i zdjęcie faktury z telefonu do KSeF — wbudowany offline OCR",
        "Скан і фото фактури з телефона в KSeF — вбудований офлайн OCR",
        "Jak działa offline OCR dla skanów PNG/JPG i krzywych zdjęć faktur? Automatyczne prostowanie (OpenCV deskew), polskie znaki i 0 kredytów AI.",
        "Як працює офлайн OCR для сканів PNG/JPG і фото фактур під кутом? Автовирівнювання OpenCV, польські літери й 0 AI-кредитів.",
        ["skan faktury do KSeF", "OCR faktury offline", "zdjęcie faktury KSeF"],
        ["скан фактури KSeF", "фото фактури OCR", "розпізнавання фактур офлайн"],
        "Fakturnik posiada wbudowany silnik RapidOCR ONNX z modelem języka polskiego oraz algorytmem OpenCV deskew, który automatycznie prostuje przekrzywione zdjęcia (±8°), poprawia kontrast i bezpłatnie odczytuje pozycje, NIP oraz kwoty.",
        "Fakturnik має вбудований рушій RapidOCR ONNX із польською моделлю та алгоритмом OpenCV deskew, який автоматично вирівнює нахилені фото (±8°), підтягує контраст і безкоштовно розпізнає позиції, NIP та суми.",
        [
            ("Co wyróżnia nasz offline OCR?", """
<ul>
  <li><strong>Autowyrównanie zdjęcia (Deskew):</strong> nawet zdjęcie zrobione telefonem pod lekkim kątem jest prostowane przed analizą wierszy tabeli.</li>
  <li><strong>Polskie znaki diakrytyczne:</strong> dedykowany model łaciński rozpoznaje <code>ą ć ę ł ń ó ś ź ż</code> oraz polskie formy prawne (<code>sp. z o.o.</code>).</li>
  <li><strong>Fallback ilości i sum:</strong> jeśli kolumna <em>Ilość</em> jest nieczytelna, program automatycznie wylicza ją z relacji <code>netto / cena</code>.</li>
</ul>"""),
        ],
        [
            ("Чим вирізняється вбудований офлайн OCR у Fakturnik?", """
<ul>
  <li><strong>Автовирівнювання перекосу (OpenCV Deskew):</strong> фото під кутом до ±8° автоматично вирівнюється перед зчитуванням таблиці товарів.</li>
  <li><strong>Польська діакритика:</strong> спеціальна латинська модель точно читає <code>ą ć ę ł ń ó ś ź ż</code>, назви товарів і <code>sp. z o.o.</code>.</li>
  <li><strong>Розумний fallback:</strong> якщо не зчиталась кількість <code>Ilość</code>, вона обчислюється з <code>netto / ціна</code>.</li>
</ul>"""),
        ],
        [("Ile kosztuje użycie wbudowanego OCR w Fakturnik?", "Wbudowany offline OCR kosztuje 0 zł i nie zużywa żadnych kredytów AI."),],
        [("Скільки коштує вбудований OCR у Fakturnik?", "Вбудований офлайн OCR повністю безкоштовний (0 AI-кредитів)."),],
    ),
    _art(
        "excel-csv-do-ksef-import-faktur",
        "ocr-i-konwersja",
        "Excel (XLSX) i CSV do KSeF — masowy import faktur z arkusza",
        "Excel (XLSX) і CSV у KSeF — масовий імпорт фактур із таблиць",
        "Prowadzisz zestawienie sprzedaży w Excelu lub pliku CSV (UTF-8 / CP1250)? Zobacz, jak zaimportować dziesiątki faktur do KSeF jednym kliknięciem.",
        "Ведете облік продажів у Excel або CSV (UTF-8 / CP1250)? Дізнайтеся, як імпортувати десятки фактур у KSeF за один прохід.",
        ["Excel do KSeF", "CSV do FA(3)", "import faktur z Excela KSeF"],
        ["Excel у KSeF", "CSV у FA(3)", "імпорт фактур з Excel"],
        "W Fakturnik wbudowany jest interaktywny inspektor i mapper kolumn dla plików .xlsx oraz .csv (z automatycznym rozpoznawaniem kodowania UTF-8 i polskiego Windows CP1250), który grupuje wielopozycyjne wiersze w gotowe szkice FA(3).",
        "У Fakturnik вбудований інтерактивний інспектор і мапер колонок для файлів .xlsx та .csv (із підтримкою UTF-8 і польського CP1250), який групує багаторядкові позиції в готові чернетки FA(3).",
        [
            ("Jak przebiega import z Excela / CSV?", """
<ol>
  <li>Wybierz plik <code>.xlsx</code> lub <code>.csv</code> — program wyświetli podgląd pierwszych wierszy.</li>
  <li>Heurystyka automatycznie dopasuje kolumny (numer faktury, NIP nabywcy, nazwa usługi, ilość, cena netto, stawka VAT), a Ty możesz je skorygować jednym kliknięciem.</li>
  <li>Wszystkie pozycje o tym samym numerze faktury łączą się w jeden dokument gotowy do wysyłki wsadowej (Batch Send) do KSeF.</li>
</ol>"""),
        ],
        [
            ("Як працює імпорт із Excel / CSV?", """
<ol>
  <li>Оберіть файл <code>.xlsx</code> або <code>.csv</code> — програма покаже прев’ю таблиці.</li>
  <li>Автомапер підбере колонки (номер, NIP покупця, назва позиції, кількість, ціна нетто, ставка VAT) польською, українською або англійською.</li>
  <li>Кілька рядків із однаковим номером об’єднуються в одну фактуру, готову до пакетної відправки в KSeF.</li>
</ol>"""),
        ],
        [("Czy Fakturnik obsługuje pliki CSV z polskimi znakami w kodowaniu CP1250?", "Tak, parser automatycznie wykrywa UTF-8, UTF-8 BOM, CP1250 oraz ISO-8859-2."),],
        [("Чи підтримуються польські CSV у кодуванні CP1250?", "Так, парсер автоматично розпізнає UTF-8, UTF-8 BOM, CP1250 та ISO-8859-2."),],
    ),
    _art(
        "faktury-z-fakturownia-infakt-optima-subiekt",
        "ocr-i-konwersja",
        "Import PDF z Fakturownia, inFakt, Comarch Optima, Subiekt i wFirma do KSeF",
        "Імпорт PDF із Fakturownia, inFakt, Comarch Optima, Subiekt і wFirma у KSeF",
        "Jak bezboleśnie przenieść faktury PDF wygenerowane w najpopularniejszych polskich programach do formatu KSeF FA(3) za pomocą szablonów YAML.",
        "Як легко перенести PDF-фактури з найпопулярніших польських програм у формат KSeF FA(3) за допомогою вбудованих шаблонів.",
        ["Fakturownia PDF do KSeF", "Comarch Optima KSeF", "InsERT Subiekt FA(3)"],
        ["імпорт Fakturownia KSeF", "Comarch Optima XML", "InsERT Subiekt KSeF"],
        "Fakturnik zawiera 8 gotowych szablonów rozpoznawania dokumentów (Comarch Optima, Fakturownia, iFirma, inFakt, InsERT Subiekt, Symfonia, wFirma i szablon uniwersalny), dzięki czemu precyzyjnie odczytuje faktury z tych systemów.",
        "Fakturnik містить 8 готових шаблонів розпізнавання (Comarch Optima, Fakturownia, iFirma, inFakt, InsERT Subiekt, Symfonia, wFirma й універсальний), що забезпечує високу точність витягу полів.",
        [
            ("Obsługiwane układy i możliwość własnych szablonów", """
<p>Wszystkie definicje znajdują się w otwartym formacie YAML. Oprócz 8 wbudowanych systemów możesz dodać własny szablon w folderze <code>%APPDATA%\\KSeFBridge\\templates</code>, jeśli regularnie otrzymujesz faktury od stałego dostawcy o nietypowym układzie.</p>"""),
        ],
        [
            ("Готові шаблони та власні профілі", """
<p>Окрім 8 вбудованих систем, ви можете додати власний YAML-шаблон у папку <code>%APPDATA%\\KSeFBridge\\templates</code> для регулярних постачальників зі специфічною версткою.</p>"""),
        ],
        [("Czy mogę też wyeksportować wysłane faktury z powrotem do Fakturownia lub inFakt?", "Tak — Fakturnik ma dwukierunkowy eksport przez API oraz pliki JSON/CSV dla Fakturownia.pl i inFakt.pl."),],
        [("Чи можна потім вивантажити відправлені фактури назад у Fakturownia або inFakt?", "Так, у Fakturnik є пряма інтеграція через REST API та JSON/CSV профілі для Fakturownia.pl і inFakt.pl."),],
    ),
    _art(
        "podzial-zbiorczego-pdf-split-ksef",
        "ocr-i-konwersja",
        "Podział zbiorczego pliku PDF (Split PDF) na osobne faktury KSeF",
        "Поділ збірного PDF-файлу (Split PDF) на окремі фактури KSeF",
        "Otrzymałeś ze skanera jeden 20-stronicowy plik PDF z kilkunastoma fakturami? Zobacz, jak funkcja Split PDF dzieli je automatycznie na osobne szkice.",
        "Отримали зі сканера один 20-сторінковий PDF із десятком фактур? Дізнайтесь, як Split PDF автоматично розбиває його на окремі чернетки.",
        ["podział PDF faktury KSeF", "Split PDF KSeF", "wiele faktur w jednym PDF"],
        ["поділ PDF фактури", "Split PDF KSeF", "кілька фактур в одному PDF"],
        "Funkcja Split PDF w Fakturnik rozdziela wielostronicowy skan lub plik PDF bezpośrednio w pamięci RAM, uruchamia ekstrakcję dla każdej strony z osobna i tworzy indywidualne szkice gotowe do sprawdzenia oraz wysyłki.",
        "Функція Split PDF у Fakturnik розбиває багатосторінковий скан або PDF повністю в оперативній пам’яті, розпізнає кожну сторінку окремо та створює індивідуальні чернетки для перевірки й відправки.",
        [
            ("Idealne rozwiązanie dla biur rachunkowych", """
<p>Zamiast ręcznie ciąć PDF-y w zewnętrznych narzędziach online, wrzuć cały plik z podajnika skanera do <strong>Fakturnik</strong> z zaznaczoną opcją <em>Podziel strony (Split PDF)</em>. Każda strona trafi jako osobny dokument do listy roboczej.</p>"""),
        ],
        [
            ("Ідеально для бухгалтерів і сканерів із автоподатчиком", """
<p>Замість різати PDF у сторонніх онлайн-сервісах, завантажте весь пакет у <strong>Fakturnik</strong> з опцією поділу сторінок — кожна фактура стане окремою чернеткою.</p>"""),
        ],
        [("Czy dzielenie PDF zapisuje tymczasowe pliki na dysku?", "Nie, rozdzielanie i analiza odbywają się w pamięci operacyjnej RAM."),],
        [("Чи залишаються тимчасові файли на диску під час поділу?", "Ні, розбиття та розпізнавання виконуються виключно в RAM."),],
    ),
    _art(
        "faktury-html-eml-docx-do-ksef",
        "ocr-i-konwersja",
        "Konwersja faktur HTML, EML (e-mail) i Word (DOCX) do KSeF FA(3)",
        "Конвертація фактур із HTML, EML (листів) і Word (DOCX) у KSeF FA(3)",
        "Wystawiasz faktury w Wordzie (DOCX) albo dostajesz zestawienia w treści e-maila HTML/EML? Fakturnik parsuje tabele Markdown i konwertuje je do FA(3).",
        "Виставляєте рахунки у Word (DOCX) чи отримуєте таблиці в HTML/EML листах? Fakturnik автоматично парсить їх і формує FA(3).",
        ["DOCX do KSeF", "HTML do FA(3)", "faktura z maila EML KSeF"],
        ["Word DOCX у KSeF", "HTML у FA(3)", "фактура з EML листа KSeF"],
        "Dzięki integracji z MarkItDown oraz dedykowanemu parserowi tabel Markdown, Fakturnik w wersji 3.6.0 automatycznie wyciąga pozycje, stawki VAT, NIP i dane kontrahenta również z dokumentów DOCX, HTML oraz wiadomości e-mail (.eml).",
        "Завдяки інтеграції з MarkItDown і парсеру Markdown-таблиць Fakturnik 3.6.0 витягує позиції, ставки VAT, NIP та реквізити сторін також із файлів DOCX, HTML і листів .eml.",
        [
            ("Zero przepisywania z Worda i poczty", """
<p>Wystarczy przeciągnąć plik <code>.docx</code>, <code>.html</code> lub zapisaną wiadomość <code>.eml</code> do okna startowego edytora — tabela pozycji i podsumowanie VAT uzupełnią się automatycznie.</p>"""),
        ],
        [
            ("Жодного ручного копіювання з Word або пошти", """
<p>Просто перетягніть файл <code>.docx</code>, <code>.html</code> або <code>.eml</code> у вікно редактора — таблиця позицій і суми VAT заповняться автоматично.</p>"""),
        ],
        [("Czy muszę mieć zainstalowany Microsoft Word?", "Nie, Fakturnik przetwarza pliki .docx samodzielnie bez uruchamiania MS Word."),],
        [("Чи потрібен встановлений Microsoft Word?", "Ні, Fakturnik обробляє .docx самостійно без MS Word."),],
    ),

    # --- CLUSTER 3: offline-i-certyfikaty ---
    _art(
        "tryb-offline24-ksef-zasady-terminy",
        "offline-i-certyfikaty",
        "Tryb offline24 w KSeF — zasady, termin 1 dnia roboczego i KOD II",
        "Режим offline24 у KSeF — правила, дедлайн 1 робочого дня та KOD II",
        "Czym jest tryb offline24 w KSeF 2.0? Kiedy możesz wystawić fakturę bez internetu, jak wyliczyć termin dosłania i dlaczego potrzebujesz certyfikatu Typ 2.",
        "Що таке режим offline24 у KSeF 2.0? Коли можна виставити фактуру без інтернету, як рахувати дедлайн відправки і навіщо сертифікат Тип 2.",
        ["tryb offline24 KSeF", "termin dosłania offline24", "KOD II offline24"],
        ["режим offline24 KSeF", "дедлайн offline24", "KOD II сертифікат"],
        "Tryb offline24 pozwala wystawić fakturę FA(3) lokalnie (np. przy braku internetu lub awarii łącza) i przekazać ją klientowi z dwoma kodami QR (KOD I + KOD II). Dokument trzeba dosłać do KSeF najpóźniej w następnym dniu roboczym.",
        "Режим offline24 дозволяє виставити фактуру FA(3) локально (наприклад, без інтернету) і видати її клієнту з двома QR-кодами (KOD I + KOD II). Фактуру потрібно дослати в KSeF не пізніше кінця наступного робочого дня.",
        [
            ("Jak działa kontrola terminu w Fakturnik?", """
<ul>
  <li><strong>Automatyczny kalendarz dni roboczych:</strong> Fakturnik uwzględnia polskie soboty, niedziele i święta ustawowe przy wyliczaniu daty granicznej dla <code>offline24</code>.</li>
  <li><strong>Podpis KOD II (CERTYFIKAT):</strong> wgrany certyfikat KSeF Typ 2 automatycznie podpisuje kod QR na 1-stronicowym PDF przy użyciu klucza prywatnego chronionego w DPAPI.</li>
  <li><strong>Ostrzeżenie o dacie innej niż dzisiejsza:</strong> walidator Pre-Flight pilnuje, by faktura z datą wsteczną nie została wysłana bez świadomego oznaczenia trybu <code>offline24</code>.</li>
</ul>"""),
        ],
        [
            ("Як Fakturnik контролює offline24?", """
<ul>
  <li><strong>Автоматичний календар робочих днів:</strong> враховує польські вихідні та державні свята при розрахунку кінцевої дати досилання.</li>
  <li><strong>Підпис KOD II (CERTYFIKAT):</strong> завантажений сертифікат KSeF Тип 2 автоматично підписує другий QR-код на PDF.</li>
  <li><strong>Захист у Pre-Flight:</strong> якщо дата виставлення відрізняється від сьогоднішньої, програма попереджає про режим <code>offline24</code>.</li>
</ul>"""),
        ],
        [("Czy można wystawić fakturę offline24 bez certyfikatu Typ 2?", "Do wygenerowania ważnego podpisu kryptograficznego w kodzie QR KOD II potrzebny jest certyfikat KSeF Typ 2 (offline) przypisany do podatnika."),],
        [("Чи можна працювати в offline24 без сертифіката Тип 2?", "Для криптографічного підпису другого QR-коду (KOD II) потрібен саме сертифікат KSeF Тип 2."),],
    ),
    _art(
        "kody-qr-ksef-kod-i-kod-ii",
        "offline-i-certyfikaty",
        "Kody QR na fakturze KSeF: KOD I vs KOD II (CERTYFIKAT)",
        "QR-коди на фактурі KSeF: KOD I проти KOD II (CERTYFIKAT)",
        "Jakie kody QR muszą znaleźć się na wydruku lub PDF faktury KSeF? Różnice między KOD I (weryfikacja dokumentu) a KOD II (weryfikacja wystawcy offline).",
        "Які QR-коди мають бути на PDF або паперовій фактурі KSeF? Різниця між KOD I та KOD II (CERTYFIKAT).",
        ["kod QR KSeF", "KOD I KOD II KSeF", "CERTYFIKAT QR FA(3)"],
        ["QR код KSeF", "KOD I KOD II", "перевірка фактури QR"],
        "KOD I służy do weryfikacji faktury i dostępu do niej w KSeF (zawiera skrót SHA-256 XML). KOD II pojawia się dodatkowo na fakturach wystawionych w trybie offline/offline24/awaryjnym i zawiera podpis kryptograficzny potwierdzający tożsamość wystawcy.",
        "KOD I підтверджує факт реєстрації фактури в KSeF (містить SHA-256 хеш XML). KOD II додається на фактури в режимі offline/offline24/аварійному і містить криптографічний підпис продавця.",
        [
            ("Porównanie kodów QR w KSeF 2.0", """
<table>
  <thead><tr><th>Parametr</th><th>KOD I</th><th>KOD II</th></tr></thead>
  <tbody>
    <tr><td>Kiedy wymagany?</td><td>Każda wizualizacja PDF/druk poza KSeF</td><td>Tylko tryb offline24 / awaryjny</td></tr>
    <tr><td>Podpis pod kodem</td><td>Numer KSeF lub <code>OFFLINE</code></td><td><code>CERTYFIKAT</code></td></tr>
    <tr><td>Algorytm</td><td>Link + SHA-256 (Base64URL)</td><td>RSASSA-PSS SHA-256 / ECDSA P-256</td></tr>
  </tbody>
</table>"""),
        ],
        [
            ("Порівняння QR-кодів у KSeF 2.0", """
<table>
  <thead><tr><th>Параметр</th><th>KOD I</th><th>KOD II</th></tr></thead>
  <tbody>
    <tr><td>Коли потрібен?</td><td>На кожному PDF/друці поза KSeF</td><td>Лише для режиму offline24 / аварійного</td></tr>
    <tr><td>Підпис під кодом</td><td>Номер KSeF або <code>OFFLINE</code></td><td><code>CERTYFIKAT</code></td></tr>
    <tr><td>Алгоритм</td><td>Посилання + SHA-256 (Base64URL)</td><td>RSASSA-PSS SHA-256 / ECDSA P-256</td></tr>
  </tbody>
</table>"""),
        ],
        [("Czy Fakturnik generuje oba kody QR automatycznie?", "Tak — każdy 1-stronicowy PDF wygenerowany w Fakturnik zawiera KOD I, a przy włączonym trybie offline24 także podpisany KOD II."),],
        [("Чи генерує Fakturnik обидва QR-коди автоматично?", "Так, кожен 1-сторінковий PDF містить KOD I, а при увімкненому offline24 — також підписаний KOD II."),],
    ),
    _art(
        "certyfikat-ksef-typ-1-typ-2-p12",
        "offline-i-certyfikaty",
        "Certyfikat KSeF Typ 1 i Typ 2 (.p12 / .pfx) — jak bezpiecznie używać w programie",
        "Сертифікат KSeF Тип 1 і Тип 2 (.p12 / .pfx) — як безпечно підключити",
        "Do czego służy certyfikat KSeF Typ 1 (uwierzytelnianie API) oraz Typ 2 (tryb offline24) i jak chroni je sprzętowe szyfrowanie Windows DPAPI.",
        "Навіщо сертифікат KSeF Тип 1 (API) та Тип 2 (offline24) і як їх захищає апаратне шифрування Windows DPAPI.",
        ["certyfikat KSeF Typ 1 Typ 2", "plik p12 KSeF", "Windows DPAPI certyfikat"],
        ["сертифікат KSeF Тип 1 Тип 2", "p12 pfx KSeF", "безпека сертифіката DPAPI"],
        "W KSeF 2.0 certyfikat Typ 1 służy do autoryzacji sesji API (XAdES-BES), a Typ 2 do podpisywania kodów QR offline (KOD II). Fakturnik szyfruje oba pliki .p12 oraz ich hasła lokalnie za pomocą Windows DPAPI (CryptProtectData).",
        "У KSeF 2.0 сертифікат Тип 1 використовується для авторизації API-сесій (XAdES-BES), а Тип 2 — для підпису офлайн QR-кодів (KOD II). Fakturnik шифрує обидва файли .p12 і паролі локально через Windows DPAPI.",
        [
            ("Bezpieczeństwo klucza prywatnego", """
<p>Nigdy nie wrzucaj pliku <code>.p12</code> z kluczem prywatnym na przypadkowe strony WWW. W <strong>Fakturnik</strong> certyfikat jest odczytywany lokalnie, zaszyfrowany per-urządzenie przez <code>crypt32.dll</code> (DPAPI) i nigdy nie opuszcza Twojego komputera.</p>"""),
        ],
        [
            ("Захист приватного ключа", """
<p>Ніколи не завантажуйте файл <code>.p12</code> із приватним ключем на сторонні сайти. У <strong>Fakturnik</strong> ключ шифрується апаратно під ваш пристрій через Windows DPAPI і нікуди не передається.</p>"""),
        ],
        [("Czy mogę przetestować wysyłkę przed wyrobieniem certyfikatu produkcyjnego?", "Tak — w Ustawieniach Fakturnik jednym kliknięciem wygenerujesz samopodpisany certyfikat testowy dla środowiska Test."),],
        [("Чи можна протестувати роботу до отримання бойового сертифіката?", "Так, у Налаштуваннях Fakturnik є кнопка створення тестового сертифіката для середовища Test."),],
    ),
    _art(
        "profil-zaufany-logowanie-ksef-xades",
        "offline-i-certyfikaty",
        "Logowanie do KSeF przez Profil Zaufany (Podpis Zaufany XML) bez pliku .p12",
        "Вхід у KSeF через Profil Zaufany (Podpis Zaufany XML) без файлу .p12",
        "Nie masz kwalifikowanego podpisu ani certyfikatu .p12? Zobacz, jak zalogować się do KSeF 2.0 za pomocą darmowego Profilu Zaufanego w Fakturnik.",
        "Не маєте кваліфікованого підпису чи сертифіката .p12? Дізнайтесь, як увійти в KSeF 2.0 через безкоштовний Profil Zaufany у Fakturnik.",
        ["Profil Zaufany KSeF", "logowanie KSeF bez certyfikatu", "Podpis Zaufany XML KSeF"],
        ["Profil Zaufany KSeF", "вхід у KSeF без p12", "Podpis Zaufany XML"],
        "Alternatywą dla certyfikatu .p12 jest autoryzacja przez Profil Zaufany: program pobiera z KSeF wyzwanie XML (challenge), podpisujesz je na portalu gov.pl i wgrywasz podpisany plik XML z powrotem do aplikacji.",
        "Альтернативою сертифікату .p12 є авторизація через Profil Zaufany: програма формує XML-запит із KSeF, ви підписуєте його на gov.pl і завантажуєте підписаний XML назад у Fakturnik.",
        [
            ("Krok po kroku: uwierzytelnianie Profilem Zaufanym", """
<ol>
  <li>W zakładce <em>Ustawienia → KSeF i Certyfikaty</em> kliknij <strong>Pobierz challenge XML (Profil Zaufany)</strong>.</li>
  <li>Podpisz pobrany plik XML bezpłatnie przez Podpis Zaufany na stronie rządowej.</li>
  <li>Wgraj podpisany plik XML do Fakturnik — sesja zostanie bezpiecznie zapisana w Windows DPAPI.</li>
</ol>"""),
        ],
        [
            ("Покроковий вхід через Profil Zaufany", """
<ol>
  <li>У вкладці <em>Налаштування → KSeF і Сертифікати</em> натисніть <strong>Завантажити challenge XML</strong>.</li>
  <li>Підпишіть XML-файл безкоштовно через Profil Zaufany на державному порталі gov.pl.</li>
  <li>Завантажте підписаний XML назад у Fakturnik — токен сесії захищено збережеться через DPAPI.</li>
</ol>"""),
        ],
        [("Czy Profil Zaufany działa w KSeF 2.0 dla JDG?", "Tak, właściciel jednoosobowej działalności gospodarczej ma domyślne uprawnienia w KSeF i może logować się Profilem Zaufanym."),],
        [("Чи працює Profil Zaufany для ФОП (JDG)?", "Так, власник JDG має базові права в KSeF і може авторизуватися через Profil Zaufany."),],
    ),
    _art(
        "zaw-fa-uprawnienia-ksef-spolka",
        "offline-i-certyfikaty",
        "ZAW-FA i uprawnienia w KSeF dla spółki z o.o. oraz biura rachunkowego",
        "ZAW-FA і права доступу в KSeF для Sp. z o.o. та бухгалтерського бюро",
        "Jak spółka z o.o. bez kwalifikowanej pieczęci elektronicznej uzyskuje dostęp do KSeF? Złożenie ZAW-FA i nadawanie uprawnień księgowej.",
        "Як Sp. z o.o. без кваліфікованої печатки отримує доступ до KSeF? Подання форми ZAW-FA та видача прав бухгалтеру.",
        ["ZAW-FA KSeF", "uprawnienia KSeF spółka z o.o.", "biuro rachunkowe KSeF"],
        ["ZAW-FA KSeF", "права доступу Sp. z o.o.", "бухгалтер KSeF"],
        "Spółka z o.o. nie ma automatycznego dostępu przez Profil Zaufany prezesa — jeśli nie posiada kwalifikowanej pieczęci elektronicznej, musi złożyć w urzędzie skarbowym zawiadomienie ZAW-FA, wskazując pierwszą osobę uprawnioną do zarządzania KSeF.",
        "Sp. z o.o. не отримує доступ автоматично через Profil Zaufany директора — без кваліфікованої печатки фірми потрібно подати у податкову форму ZAW-FA і призначити першу уповноважену особу.",
        [
            ("Najczęstsze scenariusze dla spółek", """
<ul>
  <li><strong>Pieczęć kwalifikowana na NIP spółki:</strong> daje dostęp od razu bez ZAW-FA.</li>
  <li><strong>Brak pieczęci:</strong> złóż <strong>ZAW-FA</strong> (papierowo lub przez e-Urząd Skarbowy), a po akceptacji nadaj uprawnienia pracownikom lub biuru rachunkowemu.</li>
  <li><strong>Praca w Fakturnik:</strong> po nadaniu uprawnień księgowa lub wspólnik może dodać profil spółki w trybie Multi-NIP i zarządzać fakturami lokalnie.</li>
</ul>"""),
        ],
        [
            ("Сценарії підключення для Sp. z o.o.", """
<ul>
  <li><strong>Є кваліфікована печатка (pieczęć kwalifikowana):</strong> доступ відкривається одразу без ZAW-FA.</li>
  <li><strong>Немає печатки:</strong> подайте <strong>ZAW-FA</strong> у податкову (ужонд скарбови), а потім видайте права собі чи бухгалтеру.</li>
  <li><strong>Робота у Fakturnik:</strong> після отримання прав достатньо додати NIP компанії в Multi-NIP профіль.</li>
</ul>"""),
        ],
        [("Czy po złożeniu ZAW-FA mogę wygenerować certyfikat KSeF dla programu?", "Tak, osoba wskazana w ZAW-FA może wygenerować certyfikat API lub nadać dostęp innym osobom."),],
        [("Чи можна після ZAW-FA створити сертифікат для програми?", "Так, уповноважена через ZAW-FA особа може згенерувати сертифікат або видати права іншим."),],
    ),
    _art(
        "awaria-ksef-tryb-awaryjny-postepowanie",
        "offline-i-certyfikaty",
        "Awaria KSeF i niedostępność systemu — jak postępować krok po kroku",
        "Збій або недоступність KSeF — покроковий порядок дій",
        "Co zrobić, gdy serwery KSeF nie odpowiadają (błąd 5xx / 429 lub oficjalny komunikat awarii)? Wskaźnik połączenia na żywo i retry w Fakturnik.",
        "Що робити, якщо сервери KSeF не відповідають (помилка 5xx / 429 або офіційний збій)? Живий індикатор статусу та автоповтор у Fakturnik.",
        ["awaria KSeF", "KSeF nie działa", "błąd 429 500 KSeF"],
        ["збій KSeF", "KSeF не працює", "помилка 429 500 KSeF"],
        "W przypadku chwilowego przeciążenia KSeF Fakturnik automatycznie ponawia zapytania (z poszanowaniem nagłówka Retry-After przy kodach 429) i pokazuje aktualny stan połączenia w górnym pasku. Przy dłuższej awarii przełącz fakturę w tryb offline24.",
        "При тимчасовому перевантаженні KSeF програма Fakturnik автоматично повторює запити (враховуючи Retry-After для коду 429) і показує статус з’єднання в шапці. При тривалому збої виставляйте документ у режимі offline24.",
        [
            ("Żywy wskaźnik statusu KSeF w Fakturnik", """
<p>Kropka obok logo w górnym pasku informuje na bieżąco: <strong>kolor akcentu</strong> (KSeF online + aktywny certyfikat), <strong>bursztynowy</strong> (KSeF osiągalny, brak certyfikatu) lub <strong>czerwony</strong> (brak łączności / awaria). Kliknij wskaźnik, aby odświeżyć status.</p>"""),
        ],
        [
            ("Живий індикатор зв’язку з KSeF", """
<p>Крапка біля логотипу в шапці Fakturnik показує стан у реальному часі: <strong>акцентний колір</strong> (онлайн із сертифікатом), <strong>бурштиновий</strong> (KSeF доступний без сертифіката) або <strong>червоний</strong> (офлайн/збій).</p>"""),
        ],
        [("Ile mam czasu na dosłanie faktury po ogłoszonej awarii KSeF?", "Przy oficjalnej awarii termin wynosi 7 dni roboczych od komunikatu o zakończeniu awarii; w zwykłym trybie offline24 jest to 1 dzień roboczy."),],
        [("Скільки часу є на відправку фактури після офіційної аварії KSeF?", "Після офіційно оголошеної аварії — 7 робочих днів із моменту повідомлення про завершення збою; у режимі offline24 — до кінця наступного робочого дня."),],
    ),
]
