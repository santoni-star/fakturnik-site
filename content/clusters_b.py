"""SEO-optimized bilingual (PL + UK) article clusters 4-6 for Fakturnik."""

from .clusters_a import _art


ARTICLES_B = [
    # --- CLUSTER 4: podatki-i-walidacja ---
    _art(
        "walidacja-xsd-fa3-przed-wysylka",
        "podatki-i-walidacja",
        "Walidacja XSD FA(3) przed wysyłką do KSeF — ponad 20 reguł Pre-Flight",
        "Валідація XSD FA(3) перед відправкою в KSeF — понад 20 правил Pre-Flight",
        "Dlaczego KSeF odrzuca faktury mimo poprawnego XML? Zobacz, jak 3-poziomowa walidacja Pre-Flight w Fakturnik wykrywa błędy NIP, sum VAT, dat i GTU przed wysyłką.",
        "Чому KSeF відхиляє фактури навіть із валідним XML? Як 3-рівнева перевірка Pre-Flight у Fakturnik знаходить помилки NIP, сум VAT, дат і GTU до відправки.",
        ["walidacja XSD FA(3)", "błędy wysyłki KSeF", "Pre-Flight Check FA(3)"],
        ["валідація XSD FA(3)", "помилки відправки KSeF", "перевірка фактури перед KSeF"],
        "Sama zgodność ze schematem XSD nie gwarantuje poprawnej księgowo faktury. Fakturnik wykonuje 3-poziomowy Pre-Flight: sprawdza lokalnie plik FA3_schemat.xsd, ponad 20 reguł semantycznych (sumy netto/VAT, daty, NIP, MPP, waluty) oraz Białą Listę VAT.",
        "Сама відповідність XSD не гарантує відсутності бухгалтерських помилок. Fakturnik проводить 3-рівневий Pre-Flight: офлайн-перевірку FA3_schemat.xsd, понад 20 семантичних правил (суми, дати, NIP, MPP, валюти) та Biała Lista VAT.",
        [
            ("3 poziomy ochrony przed odrzuceniem w KSeF", """
<ul>
  <li><strong>Poziom 1 — Schemat XSD (offline):</strong> kontrola przeciwko oficjalnemu <code>FA3_schemat.xsd</code> 1-0E przed nawiązaniem połączenia z KSeF.</li>
  <li><strong>Poziom 2 — Reguły semantyczne:</strong> spójność sum pozycji z podsumowaniem, sumy kontrolne NIP i IBAN, walidacja <code>P_14_xW</code> dla walut obcych oraz par wierszy w korektach.</li>
  <li><strong>Poziom 3 — Podświetlenie pól w UI:</strong> błędne pola otrzymują czerwoną ramkę i rozwijają się automatycznie w edytorze.</li>
</ul>"""),
        ],
        [
            ("3 рівні захисту від відмови KSeF", """
<ul>
  <li><strong>Рівень 1 — XSD-схема (офлайн):</strong> перевірка за офіційним <code>FA3_schemat.xsd</code> 1-0E ще до з’єднання із сервером.</li>
  <li><strong>Рівень 2 — Семантика:</strong> звірка сум позицій, контрольні суми NIP/IBAN, перерахунок VAT <code>P_14_xW</code> у валютах, коректність пар <code>StanPrzed</code>.</li>
  <li><strong>Рівень 3 — Підсвітка в інтерфейсі:</strong> проблемні поля обводяться червоним і автоматично розкриваються.</li>
</ul>"""),
        ],
        [("Czy walidacja XSD wymaga dostępu do internetu?", "Nie. Schemat XSD jest wbudowany w aplikację i działa w 100% offline."),],
        [("Чи потрібен інтернет для XSD-валідації?", "Ні, офіційна схема XSD вбудована у Fakturnik і працює офлайн."),],
    ),
    _art(
        "biala-lista-vat-weryfikacja-iban-ksef",
        "podatki-i-walidacja",
        "Biała Lista VAT i weryfikacja rachunku IBAN przy fakturach KSeF powyżej 15 000 PLN",
        "Biała Lista VAT і перевірка рахунку IBAN у фактурах KSeF понад 15 000 PLN",
        "Płatność powyżej 15 000 PLN na rachunek spoza Białej Listy grozi utratą kosztów podatkowych. Zobacz, jak Fakturnik automatycznie weryfikuje NIP i IBAN w API MF.",
        "Оплата понад 15 000 PLN на рахунок поза Biała Lista загрожує санкціями. Як Fakturnik автоматично перевіряє NIP і IBAN через API Мінфіну.",
        ["Biała Lista VAT KSeF", "weryfikacja IBAN 15000 PLN", "API Białej Listy MF"],
        ["Biała Lista VAT", "перевірка IBAN KSeF", "понад 15000 PLN Польща"],
        "Przy transakcjach B2B przekraczających 15 000 PLN brutto zapłata na rachunek niewidoczny na Białej Liście Podatników VAT grozi brakiem możliwości zaliczenia wydatku do kosztów i odpowiedzialnością solidarną. Fakturnik sprawdza NIP i IBAN kontrahenta jednym kliknięciem.",
        "У B2B-операціях понад 15 000 PLN брутто оплата на рахунок, якого немає в Biała Lista VAT, позбавляє права на податкові витрати. Fakturnik перевіряє NIP і IBAN контрагента напряму через API Мінфіну.",
        [
            ("Co sprawdza integracja z Białą Listą w Fakturnik?", """
<ul>
  <li>Status podatnika VAT (<em>Czynny / Zwolniony / Niezarejestrowany</em>).</li>
  <li>Automatyczne uzupełnianie nazwy i adresu firmy po wpisaniu NIP.</li>
  <li>Ostrzeżenie Pre-Flight na fakturach kosztowych, gdy podany IBAN nie znajduje się na Białej Liście lub kwota przekracza 15 000 PLN bez znacznika MPP.</li>
</ul>"""),
        ],
        [
            ("Що перевіряє інтеграція з Biała Lista у Fakturnik?", """
<ul>
  <li>Статус платника VAT (активний, звільнений чи незареєстрований).</li>
  <li>Автозаповнення назви й адреси фірми за номером NIP.</li>
  <li>Попередження у вхідних фактурах, якщо IBAN відсутній у реєстрі або сума >15 000 PLN без MPP.</li>
</ul>"""),
        ],
        [("Skąd pobierane są dane Białej Listy?", "Bezpośrednio z oficjalnego API Ministerstwa Finansów (wl-api.mf.gov.pl)."),],
        [("Звідки беруться дані Biała Lista?", "Напряму з офіційного API Міністерства фінансів Польщі (wl-api.mf.gov.pl)."),],
    ),
    _art(
        "faktura-walutowa-eur-usd-kurs-nbp-ksef",
        "podatki-i-walidacja",
        "Faktura w EUR lub USD w KSeF — automatyczny kurs NBP Tabela A i pole P_14_xW",
        "Фактура в EUR або USD у KSeF — автокурс НБП Таблиця A та поле P_14_xW",
        "Jak wystawić fakturę walutową w KSeF FA(3)? Zobacz, jak działa obowiązkowe przeliczenie kwoty VAT na PLN (P_14_1W) według kursu NBP z dnia roboczego poprzedzającego datę.",
        "Як виставити валютну фактуру в KSeF FA(3)? Обов’язковий перерахунок суми VAT у PLN (P_14_1W) за курсом НБП за попередній робочий день.",
        ["faktura w EUR KSeF", "kurs NBP Tabela A KSeF", "P_14_1W FA(3)"],
        ["фактура в EUR KSeF", "курс НБП Польща", "P_14_1W FA(3)"],
        "Wystawiając fakturę w walucie obcej (np. EUR, USD) ze stawką polskiego VAT, musisz wykazać kwotę podatku przeliczoną na PLN w polu P_14_xW według średniego kursu NBP z ostatniego dnia roboczego poprzedzającego dzień powstania obowiązku podatkowego.",
        "Виставляючи фактуру в іноземній валюті (EUR, USD) із польським VAT, необхідно вказати суму податку в злотих у полі P_14_xW за середнім курсом НБП (Таблиця A) за останній робочий день перед датою операції.",
        [
            ("Przycisk «Pobierz NBP» w edytorze Fakturnik", """
<p>Nie musisz ręcznie szukać tabel archiwalnych na stronie NBP. Po wpisaniu waluty innej niż PLN kliknij <strong>Pobierz NBP</strong> — Fakturnik połączy się z oficjalnym API Narodowego Banku Polskiego, dobierze właściwy dzień roboczy przed <code>P_1</code>/<code>P_6</code> i przeliczy <code>P_14_xW</code> do XML FA(3).</p>"""),
        ],
        [
            ("Кнопка «Pobierz NBP» у редакторі Fakturnik", """
<p>Після вибору валюти EUR/USD просто натисніть <strong>Pobierz NBP</strong>: програма звернеться до офіційного API Нацбанку Польщі, знайде правильний робочий день перед датою продажу/виставлення й сама порахує <code>P_14_xW</code>.</p>"""),
        ],
        [("Czy przy stawce 'np II' (eksport usług) też trzeba przeliczać VAT na PLN?", "Przy 'np II' kwota VAT wynosi 0, natomiast w Fakturnik możesz zachować kurs NBP w polu KursWaluty dla celów księgowych."),],
        [("Чи потрібно при ставці 'np II' (експорт послуг) перераховувати VAT?", "При 'np II' сума VAT дорівнює нулю, але курс НБП можна підтягнути для бухгалтерського обліку доходу в PLN."),],
    ),
    _art(
        "split-payment-mpp-gtu-jst-gv-fa3",
        "podatki-i-walidacja",
        "Split Payment (MPP), kody GTU_01–13 oraz znaczniki JST i GV w FA(3)",
        "Split Payment (MPP), коди GTU_01–13 та прапорці JST і GV у FA(3)",
        "Kiedy faktura w KSeF musi mieć adnotację Mechanizm Podzielonej Płatności (P_18A), kiedy dodajemy kody GTU i co wpisać w polach JST oraz GV.",
        "Коли у фактурі KSeF обов’язкова позначка MPP (P_18A), коли потрібні коди GTU і що вказувати в полях JST та GV.",
        ["Split Payment MPP KSeF", "GTU w FA(3)", "JST GV Podmiot2 KSeF"],
        ["Split Payment MPP KSeF", "GTU у FA(3)", "JST GV Podmiot2"],
        "W strukturze FA(3) MPP oznaczany jest tagiem P_18A=1 (obowiązkowy m.in. przy fakturach >15 000 PLN z towarami z załącznika nr 15), kody GTU_01..13 wpisuje się na poziomie pozycji FaWiersz, a znaczniki JST i GV są obowiązkowe dla każdego nabywcy w Podmiot2.",
        "У FA(3) механізм MPP позначається тегом P_18A=1 (понад 15 000 PLN для товарів із додатку 15), коди GTU_01..13 додаються в рядках FaWiersz, а поля JST і GV обов’язкові в блоці Podmiot2.",
        [
            ("Przejrzysty edytor bez przeładowania formularza", """
<p>W <strong>Fakturnik</strong> domyślne wartości <code>JST=2 (Nie)</code> oraz <code>GV=2 (Nie)</code> są ustawione automatycznie i schowane w zwijanej sekcji, aby nie zajmować miejsca. Kody <code>GTU_01..13</code> można przypisać na stałe do towarów w Kartotece.</p>"""),
        ],
        [
            ("Чистий інтерфейс без зайвих перемикачів", """
<p>У <strong>Fakturnik</strong> значення за замовчуванням <code>JST=2 (Ні)</code> і <code>GV=2 (Ні)</code> вже виставлені й сховані у згорнуту секцію, а коди <code>GTU_01..13</code> можна закріпити за товарами в Каталозі.</p>"""),
        ],
        [("Czy kody GTU są obowiązkowe na każdej fakturze w KSeF?", "Nie, podaje się je tylko wtedy, gdy sprzedawany towar lub usługa należy do grup GTU_01–GTU_13."),],
        [("Чи коди GTU обов’язкові на кожній фактурі?", "Ні, лише для товарів і послуг із переліку GTU_01–GTU_13."),],
    ),
    _art(
        "vies-vat-ue-faktury-zagraniczne-ksef",
        "podatki-i-walidacja",
        "Weryfikacja VAT UE (VIES) i faktury zagraniczne (np II / WDT) w KSeF",
        "Перевірка VAT UE (VIES) та закордонні фактури (np II / WDT) у KSeF",
        "Jak wystawić fakturę w KSeF dla kontrahenta z Niemiec, USA lub innego kraju bez polskiego NIP? Weryfikacja VIES i obsługa BrakID.",
        "Як виставити фактуру в KSeF для клієнта з Німеччини, США чи іншої країни без польського NIP? Перевірка VIES і поле BrakID.",
        ["VIES VAT UE KSeF", "faktura dla firmy z UE KSeF", "BrakID Podmiot2 FA(3)"],
        ["VIES VAT UE KSeF", "фактура для клієнта з ЄС або США", "BrakID KSeF"],
        "Dla kontrahenta z Unii Europejskiej w Podmiot2 podajesz KodUE i NrVatUE (zamiast polskiego NIP), a dla klienta spoza UE (np. USA, Wielka Brytania) — NrID lub znacznik BrakID=1. Fakturnik sprawdza aktywność VAT UE bezpośrednio w unijnym systemie VIES.",
        "Для контрагента з ЄС у Podmiot2 вказуються KodUE та NrVatUE (замість польського NIP), а для клієнта поза ЄС (США, Британія) — NrID або BrakID=1. Fakturnik перевіряє статус VAT UE напряму в системі VIES Єврокомісії.",
        [
            ("Eksport usług (odwrotne obciążenie / np II)", """
<p>Gdy świadczysz usługi IT lub doradcze dla firmy z UE, użyj stawki <code>np II</code> i zweryfikuj numer VAT UE przyciskiem <strong>Sprawdź VIES</strong> w edytorze Fakturnik przed wygenerowaniem XML FA(3).</p>"""),
        ],
        [
            ("Експорт послуг (np II / WDT)", """
<p>Надаючи IT- або консалтингові послуги компанії з ЄС, оберіть ставку <code>np II</code> та перевірте номер платника кнопкою <strong>Sprawdź VIES</strong> прямо в редакторі Fakturnik.</p>"""),
        ],
        [("Czy zagraniczny klient dostanie fakturę bezpośrednio z KSeF?", "Nie — kontrahenci bez polskiego NIP nie mają dostępu do KSeF, dlatego po wysyłce do KSeF przekazujesz im PDF z kodem QR (np. przyciskiem Wyślij e-mail w Fakturnik)."),],
        [("Чи закордонний клієнт сам забере фактуру з KSeF?", "Ні, іноземні компанії без польського NIP не користуються KSeF — ви відправляєте їм PDF із QR-кодом (у Fakturnik є кнопка «Wyślij e-mail» з готовим вкладенням)."),],
    ),
    _art(
        "duplikaty-faktur-i-bledy-daty-wystawienia",
        "podatki-i-walidacja",
        "Jak uniknąć duplikatów faktur i błędów daty wystawienia (P_1) w KSeF",
        "Як уникнути дублікатів фактур і помилок дати виставлення (P_1) у KSeF",
        "KSeF odrzuca zduplikowane numery faktur (kod 440) i pilnuje daty wystawienia. Zobacz, jak autonumeracja, kontrola duplikatów i ostrzeżenie P_1 chronią przed błędem.",
        "KSeF відхиляє дублікати номерів і контролює дату виставлення. Як автонумерація, перевірка дублікатів і попередження P_1 рятують від помилок.",
        ["duplikat faktury KSeF", "data wystawienia P_1 KSeF", "autonumeracja faktur"],
        ["дублікат фактури KSeF", "помилка дати P_1 KSeF", "автонумерація фактур"],
        "Wysłanie faktury o numerze już zarejestrowanym w KSeF skutkuje odrzuceniem dokumentu. Fakturnik automatycznie podpowiada kolejny numer FV/RRRR/MM/NNN, wykrywa duplikaty pary Numer + NIP w bazie lokalnej i ostrzega, gdy data P_1 różni się od dzisiejszej.",
        "Повторна відправка номера, який уже є в KSeF, призводить до відхилення. Fakturnik автоматично формує наступний номер FV/RRRR/MM/NNN, перевіряє дублікати пари Номер + NIP у базі та попереджає, якщо дата P_1 не збігається із сьогоднішньою.",
        [
            ("Ochrona przed pomyłką jednym kliknięciem", """
<ul>
  <li><strong>Autonumeracja:</strong> automatyczne zwiększanie numeru faktury w ramach miesiąca lub roku.</li>
  <li><strong>Kontrola duplikatów:</strong> blokada wysłania identycznego numeru dla tego samego nabywcy.</li>
  <li><strong>Ostrzeżenie daty P_1:</strong> czytelny baner przypominający o terminach <code>offline24</code>, gdy data dokumentu jest wcześniejsza niż dzisiejsza.</li>
</ul>"""),
        ],
        [
            ("Потрійний захист від помилок нумерації", """
<ul>
  <li><strong>Автонумерація:</strong> автоматичний інкремент номера фактури в межах місяця/року.</li>
  <li><strong>Антидублікат:</strong> перевірка збігів <code>Номер + NIP</code> у локальній базі SQLite.</li>
  <li><strong>Контроль дати P_1:</strong> попередження про режим <code>offline24</code>, якщо дата документа відрізняється від поточної.</li>
</ul>"""),
        ],
        [("Czy mogę wystawić fakturę w KSeF z datą wsteczną?", "W trybie online datą wystawienia jest co do zasady dzień przesłania do KSeF; wcześniejsza data na fakturze wymaga wysyłki w trybie offline24 (najpóźniej następnego dnia roboczego)."),],
        [("Чи можна виставити фактуру в KSeF заднім числом?", "В онлайн-режимі датою виставлення вважається день відправки в KSeF; більш рання дата можлива лише в межах режиму offline24 (до наступного робочого дня)."),],
    ),

    # --- CLUSTER 5: ksiegowosc-i-archiwum ---
    _art(
        "upo-ksef-archiwum-5-lat-pdf-xml",
        "ksiegowosc-i-archiwum",
        "UPO z KSeF — jak pobierać, drukować do PDF i archiwizować przez 5 lat",
        "UPO з KSeF — як завантажувати, друкувати в PDF і зберігати 5 років",
        "Czym jest Urzędowe Poświadczenie Odbioru (UPO) w KSeF? Zobacz, jak Fakturnik automatycznie pobiera _UPO.xml i tworzy czytelny _UPO.pdf w folderach {NIP}/{RRRR-MM}.",
        "Що таке Urzędowe Poświadczenie Odbioru (UPO) у KSeF? Як Fakturnik автоматично зберігає _UPO.xml та друкований _UPO.pdf у папках {NIP}/{РРРР-ММ}.",
        ["UPO KSeF PDF", "archiwum UPO KSeF", "jak pobrać UPO z KSeF"],
        ["UPO KSeF PDF", "архів UPO KSeF", "як скачати UPO з KSeF"],
        "UPO (Urzędowe Poświadczenie Odbioru) to oficjalny dowód nadania numeru KSeF i przyjęcia faktury przez system Ministerstwa Finansów. Fakturnik po każdej wysyłce pobiera w tle _UPO.xml, generuje drukowany 1-stronicowy _UPO.pdf i układa je w katalogu {NIP}/{RRRR-MM}/.",
        "UPO — це офіційне підтвердження прийому фактури та присвоєння їй номера KSeF. Одразу після відправки Fakturnik у фоні завантажує _UPO.xml, рендерить друкований 1-сторінковий _UPO.pdf і складає все в {NIP}/{РРРР-ММ}/.",
        [
            ("Kompletne archiwum XML + PDF + UPO", """
<p>W folderze archiwum dla każdej faktury zapisywane są cztery pliki: faktura <code>.xml</code>, wizualizacja <code>.pdf</code>, oficjalne <code>_UPO.xml</code> oraz czytelne <code>_UPO.pdf</code>. Możesz też pobrać brakujące UPO jednym przyciskiem lub wyeksportować paczkę <code>archiwum_upo.zip</code> z plikiem <code>MANIFEST_UPO.csv</code>.</p>"""),
        ],
        [
            ("Повний комплект документів для податкової перевірки", """
<p>У папці архіву для кожної фактури зберігається повний набір: XML самої фактури, 1-сторінковий PDF, офіційне <code>_UPO.xml</code> та зручний для друку <code>_UPO.pdf</code>. Усе можна вивантажити в <code>archiwum_upo.zip</code> із реєстром <code>MANIFEST_UPO.csv</code>.</p>"""),
        ],
        [("Jak długo trzeba przechowywać faktury i UPO?", "Zgodnie z Ordynacją podatkową dokumenty księgowe i potwierdzenia UPO przechowuje się co do zasady przez 5 lat licząc od końca roku kalendarzowego, w którym upłynął termin płatności podatku."),],
        [("Скільки років потрібно зберігати фактури та UPO?", "За польським податковим законодавством — 5 років із кінця календарного року, в якому настав строк сплати податку."),],
    ),
    _art(
        "eksport-fakturownia-infakt-api-ksef",
        "ksiegowosc-i-archiwum",
        "Integracja KSeF z Fakturownia.pl i inFakt.pl — API, JSON i CSV",
        "Інтеграція KSeF із Fakturownia.pl та inFakt.pl — API, JSON і CSV",
        "Jak przesłać zsynchronizowane faktury KSeF (sprzedaż i koszty) prosto do Fakturownia.pl lub inFakt.pl? Bezpośrednie REST API z ochroną przed duplikatami.",
        "Як передати синхронізовані фактури KSeF (продажі й витрати) напряму у Fakturownia.pl або inFakt.pl через REST API без дублікатів?",
        ["Fakturownia API KSeF", "inFakt API KSeF", "eksport faktur do inFakt"],
        ["Fakturownia API KSeF", "inFakt API KSeF", "експорт фактур у Fakturownia"],
        "Fakturnik łączy się bezpośrednio z REST API Fakturownia.pl oraz inFakt.pl (v3), przesyłając faktury wraz z numerem KSeF, kategorią kosztową, MPK i korektami. Klucze API są szyfrowane w Windows DPAPI, a tabela accounting_exports chroni przed podwójną wysyłką.",
        "Fakturnik напряму інтегрується з REST API Fakturownia.pl та inFakt.pl (v3), передаючи фактури разом із номером KSeF, категоріями витрат, MPK та коректами. Ключі захищено Windows DPAPI, а таблиця accounting_exports виключає повторний експорт.",
        [
            ("Bezpośrednie API lub gotowy plik JSON/CSV", """
<p>Możesz wysyłać dokumenty bezpośrednio przez API (ze znacznikami <code>Fakturownia ✓</code> i <code>inFakt ✓</code> w tabeli) albo wygenerować gotowe pliki CSV/JSON do ręcznego wgrania.</p>"""),
        ],
        [
            ("Прямий API або готовий JSON/CSV експорт", """
<p>Передавайте документи в 1 клік через API (із бейджами <code>Fakturownia ✓</code> / <code>inFakt ✓</code> у таблиці) або вивантажуйте профілі CSV/JSON.</p>"""),
        ],
        [("Czy mogę wysłać też faktury zakupowe pobrane z KSeF?", "Tak, integracja obsługuje zarówno sprzedaż, jak i faktury kosztowe z przypisanym MPK oraz kategorią."),],
        [("Чи передаються також витратні фактури, завантажені з KSeF?", "Так, експортуються як продажі, так і витрати з категоріями та MPK."),],
    ),
    _art(
        "insert-epp-comarch-optima-symfonia-jpk-fa",
        "ksiegowosc-i-archiwum",
        "Eksport KSeF do InsERT (.epp), Comarch Optima XML, Symfonia FK i JPK_FA(4)",
        "Експорт KSeF у InsERT (.epp), Comarch Optima XML, Symfonia FK та JPK_FA(4)",
        "Twoja księgowa pracuje na Rachmistrzu, Rewizorze, Comarch Optima lub Symfonii? Zobacz, jak wygenerować pliki EDI++ (.epp), Optima XML i JPK_FA(4) z numerem KSeF.",
        "Ваш бухгалтер працює в InsERT, Comarch Optima або Symfonia? Як згенерувати файли EDI++ (.epp), Optima XML і JPK_FA(4) із номером KSeF.",
        ["InsERT epp KSeF", "Comarch Optima XML KSeF", "JPK_FA(4) KSeF"],
        ["InsERT epp KSeF", "Comarch Optima XML", "JPK_FA(4) генерація"],
        "Fakturnik eksportuje zsynchronizowane faktury KSeF bezpośrednio do natywnego formatu InsERT EDI++ (.epp, CP1250), rejestru VAT Comarch Optima XML (z tagiem NUMER_KSEF), profilu CSV Sage Symfonia FK oraz oficjalnego pliku kontrolnego JPK_FA(4) XML.",
        "Fakturnik експортує фактури KSeF у рідні формати польських бухгалтерських систем: InsERT EDI++ (.epp, CP1250), реєстр VAT Comarch Optima XML (з тегом NUMER_KSEF), CSV-профіль Sage Symfonia FK та контрольний XML JPK_FA(4).",
        [
            ("Paczki okresowe dla biura rachunkowego", """
<p>Jednym kliknięciem wygenerujesz też zbiorcze archiwum ZIP za wybrany miesiąc zawierające: <code>XML FA(3) + 1-str. PDF + UPO + CSV + XLSX</code>, z automatycznym odfiltrowaniem faktur oznaczonych jako spam lub prywatne (NKUP).</p>"""),
        ],
        [
            ("Комплект файлів для бухгалтера за місяць", """
<p>Окрім спеціалізованих форматів, доступний пакетний ZIP-архів за місяць: <code>XML + PDF + UPO + CSV + XLSX</code> із автоматичним відсіюванням спаму/приватних чеків (NKUP).</p>"""),
        ],
        [("Czy eksport .epp uwzględnia kodowanie CP1250 wymagane przez InsERT?", "Tak, plik EDI++ (.epp) zapisywany jest w polskim kodowaniu Windows-1250 zgodnie ze specyfikacją InsERT."),],
        [("Чи підтримується кодування CP1250 у файлах .epp для InsERT?", "Так, файли .epp формуються строго в Windows-1250."),],
    ),
    _art(
        "elixir-0-pli-przelewy-bankowe-ksef-qr-zbp",
        "ksiegowosc-i-archiwum",
        "Przelewy bankowe Elixir-0 (.pli) z numerem KSeF i kodami QR ZBP 2D",
        "Банківські перекази Elixir-0 (.pli) з номером KSeF та QR-кодами ZBP 2D",
        "Jak opłacać faktury kosztowe szybciej i zgodnie z wymogami? Paczki przelewów Elixir-0 z tagami MPP oraz skanowanie kodów QR ZBP 2D w aplikacji banku.",
        "Як оплачувати витратні фактури швидше і без помилок у реквізитах? Пакети переказів Elixir-0 із тегами MPP та QR-коди ZBP 2D для мобільного банку.",
        ["Elixir-0 KSeF", "QR ZBP 2D przelew", "tytuł przelewu numer KSeF"],
        ["Elixir-0 KSeF", "QR ZBP 2D оплата", "номер KSeF у призначенні платежу"],
        "Fakturnik generuje zbiorcze paczki przelewów Elixir-0 (.pli, CP1250) do wgrania w bankowości elektronicznej — automatycznie wpisując Numer KSeF w tytule oraz strukturę /VAT/.../IDC/.../INV/... dla Split Payment (MPP), a do szybkich płatności tworzy bankowy QR ZBP 2D.",
        "Fakturnik формує пакети групових переказів Elixir-0 (.pli, CP1250) для завантаження в інтернет-банкінг — автоматично додаючи Numer KSeF і структуру /VAT/.../IDC/.../INV/... для MPP, а також генерує банківські QR-коди ZBP 2D.",
        [
            ("Koniec z ręcznym przepisywaniem 26-cyfrowych numerów kont", """
<p>Otwórz fakturę zakupową w <strong>Fakturnik</strong> i kliknij ikonę <em>QR Przelew</em> — zeskanuj kod aplikacją swojego banku w Polsce (PKO BP, mBank, ING, Santander, Pekao), aby wszystkie dane przelewu wraz z numerem KSeF wypełniły się same.</p>"""),
        ],
        [
            ("Більше жодного ручного вводу 26 цифр IBAN", """
<p>Відкрийте вхідну фактуру у <strong>Fakturnik</strong> і натисніть <em>QR Переказ</em> — відскануйте код додатком польського банку (PKO BP, mBank, ING, Santander, Pekao), і всі поля платежу заповняться миттєво.</p>"""),
        ],
        [("Czy QR ZBP 2D działa z każdym polskim bankiem?", "Standard ZBP 2D jest oficjalnym standardem Związku Banków Polskich wspieranym przez główne banki mobilne w Polsce."),],
        [("Чи працює QR ZBP 2D з основними польськими банками?", "Так, ZBP 2D — офіційний стандарт Спілки польських банків."),],
    ),
    _art(
        "biuro-rachunkowe-multi-nip-ksef",
        "ksiegowosc-i-archiwum",
        "KSeF dla biura rachunkowego — obsługa wielu NIP (Multi-NIP) i Mini-EOD",
        "KSeF для бухгалтерського бюро — Multi-NIP керування та Mini-EOD",
        "Zarządzasz księgowością kilkunastu lub kilkudziesięciu klientów? Zobacz tryb Multi-NIP, masową synchronizację sync-all oraz oznaczanie kosztów (MPK) w Fakturnik Biuro.",
        "Ведете облік десятків клієнтів? Дізнайтесь про режим Multi-NIP, масову синхронізацію sync-all та облік витрат (MPK) у Fakturnik Biuro.",
        ["KSeF biuro rachunkowe", "Multi-NIP KSeF", "masowa synchronizacja KSeF"],
        ["KSeF для бухгалтера", "Multi-NIP KSeF", "облік кількох фірм"],
        "W trybie Multi-NIP Fakturnik pozwala przełączać się między profilami klientów (aż do 100 NIP w planie Biuro), synchronizować wszystkie firmy jednym przyciskiem sync-all, przypisywać kategorie/MPK i odfiltrowywać dokumenty NKUP lub spam przed eksportem do FK.",
        "У режимі Multi-NIP програма Fakturnik дозволяє миттєво перемикатися між профілями клієнтів (до 100 NIP у тарифі Biuro), синхронізувати всі фірми кнопкою sync-all, проставляти MPK/статуси оплат і відфільтровувати спам до експорту.",
        [
            ("Porządek w dokumentach kosztowych klientów", """
<ul>
  <li><strong>Statusy Mini-EOD:</strong> oznaczaj faktury jako <em>Zaksięgowana</em>, <em>Odrzucona / Błąd</em> lub <em>Prywatna (NKUP)</em>.</li>
  <li><strong>Oddzielne katalogi UPO:</strong> każde biuro i każdy klient ma własny podfolder <code>archive/upo/{NIP}/{RRRR-MM}/</code>.</li>
  <li><strong>Brak opłat za każdą fakturę:</strong> płacisz stały plan za stanowisko bez prowizji od liczby dokumentów.</li>
</ul>"""),
        ],
        [
            ("Порядок у витратах усіх клієнтів", """
<ul>
  <li><strong>Статуси Mini-EOD:</strong> позначайте фактури як проведені, помилкові або приватні (NKUP).</li>
  <li><strong>Ізольовані архіви:</strong> кожен NIP має власну структуру папок <code>{NIP}/{РРРР-ММ}/</code>.</li>
  <li><strong>Фіксована ціна без плати за кожну фактуру.</strong></li>
</ul>"""),
        ],
        [("Ile firm (NIP) obsługuje plan Biuro?", "Plan Biuro obsługuje do 100 profili podatników NIP w jednej lokalnej bazie."),],
        [("Скільки компаній (NIP) підтримує тариф Biuro?", "До 100 профілів платників NIP в одній локальній базі."),],
    ),
    _art(
        "bezpieczenstwo-danych-dpapi-local-first-rodo",
        "ksiegowosc-i-archiwum",
        "Local-First, Windows DPAPI i RODO — dlaczego Twoje faktury nie powinny leżeć w chmurze",
        "Local-First, Windows DPAPI та RODO — чому ваші фактури мають зберігатися локально",
        "Dlaczego lokalna baza SQLite szyfrowana przez Windows DPAPI jest bezpieczniejsza dla księgowości niż tanie programy chmurowe? Analiza prywatności i RODO.",
        "Чому локальна база SQLite із шифруванням Windows DPAPI безпечніша за хмарні сервіси для бухгалтерії? Аналіз приватності та RODO.",
        ["Local-First KSeF RODO", "Windows DPAPI bezpieczeństwo", "lokalny program do faktur bez chmury"],
        ["Local-First KSeF", "безпека бази SQLite DPAPI", "локальна програма для фактур"],
        "W architekturze Local-First wszystkie faktury, ceny, baza kontrahentów, tokeny API i certyfikaty .p12 pozostają wyłącznie na Twoim dysku (SQLite + sprzętowe szyfrowanie Windows DPAPI). Nawet w razie awarii chmury masz pełny dostęp do swojego archiwum.",
        "В архітектурі Local-First усі фактури, прайси, контрагенти, API-ключі та сертифікати .p12 зберігаються виключно на вашому ПК (SQLite + апаратне шифрування Windows DPAPI). Ваші комерційні дані не потрапляють на сторонні сервери.",
        [
            ("Pełna kontrola nad kopią zapasową", """
<p>W każdej chwili możesz wykonać spójny backup ACID bazy danych SQLite jednym kliknięciem w Ustawieniach (ZIP) i zapisać go na własnym dysku zewnętrznym lub firmowym NAS.</p>"""),
        ],
        [
            ("Повний контроль над резервними копіями", """
<p>У Налаштуваннях доступний ACID-бекап локальної бази SQLite у ZIP в один клік для збереження на власний диск або NAS.</p>"""),
        ],
        [("Czy Fakturnik wysyła moje faktury do jakiejkolwiek chmury podczas zwykłej pracy?", "Nie. Program łączy się wyłącznie z oficjalnymi API (KSeF MF, Biała Lista, NBP, VIES) oraz opcjonalnie z wybraną przez Ciebie Fakturownią/inFaktem."),],
        [("Чи передає Fakturnik мої фактури у сторонню хмару?", "Ні. Програма звертається лише напряму до державних API (KSeF МФ, Biała Lista, NBP, VIES) та на ваш вибір до Fakturownia/inFakt."),],
    ),

    # --- CLUSTER 6: dla-ukraincow-w-polsce ---
    _art(
        "ksef-dlya-fop-jdg-ukrainciv-u-polshchi",
        "dla-ukraincow-w-polsce",
        "KSeF dla Ukraińców z JDG w Polsce — kompletny start po polsku i ukraińsku",
        "KSeF для українців із JDG (ФОП) у Польщі — повний старт без стресу",
        "Prowadzisz jednoosobową działalność gospodarczą (JDG) w Polsce? Zobacz, jak podłączyć KSeF 2.0, logować się Profilem Zaufanym i wystawiać faktury po polsku z interfejsem UA.",
        "Ведете JDG (польський ФОП) у Польщі? Покроковий гід: як підключити KSeF 2.0 через Profil Zaufany або .p12 і працювати з українським/польським інтерфейсом.",
        ["KSeF dla Ukraińców JDG", "faktury JDG po ukraińsku KSeF", "Fakturnik JDG"],
        ["KSeF для українців у Польщі", "KSeF для JDG ФОП", "програма фактури Польща українською"],
        "Ukraiński przedsiębiorca prowadzący JDG w Polsce ma pełne uprawnienia do KSeF na podstawie swojego PESEL (Profil Zaufany) i NIP. Fakturnik pozwala prowadzić interfejs po ukraińsku, wystawiając w 100% poprawne polskie e-faktury FA(3) i e-maile dla klientów.",
        "Український підприємець із JDG у Польщі має доступ до KSeF за своїм PESEL (Profil Zaufany) та NIP. Fakturnik має повноцінний український інтерфейс, але формує бездоганні польські е-фактури FA(3), PDF і листи для польських контрагентів.",
        [
            ("Dlaczego Fakturnik jest wygodny dla właścicieli JDG z Ukrainy?", """
<ul>
  <li><strong>Trzy języki interfejsu (PL / UK / EN):</strong> pracujesz w wygodnym języku, a dokumenty wychodzące do KSeF i kontrahentów są zawsze po polsku.</li>
  <li><strong>Walidator chroni przed błędami językowymi i podatkowymi:</strong> pilnuje kodów pocztowych, NIP, kursów NBP dla faktur w EUR/USD oraz stawek <code>np II</code> dla klientów z zagranicy.</li>
  <li><strong>Łatwy eksport do polskiej księgowej:</strong> jednym kliknięciem robisz paczkę <code>.epp</code>, <code>Optima XML</code> lub <code>ZIP</code> na koniec miesiąca.</li>
</ul>"""),
        ],
        [
            ("Чому Fakturnik ідеальний для українців із JDG у Польщі?", """
<ul>
  <li><strong>Інтерфейс українською, польською або англійською:</strong> підказки Pre-Flight зрозумілі, а самі фактури та листи клієнтам формуються чистою польською.</li>
  <li><strong>Автокурс НБП і перевірка VIES:</strong> зручно для IT-контрактів в EUR/USD та співпраці з клієнтами з ЄС чи США.</li>
  <li><strong>Готовий експорт для польського бухгалтера:</strong> пакети для InsERT, Comarch Optima, Fakturownia, inFakt або повний ZIP за місяць.</li>
</ul>"""),
        ],
        [("Czy do wystawiania faktur w KSeF muszę mieć księgowość w chmurze?", "Nie. Wystarczy darmowy profil JDG oraz lokalny program Fakturnik na Windows."),],
        [("Чи обов’язково купувати дорогий хмарний сервіс для KSeF на JDG?", "Ні. Достатньо вашого NIP, Profil Zaufany (або .p12) і локальної програми Fakturnik."),],
    ),
    _art(
        "spolka-z-oo-ukrainci-ksef-2026",
        "dla-ukraincow-w-polsce",
        "KSeF dla Sp. z o.o. prowadzonej przez Ukraińców — ZAW-FA, pieczęć i biuro rachunkowe",
        "KSeF для Sp. z o.o. українців у Польщі — ZAW-FA, печатка та бухгалтерія",
        "Jak uruchomić KSeF w polskiej spółce z o.o. (zarząd z Ukrainy)? Złożenie ZAW-FA, certyfikat Typ 1/2 oraz udostępnianie faktur księgowej.",
        "Як підключити KSeF для польської Sp. z o.o., якщо ви засновник з України? Форма ZAW-FA, сертифікат Тип 1/2 та передача документів бухгалтеру.",
        ["Sp. z o.o. KSeF Ukraińcy", "ZAW-FA spółka KSeF", "certyfikat KSeF spółka"],
        ["Sp. z o.o. KSeF українці", "ZAW-FA для спулки", "KSeF для ТОВ у Польщі"],
        "Spółka z o.o. bez kwalifikowanej pieczęci elektronicznej musi złożyć formularz ZAW-FA w urzędzie skarbowym. Po zatwierdzeniu wyznaczony członek zarządu generuje certyfikat KSeF i może wgrać go do Fakturnik, bezpiecznie wystawiając i pobierając faktury spółki.",
        "Sp. z o.o. без електронної печатки компанії має подати в податкову форму ZAW-FA. Після цього призначений член правління генерує сертифікат KSeF і підключає його в Fakturnik для виставлення та прийому всіх фактур фірми.",
        [
            ("Praktyczna checklista dla zarządu Sp. z o.o.", """
<ol>
  <li>Sprawdź, czy spółka ma pieczęć kwalifikowaną; jeśli nie — złóż <code>ZAW-FA</code> do właściwego US.</li>
  <li>Wygeneruj w KSeF certyfikaty Typ 1 (API) i Typ 2 (offline24) jako plik <code>.p12</code>.</li>
  <li>Dodaj spółkę w <strong>Fakturnik</strong> (dane KRS/REGON/BDO uzupełnią się w Stopce), a na koniec miesiąca eksportuj paczki dla biura rachunkowego.</li>
</ol>"""),
        ],
        [
            ("Чекліст для правління Sp. z o.o.", """
<ol>
  <li>Якщо у спулки немає кваліфікованої печатки — подайте <code>ZAW-FA</code> до податкової.</li>
  <li>Згенеруйте в кабінеті KSeF сертифікати Тип 1 (API) і Тип 2 (offline24) у форматі <code>.p12</code>.</li>
  <li>Додайте фірму у <strong>Fakturnik</strong> (KRS/REGON/BDO автоматично підставляться у Stopka) і вивантажуйте готові пакети бухгалтеру.</li>
</ol>"""),
        ],
        [("Czy Fakturnik obsługuje kilka spółek z o.o. jednocześnie?", "Tak, funkcja Multi-NIP pozwala prowadzić kilka firm z jednego programu."),],
        [("Чи можна вести кілька Sp. z o.o. в одній програмі?", "Так, режим Multi-NIP дозволяє перемикатися між різними фірмами за один клік."),],
    ),
    _art(
        "yak-ne-platyty-za-khmarnyi-ksef-lokalna-prohrama",
        "dla-ukraincow-w-polsce",
        "Lokalny program do KSeF bez abonamentu za każdą fakturę — dlaczego warto?",
        "Як не переплачувати за хмарні сервіси KSeF — переваги локальної програми",
        "Większość platform chmurowych pobiera miesięczny abonament za limity faktur i przechowuje Twoje dane u siebie. Zobacz model Local-First w Fakturnik.",
        "Більшість хмарних платформ беруть щомісячну плату за ліміти фактур і тримають вашу базу у себе. Чому локальний Fakturnik вигідніший?",
        ["program do KSeF bez abonamentu", "lokalny program KSeF vs chmura", "Fakturnik cena"],
        ["програма KSeF без абонплати", "локальний софт KSeF", "економія на фактуруванні"],
        "W przeciwieństwie do drogich systemów SaaS, które ograniczają liczbę dokumentów lub każą dopłacać za OCR i UPO, Fakturnik działa lokalnie na Twoim komputerze z darmowym planem Free, nielimitowanym offline OCR oraz pełnym archiwum na własnym dysku.",
        "На відміну від хмарних сервісів із лімітами на документи та платним OCR, Fakturnik працює на вашому ПК: має безкоштовний тариф Free, необмежений офлайн OCR і повний архів UPO у вас на диску.",
        [
            ("Gdzie oszczędzasz od pierwszego miesiąca?", """
<ul>
  <li><strong>0 zł za offline OCR:</strong> rozpoznajesz dowolną liczbę skanów i PDF-ów bez kupowania pakietów AI.</li>
  <li><strong>Własne archiwum UPO:</strong> nie tracisz dostępu do swoich faktur, jeśli przestaniesz opłacać abonament SaaS.</li>
  <li><strong>Szybki start:</strong> instalacja na Windows trwa 30 sekund, bez konfiguracji serwerów.</li>
</ul>"""),
        ],
        [
            ("На чому ви економите з першого місяця?", """
<ul>
  <li><strong>0 грн/злотих за офлайн OCR:</strong> розпізнавайте скільки завгодно PDF і сканів без лімітів.</li>
  <li><strong>Ваш архів завжди з вами:</strong> база SQLite, PDF та UPO лежать на вашому ПК і не зникнуть при зміні тарифу.</li>
  <li><strong>Жодних прихованих комісій за експорт чи JPK.</strong></li>
</ul>"""),
        ],
        [("Czy przy zmianie komputera łatwo przeniosę dane Fakturnik?", "Tak, wystarczy skopiować plik backupu ZIP utworzony w Ustawieniach programu."),],
        [("Чи легко перенести базу Fakturnik на новий ноутбук?", "Так, достатньо зробити ZIP-бекап у Налаштуваннях і перенести його на новий ПК."),],
    ),
    _art(
        "mobilnyi-dostup-do-ksef-qr-telefon",
        "dla-ukraincow-w-polsce",
        "Faktury KSeF z telefonu przez bezpieczny tunel QR + PIN (HTTPS)",
        "Як виставляти і сканувати фактури KSeF з телефона через безпечний QR-тунель",
        "Potrzebujesz szybko zrobić zdjęcie paragonu/faktury telefonem albo wystawić fakturę w trasie? Zobacz, jak działa parowanie QR + 6-cyfrowy PIN w Fakturnik.",
        "Потрібно сфотографувати фактуру телефоном або виставити рахунок у дорозі? Як працює підключення за QR-кодом + 6-значний PIN у Fakturnik.",
        ["KSeF na telefonie", "zdjęcie faktury telefonem do KSeF", "QR tunel HTTPS Fakturnik"],
        ["KSeF з телефона", "фото фактури з телефона в KSeF", "мобільний доступ QR PIN"],
        "Fakturnik pozwala bezpiecznie połączyć smartfon z komputerem przez jednorazowy kod QR i 6-cyfrowy PIN (lokalne Wi-Fi, Tailscale lub szyfrowany Cloudflare Quick Tunnel HTTPS). Zrobione telefonem zdjęcie faktury od razu trafia do otwartego edytora na PC.",
        "Fakturnik дозволяє підключити смартфон до вашого ПК через одноразовий QR-код і 6-значний PIN (Wi-Fi, Tailscale або HTTPS-тунель Cloudflare). Зроблене на телефоні фото фактури миттєво підтягується у відкритий редактор на комп’ютері.",
        [
            ("Bezpieczeństwo sesji mobilnej", """
<p>Telefon otrzymuje osobną sesję <code>HttpOnly</code> ważną wyłącznie dla bieżącej pracy — urządzenie mobilne nie ma dostępu do zmiany ustawień tunelu ani ścieżek na dysku komputera, a aktywne sesje możesz rozłączyć jednym kliknięciem w trayu Windows.</p>"""),
        ],
        [
            ("Безпека мобільної сесії", """
<p>Смартфон отримує ізольовану <code>HttpOnly</code>-сесію: з телефона не можна змінити локальні шляхи чи налаштування безпеки ПК, а будь-який пристрій можна відключити в 1 клік.</p>"""),
        ],
        [("Czy muszę instalować osobną aplikację z Google Play / App Store?", "Nie, mobilny interfejs otwiera się bezpośrednio w przeglądarce telefonu po zeskanowaniu QR."),],
        [("Чи потрібно встановлювати окремий додаток на смартфон?", "Ні, мобільна версія відкривається прямо в браузері телефона після сканування QR-коду."),],
    ),
    _art(
        "podatkovi-dedlainy-pit-zus-vat-20-25",
        "dla-ukraincow-w-polsce",
        "Kalendarz podatkowy w Polsce: terminy PIT/ZUS (20.) i VAT/JPK_V7 (25.) w KSeF",
        "Податковий календар у Польщі: дедлайни PIT/ZUS (20 число) і VAT/JPK_V7 (25 число)",
        "Jak pilnować terminów podatków PIT, ZUS i VAT oraz kontrolować orientacyjny podatek do zapłaty na podstawie faktur z KSeF? Poznaj mini-dashboard KPI w Fakturnik.",
        "Як контролювати дедлайни PIT, ZUS і VAT та орієнтовну суму податку до сплати на основі фактур KSeF? Міні-дашборд KPI у Fakturnik.",
        ["terminy PIT ZUS VAT 20 25", "kalendarz podatkowy JDG", "szacowany VAT KSeF"],
        ["податковий календар Польща", "дедлайни ZUS PIT VAT", "дашборд податків JDG"],
        "W Polsce zaliczki na PIT oraz składki ZUS płatne są co do zasady do 20. dnia miesiąca, a deklaracja i podatek VAT (JPK_V7) do 25. dnia miesiąca (z przesunięciem na kolejny dzień roboczy przy weekendach/świętach). Fakturnik wylicza te daty i orientacyjny VAT na żywo.",
        "У Польщі аванс PIT і внески ZUS сплачуються до 20 числа наступного місяця, а VAT / JPK_V7 — до 25 числа (з автоматичним перенесенням, якщо дата припадає на вихідний або свято). Fakturnik показує найближчі дедлайни й орієнтовний VAT на головному дашборді.",
        [
            ("Kontrola kosztów i płatności w jednym miejscu", """
<p>Na głównym ekranie widzisz sumę sprzedaży i zakupów z bieżącego miesiąca, szacowany VAT do zapłaty oraz licznik faktur po terminie płatności.</p>"""),
        ],
        [
            ("Контроль витрат і прострочених оплат", """
<p>На дашборді одразу видно продажі й закупівлі за місяць, орієнтовний VAT до сплати та перелік неоплачених або прострочених рахунків.</p>"""),
        ],
        [("Czy kalkulator terminów uwzględnia polskie święta ustawowe?", "Tak, funkcja wyliczania terminów w pl_integrations.py sprawdza weekendy oraz stałe i ruchome święta w Polsce."),],
        [("Чи враховує календар польські державні свята?", "Так, розрахунок дат враховує вихідні та всі офіційні свята в Польщі."),],
    ),
    _art(
        "typovi-pomylky-ksef-shtrafy-perevirka",
        "dla-ukraincow-w-polsce",
        "Najczęstsze błędy przy wysyłce do KSeF 2.0 i jak Pre-Flight chroni przed karami",
        "Типові помилки при відправці в KSeF 2.0 та як Pre-Flight захищає від штрафів",
        "Błędny NIP nabywcy, brak stawki przy zw, zła kwota P_14_1W w walucie albo spóźniony offline24. Zobacz listę top 7 błędów w KSeF i sposób na ich uniknięcie.",
        "Помилковий NIP покупця, відсутня підстава при zw, неправильний P_14_1W у валюті або прострочений offline24. Топ-7 помилок у KSeF і як їх уникнути.",
        ["najczęstsze błędy KSeF", "kary KSeF 2026", "jak uniknąć błędów FA(3)"],
        ["типові помилки KSeF", "штрафи KSeF Польща", "як уникнути помилок KSeF"],
        "Najczęstsze problemy przy wysyłce do KSeF to błędna suma kontrolna NIP, brak podstawy zwolnienia przy stawce 'zw', pominięty kurs NBP dla VAT w EUR/USD, nieaktualny IBAN >15 tys. PLN oraz przegapiony termin dosłania offline24. Walidator Pre-Flight wychwytuje je przed wysyłką.",
        "Найпоширеніші помилки — невірна контрольна сума NIP, порожня підстава при ставці 'zw', неперерахований у злоті VAT для валютних фактур, IBAN поза Biała Lista понад 15 тис. PLN і пропуск терміну offline24. Pre-Flight у Fakturnik блокує їх ще до відправки.",
        [
            ("Podsumowanie: checklista przed kliknięciem «Wyślij do KSeF»", """
<ol>
  <li>Sprawdź zielony status <code>✓ Gotowa do KSeF</code> na pasku edytora.</li>
  <li>Upewnij się, że dla walut obcych pobrany jest kurs NBP.</li>
  <li>Po wysyłce poczekaj chwilę na zielony znaczek <code>UPO ✓</code> — oznacza to pełne przyjęcie dokumentu w systemie MF.</li>
</ol>"""),
        ],
        [
            ("Чекліст перед натисканням «Відправити в KSeF»", """
<ol>
  <li>Переконайтесь, що статус у шапці/низу редактора зелений: <code>✓ Gotowa do KSeF</code>.</li>
  <li>Для валютних фактур натисніть <em>Pobierz NBP</em>.</li>
  <li>Після відправки дочекайтеся завантаження <code>UPO ✓</code> у локальний архів.</li>
</ol>"""),
        ],
        [("Czy po wysłaniu faktury z błędem do KSeF można ją usunąć?", "Nie — faktura raz przyjęta do KSeF (z nadanym numerem KSeF) nie może być usunięta ani edytowana; poprawia się ją wyłącznie fakturą korygującą (KOR)."),],
        [("Чи можна видалити вже відправлену з помилкою фактуру в KSeF?", "Ні — документ із присвоєним номером KSeF неможливо видалити, помилка виправляється лише виставленням коригуючої фактури (KOR)."),],
    ),
]
