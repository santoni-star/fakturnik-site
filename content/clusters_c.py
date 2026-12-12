"""Additional 24 Google-SEO bilingual topics (48 articles) for Fakturnik."""

from .clusters_a import _art


ARTICLES_C = [
    # --- CLUSTER 7: branze-i-scenariusze ---
    _art(
        "ksef-dla-it-b2b-ryczalt-programista",
        "branze-i-scenariusze",
        "KSeF dla IT i programistów na B2B (ryczałt) — faktury w PLN, EUR i USD",
        "KSeF для IT та програмістів на B2B (ричалт) — фактури в PLN, EUR і USD",
        "Prowadzisz JDG w branży IT na ryczałcie? Zobacz, jak wystawiać faktury B2B w KSeF dla polskich software house'ów oraz klientów z UE i USA (np II).",
        "Маєте JDG в IT на ричалті? Як виставляти B2B-фактури в KSeF для польських компаній і замовників із ЄС чи США (EUR/USD, np II).",
        ["KSeF dla programisty B2B", "KSeF IT ryczałt", "faktura B2B EUR KSeF"],
        ["KSeF для програміста B2B", "KSeF IT ричалт Польща", "фактура в EUR USD KSeF"],
        "Programista B2B w Polsce wystawia jedną lub kilka faktur miesięcznie — dla polskiego kontrahenta przez KSeF w PLN lub EUR (z kursem NBP dla VAT), a dla klienta z UE/USA ze stawką 'np II' i późniejszym przekazaniem PDF mailem.",
        "IT-спеціаліст на B2B зазвичай виставляє 1–3 фактури на місяць: для польської фірми через KSeF у PLN/EUR (з курсом НБП для VAT), а для ЄС/США — зі ставкою 'np II' та відправкою PDF клієнту на пошту.",
        [
            ("Jak zautomatyzować comiesięczną fakturę IT w 15 sekund?", """
<p>W <strong>Fakturnik</strong> kliknij <em>Duplikuj</em> na zeszłomiesięcznej fakturze: numer <code>FV/RRRR/MM/NNN</code> zwiększy się automatycznie, a jeśli rozliczasz się w EUR/USD, przycisk <strong>Pobierz NBP</strong> wstawi właściwy kurs z poprzedniego dnia roboczego.</p>"""),
        ],
        [
            ("Як виставляти щомісячну IT-фактуру за 15 секунд?", """
<p>У <strong>Fakturnik</strong> натисніть <em>Дублювати</em> на минуломісячній фактурі: номер оновиться автоматично, а кнопка <strong>Pobierz NBP</strong> підставить точний курс для EUR/USD.</p>"""),
        ],
        [("Czy faktura dla klienta z USA też musi trafić do KSeF?", "Tak, po wejściu obowiązku KSeF wystawia się ją w KSeF (z BrakID lub NrID), a klientowi z USA przekazuje się wygenerowany PDF z kodem QR."),],
        [("Чи потрібно вносити в KSeF фактуру для замовника зі США?", "Так, за обов’язкового KSeF фактура реєструється в системі (з BrakID або NrID), а клієнту в США надсилається PDF із QR-кодом."),],
    ),
    _art(
        "ksef-dla-ecommerce-allegro-sklep-internetowy",
        "branze-i-scenariusze",
        "KSeF dla e-commerce i sprzedaży na Allegro — import zamówień z CSV/Excel",
        "KSeF для e-commerce і продажів на Allegro — імпорт замовлень із CSV/Excel",
        "Sprzedajesz na Allegro lub w sklepie internetowym i potrzebujesz szybko wystawiać faktury B2B do KSeF? Zobacz wsadowy import z CSV/XLSX i wysyłkę Batch.",
        "Продаєте на Allegro або у власному інтернет-магазині та виставляєте B2B-фактури в KSeF? Масовий імпорт із CSV/XLSX і пакетна відправка.",
        ["KSeF Allegro", "KSeF sklep internetowy", "masowe faktury CSV KSeF"],
        ["KSeF Allegro", "KSeF інтернет-магазин", "масовий імпорт CSV KSeF"],
        "W e-commerce ręczne przepisywanie kilkudziesięciu zamówień B2B nie ma sensu. Wyeksportuj zestawienie sprzedaży z panelu sklepu do CSV lub XLSX, wczytaj je do Fakturnik i wyślij paczką (Batch Send) prosto do KSeF.",
        "В e-commerce ручне введення десятків замовлень неефективне. Вивантажте продажі у CSV або XLSX, імпортуйте в Fakturnik через авто-мапер колонок і відправте пакетом у KSeF.",
        [
            ("Szybki obieg zamówień B2B", """
<p>Mapper kolumn w <strong>Fakturnik</strong> zapamiętuje strukturę pliku (UTF-8 i CP1250), automatycznie rozpoznaje wielopozycyjne zamówienia po numerze faktury i weryfikuje NIP nabywców przed wysyłką.</p>"""),
        ],
        [
            ("Швидкий конвеєр замовлень B2B", """
<p>Парсер у <strong>Fakturnik</strong> підтримує UTF-8 і польське CP1250, об’єднує кілька товарів одного замовлення в одну фактуру й перевіряє NIP покупців до відправки.</p>"""),
        ],
        [("Czy faktury B2C dla konsumentów na Allegro trzeba wysyłać do KSeF?", "Faktury konsumenckie (B2C) są wyłączone z obowiązku KSeF (można je wystawiać dobrowolnie)."),],
        [("Чи обов’язково відправляти в KSeF фактури для фізосіб (B2C) на Allegro?", "Ні, фактури B2C звільнені від обов’язкового KSeF."),],
    ),
    _art(
        "ksef-w-budownictwie-mpp-odwrotne-obciazenie",
        "branze-i-scenariusze",
        "KSeF w budownictwie: Split Payment (MPP), załącznik nr 15 i przelewy Elixir-0",
        "KSeF у будівництві: Split Payment (MPP), додаток №15 та перекази Elixir-0",
        "Roboty budowlane powyżej 15 000 PLN brutto wymagają w FA(3) znacznika P_18A (MPP). Zobacz, jak uniknąć błędów w fakturach budowlanych i przelewach.",
        "Будівельні роботи понад 15 000 PLN брутто вимагають у FA(3) позначки P_18A (MPP). Як уникнути помилок у будівельних фактурах та оплатах.",
        ["KSeF budownictwo MPP", "załącznik 15 KSeF P_18A", "Split Payment faktura budowlana"],
        ["KSeF будівництво Польща", "Split Payment P_18A", "додаток 15 VAT"],
        "W branży budowlanej usługi z załącznika nr 15 do ustawy o VAT na fakturach ≥15 000 PLN brutto wymagają obowiązkowego Mechanizmu Podzielonej Płatności (P_18A=1 w FA(3)) oraz specjalnego komunikatu przelewu MPP.",
        "У будівельній галузі послуги з додатку №15 на суму ≥15 000 PLN брутто вимагають обов’язкового MPP (тег P_18A=1 у FA(3)) та спеціального формату банківського переказу.",
        [
            ("Automatyczne przypomnienie MPP w Fakturnik", """
<p>Walidator Pre-Flight ostrzega za każdym razem, gdy wartość brutto <code>P_15</code> przekracza 15 000 PLN, a przy eksporcie przelewu do banku (<code>Elixir-0 .pli</code>) automatycznie dodaje blok <code>/VAT/.../IDC/.../INV/...</code>.</p>"""),
        ],
        [
            ("Автоматичний контроль MPP у Fakturnik", """
<p>Pre-Flight нагадує про MPP щоразу, коли сума брутто перевищує 15 000 PLN, а при генерації банківського переказу (<code>Elixir-0 .pli</code>) підставляє теги <code>/VAT/.../IDC/.../INV/...</code>.</p>"""),
        ],
        [("Co grozi za brak oznaczenia MPP na fakturze powyżej 15 tys. zł?", "Dodatkowe zobowiązanie podatkowe (sankcja 30% kwoty podatku z tej faktury), dlatego Pre-Flight w Fakturnik pilnuje P_18A przed wysyłką."),],
        [("Який штраф за пропуск MPP понад 15 000 PLN?", "Санкція може сягати 30% суми VAT із фактури, тому перевірка Pre-Flight спеціально контролює цей поріг."),],
    ),
    _art(
        "ksef-transport-spedycja-cmr-waluty",
        "branze-i-scenariusze",
        "KSeF w transporcie i spedycji — waluty, kursy NBP, GTU_13 i daty dostawy",
        "KSeF у транспорті та експедиції — валюти, курси НБП, GTU_13 і дати постачання",
        "Jak wystawiać faktury transportowe i spedycyjne w KSeF FA(3)? Poprawna data wykonania usługi P_6, kurs NBP w EUR oraz kod GTU_13.",
        "Як виставляти транспортні й експедиційні фактури в KSeF FA(3)? Дата виконання послуги P_6, курс НБП в EUR та код GTU_13.",
        ["KSeF transport spedycja", "GTU_13 KSeF", "faktura transportowa EUR NBP"],
        ["KSeF транспорт Польща", "GTU_13 експедиція", "транспортна фактура EUR"],
        "W transporcie kluczowe są: precyzyjna data wykonania usługi (P_6 — np. rozładunek z CMR), prawidłowy kurs NBP z dnia poprzedzającego wystawienie/obowiązek podatkowy oraz opcjonalny kod GTU_13 dla usług transportowych i gospodarki magazynowej.",
        "У транспорті критичні: точна дата надання послуги (P_6 за CMR), курс НБП за попередній робочий день і код GTU_13 для транспортно-складських послуг.",
        [
            ("Szybkie fakturowanie przewozów w Fakturnik", """
<p>W Kartotece towarów zapisujesz usługi transportowe z przypisanym kodem <code>GTU_13</code>, a w edytorze pobierasz kurs NBP jednym kliknięciem i dodajesz numer zlecenia/CMR w polu <code>DodatkowyOpis</code>.</p>"""),
        ],
        [
            ("Швидке оформлення перевезень у Fakturnik", """
<p>Збережіть транспортні послуги в Каталозі з кодом <code>GTU_13</code>, підтягуйте курс НБП в 1 клік і вказуйте номер CMR/замовлення в блоці <code>DodatkowyOpis</code>.</p>"""),
        ],
        [("Gdzie w FA(3) wpisać numer zlecenia transportowego lub CMR?", "Najwygodniej użyć sekcji DodatkowyOpis (Klucz: 'Numer CMR' / 'Zlecenie') lub pola WarunkiTransakcji."),],
        [("Куди у FA(3) вписати номер CMR або замовлення?", "Найзручніше у блок DodatkowyOpis або в умови транзакції (WarunkiTransakcji)."),],
    ),
    _art(
        "ksef-faktura-zaliczkowa-i-koncowa-fa3",
        "branze-i-scenariusze",
        "Faktura zaliczkowa (ZAL) i rozliczeniowa (ROZ) w KSeF FA(3)",
        "Авансова фактура (ZAL) і підсумкова розрахункова (ROZ) у KSeF FA(3)",
        "Jak w strukturze FA(3) prawidłowo powiązać fakturę rozliczającą (ROZ) z numerem KSeF wcześniejszej faktury zaliczkowej (ZAL)?",
        "Як у структурі FA(3) правильно пов’язати фінальну фактуру (ROZ) із номером KSeF попередньої авансової фактури (ZAL)?",
        ["faktura zaliczkowa KSeF ZAL", "faktura rozliczeniowa ROZ FA(3)", "powiązanie zaliczki KSeF"],
        ["авансова фактура KSeF ZAL", "розрахункова фактура ROZ FA(3)"],
        "W schemacie FA(3) faktury zaliczkowe oznaczane są typem RodzajFaktury=ZAL, a faktury końcowe rozliczające zaliczki jako ROZ (z podaniem numeru KSeF wcześniejszych zaliczek w bloku FakturaZaliczkowa / NrKSeFFaZaliczkowej).",
        "У схемі FA(3) авансові рахунки мають тип RodzajFaktury=ZAL, а фінальні — ROZ із обов’язковим посиланням на номери KSeF попередніх авансів.",
        [
            ("Obsługa typów dokumentów w Fakturnik", """
<p>W edytorze <strong>Fakturnik</strong> wybierasz rodzaj faktury (<code>VAT</code>, <code>KOR</code>, <code>ZAL</code>, <code>ROZ</code>, <code>UPR</code>) z listy rozwijanej, a walidator XSD natychmiast sprawdza wymagane pola dla wybranego typu.</p>"""),
        ],
        [
            ("Підтримка всіх типів фактур у Fakturnik", """
<p>У редакторі доступні типи <code>VAT</code>, <code>KOR</code>, <code>ZAL</code>, <code>ROZ</code> та <code>UPR</code>, а XSD-валідатор перевіряє специфічні поля для кожного з них.</p>"""),
        ],
        [("Czy przy rozliczeniu 100% wartości zaliczką trzeba wystawiać fakturę ROZ?", "Nie, jeśli zaliczka pokryła 100% ceny i była już wystawiona faktura zaliczkowa."),],
        [("Чи потрібна фактура ROZ, якщо аванс покрив 100% суми?", "Ні, якщо авансова фактура вже була виставлена на повні 100% оплати."),],
    ),
    _art(
        "ksef-faktura-marza-procedury-szczegolne",
        "branze-i-scenariusze",
        "Faktura VAT marża w KSeF FA(3) — procedura P_PMarzy dla komisów i biur podróży",
        "Фактура VAT маржа у KSeF FA(3) — процедура P_PMarzy для комісів і турфірм",
        "Sprzedajesz towary używane (np. auta) lub usługi turystyczne w procedurze VAT marża? Zobacz, jak oznaczyć P_PMarzy w strukturze FA(3).",
        "Продаєте вживані товари (наприклад, авто) чи туристичні послуги за процедурою VAT marża? Як вказати P_PMarzy у структурі FA(3).",
        ["faktura VAT marża KSeF", "P_PMarzy FA(3)", "komis samochodowy KSeF"],
        ["фактура VAT маржа KSeF", "P_PMarzy FA(3)", "процедура маржі Польща"],
        "Dla faktur VAT marża w sekcji Adnotacje/PMarzy należy ustawić P_PMarzy=1 oraz wybrać jedną ze szczegółowych podstaw (np. P_PMarzy_2 dla usług turystyki lub P_PMarzy_3_1 dla towarów używanych).",
        "Для фактур VAT маржа у секції Adnotacje/PMarzy вказується P_PMarzy=1 та конкретна підстава (наприклад, P_PMarzy_2 для туризму або P_PMarzy_3_1 для вживаних товарів).",
        [
            ("Prawidłowe adnotacje w XML FA(3)", """
<p>Wbudowany walidator <code>FA3_schemat.xsd</code> w <strong>Fakturnik</strong> pilnuje spójności pól adnotacji i zapobiega wysłaniu błędnej kombinacji stawek w trybie marży.</p>"""),
        ],
        [
            ("Контроль XSD у Fakturnik", """
<p>Вбудований XSD-валідатор перевіряє коректність усіх комбінацій у блоці <code>Adnotacje</code> перед відправкою в KSeF.</p>"""),
        ],
        [("Czy na fakturze VAT marża wykazuje się stawkę i kwotę VAT?", "Nie — na fakturze VAT marża podaje się wyłącznie kwotę należności ogółem bez rozbijania kwoty podatku."),],
        [("Чи показується сума VAT на фактурі VAT marża?", "Ні, вказується лише загальна сума до сплати без виокремлення податку."),],
    ),
    _art(
        "ksef-samofakturowanie-uprawnienia-fa3",
        "branze-i-scenariusze",
        "Samofakturowanie w KSeF 2.0 (znacznik P_17=1) — jak nadać uprawnienia?",
        "Самофактурування в KSeF 2.0 (позначка P_17=1) — як видати права?",
        "Nabywca wystawia faktury w imieniu sprzedawcy? Zobacz zasady samofakturowania w KSeF: nadanie uprawnień sprzedawcy i adnotacja P_17=1 w FA(3).",
        "Покупець виставляє фактури від імені продавця? Правила самофактурування в KSeF: надання прав і тег P_17=1 у FA(3).",
        ["samofakturowanie KSeF", "P_17 FA(3)", "uprawnienia do samofakturowania"],
        ["самофактурування KSeF", "P_17 FA(3)", "права самофактурування"],
        "Samofakturowanie w KSeF wymaga wcześniejszego nadania uprawnień do wystawiania faktur przez sprzedawcę na rzecz nabywcy w portalu KSeF oraz ustawienia adnotacji P_17=1 w XML FA(3).",
        "Самофактурування в KSeF потребує попередньої видачі прав від продавця покупцю в системі KSeF і заповнення тега P_17=1 у структурі FA(3).",
        [
            ("Kontrola uprawnień i archiwum", """
<p>Po wysłaniu takiej faktury w KSeF obie strony widzą dokument w swoich rejestrach, a <strong>Fakturnik</strong> automatycznie archiwizuje UPO wraz z XML i PDF.</p>"""),
        ],
        [
            ("Облік в архіві", """
<p>Після реєстрації такої фактури в KSeF обидві сторони бачать її у своїх реєстрах, а <strong>Fakturnik</strong> зберігає UPO, XML і PDF локально.</p>"""),
        ],
        [("Czy samofakturowanie w KSeF wymaga nadal pisemnej zgody stron?", "Tak, w KSeF musi istnieć uprzednia umowa w sprawie samofakturowania oraz nadane uprawnienie w systemie."),],
        [("Чи потрібна угода сторін для самофактурування в KSeF?", "Так, необхідна попередня домовленість і надані права в самому KSeF."),],
    ),
    _art(
        "ksef-faktura-uproszczona-paragon-z-nip-450-zl",
        "branze-i-scenariusze",
        "Paragon z NIP do 450 zł (faktura uproszczona) a KSeF — co się zmienia?",
        "Чек із NIP до 450 злотих (спрощена фактура) та KSeF — що змінюється?",
        "Czy paragony z NIP nabywcy do 450 zł brutto (faktury uproszczone) muszą trafiać do KSeF? Sprawdź okres przejściowy i typ UPR w FA(3).",
        "Чи мають чеки з NIP покупця до 450 PLN брутто (спрощені фактури) потрапляти до KSeF? Перехідний період і тип UPR у FA(3).",
        ["paragon z NIP 450 zł KSeF", "faktura uproszczona UPR KSeF"],
        ["чек з NIP 450 злотих KSeF", "спрощена фактура UPR"],
        "W strukturze FA(3) faktura uproszczona posiada dedykowany wariant RodzajFaktury=UPR. Paragony z NIP do 450 zł wystawiane z kas rejestrujących korzystają z okresu przejściowego do końca 2026 roku, po czym również przejdą do KSeF.",
        "У структурі FA(3) для спрощених фактур передбачено тип RodzajFaktury=UPR. Касові чеки з NIP до 450 PLN мають перехідний період до кінця 2026 року, після чого також перейдуть у KSeF.",
        [
            ("Jak rozliczać takie paragony po stronie kosztów?", """
<p>W <strong>Fakturnik</strong> zeskanujesz lub sfotografujesz taki dokument przez offline OCR, zapiszesz go w rejestrze zakupów Mini-EOD i przypiszesz kategorię/MPK dla księgowej.</p>"""),
        ],
        [
            ("Як вести облік таких чеків у витратах?", """
<p>У <strong>Fakturnik</strong> ви можете розпізнати такий документ через офлайн OCR, додати в облік витрат Mini-EOD і проставити категорію/MPK для бухгалтера.</p>"""),
        ],
        [("Czy fakturę uproszczoną UPR można wysłać przez Fakturnik?", "Tak, w edytorze dostępny jest typ UPR obsługiwany przez generator XML FA(3)."),],
        [("Чи можна виставити спрощену фактуру UPR через Fakturnik?", "Так, тип UPR підтримується в редакторі та генераторі XML FA(3)."),],
    ),
    _art(
        "ksef-faktura-proforma-czy-wysylac",
        "branze-i-scenariusze",
        "Faktura proforma a KSeF — czy wysyła się ją do systemu Ministerstwa Finansów?",
        "Фактура-проформа та KSeF — чи потрібно відправляти її до Мінфіну?",
        "Czy faktura proforma trafia do KSeF? Wyjaśniamy, dlaczego proforma nie jest dokumentem księgowym w rozumieniu ustawy o VAT i jak szybko zamienić ją na e-fakturę.",
        "Чи потрапляє проформа в KSeF? Пояснюємо, чому проформа не є фіскальним документом, і як швидко перетворити її на e-фактуру FA(3).",
        ["proforma a KSeF", "czy proforma do KSeF", "zamiana proformy na fakturę KSeF"],
        ["проформа KSeF", "чи треба відправляти проформу в KSeF"],
        "Faktura proforma NIE jest fakturą w rozumieniu ustawy o VAT i NIE wysyła się jej do KSeF. Służy wyłącznie jako oferta lub wezwanie do zapłaty; do KSeF trafia dopiero właściwa faktura VAT lub zaliczkowa po otrzymaniu wpłaty/sprzedaży.",
        "Проформа НЕ є фактурою в розумінні закону про VAT і НЕ відправляється до KSeF. Це лише комерційна пропозиція/рахунок на передоплату; у KSeF відправляється тільки фінальна VAT або авансова фактура.",
        [
            ("Szybkie tworzenie faktury na podstawie proformy", """
<p>Jeśli otrzymałeś lub wystawiłeś proformę w PDF, wrzuć ją do <strong>Fakturnik</strong> przez Smart Import — program w sekundę wczyta kontrahenta i pozycje, a Ty wystawisz właściwą fakturę VAT do KSeF.</p>"""),
        ],
        [
            ("Швидке перетворення проформи на фактуру KSeF", """
<p>Закиньте PDF проформи у <strong>Fakturnik</strong> — Smart Import миттєво підтягне контрагента і позиції, а ви просто зміните номер і відправите справжню фактуру в KSeF.</p>"""),
        ],
        [("Czy wysłanie proformy do KSeF jest błędem?", "Tak, KSeF służy wyłącznie do prawdziwych dokumentów sprzedaży (VAT, KOR, ZAL, ROZ, UPR)."),],
        [("Чи буде помилкою відправити проформу в KSeF?", "Так, до KSeF потрапляють лише реальні податкові фактури."),],
    ),
    _art(
        "ksef-korekta-zbiorcza-rabat-fa3",
        "branze-i-scenariusze",
        "Zbiorcza faktura korygująca (rabat za okres) w KSeF FA(3)",
        "Зведена коригуюча фактура (знижка за період) у KSeF FA(3)",
        "Jak wystawić zbiorczą korektę rabatową obejmującą wiele faktur z jednego miesiąca w strukturze FA(3)? Pole OkresFaKorygowanej i powtarzalne DaneFaKorygowanej.",
        "Як виставити зведену коректу (наприклад, ретро-бонус чи знижку за місяць) на кілька фактур у структурі FA(3)?",
        ["korekta zbiorcza KSeF", "rabat za okres FA(3)", "OkresFaKorygowanej"],
        ["зведена коректа KSeF", "знижка за період FA(3)"],
        "Zbiorcza korekta w FA(3) może wskazywać blok OkresFaKorygowanej (gdy rabat dotyczy wszystkich dostaw z danego okresu) oraz wielokrotne bloki DaneFaKorygowanej z numerami KSeF korygowanych dokumentów.",
        "Зведена коректа у FA(3) використовує поле OkresFaKorygowanej (коли знижка охоплює весь період) або перелік блоків DaneFaKorygowanej із номерами KSeF відповідних фактур.",
        [
            ("Walidacja korekt przed wysyłką", """
<p>Każda korekta wygenerowana w <strong>Fakturnik</strong> przechodzi pełną weryfikację schematu <code>FA3_schemat.xsd</code>, dzięki czemu nie musisz martwić się o kolejność tagów XML.</p>"""),
        ],
        [
            ("Перевірка корект перед відправкою", """
<p>Кожна коректа в <strong>Fakturnik</strong> перевіряється за офіційною схемою <code>FA3_schemat.xsd</code>, що виключає технічні відмови KSeF.</p>"""),
        ],
        [("Czy przy rabacie do wszystkich faktur z okresu trzeba podawać numer każdej pozycji?", "Przy rabacie do całego okresu (art. 106j ust. 3) podaje się okres, którego dotyczy opust, bez powtarzania wszystkich pozycji."),],
        [("Чи треба перелічувати кожну позицію при знижці на весь місяць?", "Ні, за законом достатньо вказати період і суму знижки."),],
    ),
    _art(
        "ksef-dla-konsumentow-b2c-osoby-prywatne",
        "branze-i-scenariusze",
        "Faktury B2C dla osób prywatnych a KSeF — BrakID i wysyłka PDF mailem",
        "Фактури B2C для фізичних осіб і KSeF — BrakID та відправка PDF поштою",
        "Wystawiasz czasem faktury imienne dla konsumentów (bez NIP)? Zobacz, jak działa znacznik BrakID=1 w Podmiot2 i przekazywanie PDF z kodem QR.",
        "Іноді виставляєте іменні фактури фізичним особам без NIP? Як працює поле BrakID=1 у Podmiot2 та відправка PDF із QR-кодом.",
        ["faktury B2C KSeF", "faktura dla osoby prywatnej KSeF", "BrakID=1 Podmiot2"],
        ["фактура для фізособи KSeF", "B2C фактура Польща", "BrakID=1"],
        "Faktury dla osób fizycznych nieprowadzących działalności (B2C) są wyłączone z obowiązku KSeF, ale można je wystawiać dobrowolnie. W strukturze FA(3) taki nabywca otrzymuje znacznik BrakID=1 w sekcji Podmiot2.",
        "Фактури для приватних осіб (B2C) не є обов’язковими для KSeF, але за бажання їх можна реєструвати добровільно — тоді в Podmiot2 ставиться прапорець BrakID=1.",
        [
            ("Jednym kliknięciem e-mail z PDF do klienta", """
<p>W edytorze <strong>Fakturnik</strong> rozwijasz opcje podatkowe nabywcy, zaznaczasz <code>BrakID</code>, a po wygenerowaniu PDF klikasz <strong>Wyślij e-mail</strong>, by utworzyć gotową wiadomość z załącznikiem PDF.</p>"""),
        ],
        [
            ("Швидка відправка PDF клієнту на пошту", """
<p>У <strong>Fakturnik</strong> достатньо поставити прапорець <code>BrakID</code>, а після формування PDF натиснути <strong>Надіслати e-mail</strong> — створиться чернетка листа з вкладеним PDF.</p>"""),
        ],
        [("Czy konsument ma dostęp do mojego KSeF?", "Nie, osoba prywatna otrzymuje fakturę poza KSeF (np. PDF mailem lub wydruk z kodem QR)."),],
        [("Чи може звичайний покупець-фізособа зайти в KSeF?", "Ні, фізособа отримує від вас PDF із QR-кодом поштою або в друкованому вигляді."),],
    ),
    _art(
        "ksef-najem-prywatny-i-nieruchomosci",
        "branze-i-scenariusze",
        "KSeF przy wynajmie lokali i nieruchomości — refaktury mediów i czynsz",
        "KSeF при оренді нерухомості та приміщень — рефактури комунальних і оренда",
        "Wynajmujesz lokal firmie lub refakturujesz prąd i wodę? Sprawdź, kiedy wynajmujący musi wysłać fakturę do KSeF i jak automatyzować comiesięczne rachunki.",
        "Здаєте приміщення бізнесу чи перевиставляєте комунальні послуги? Коли потрібен KSeF і як автоматизувати щомісячні рахунки.",
        ["KSeF najem nieruchomości", "refaktura mediów KSeF", "najem prywatny KSeF"],
        ["KSeF оренда Польща", "рефактура комунальних KSeF"],
        "Wynajem na rzecz innych firm (B2B) przez podatnika VAT (lub nawet zwolnionego z VAT w ramach najmu prywatnego po wejściu obowiązku B2B) podlega fakturowaniu w KSeF — również w zakresie refaktur mediów.",
        "Оренда для бізнесу (B2B) і перевиставлення комунальних послуг підпадають під KSeF. Для регулярних щомісячних рахунків зручно використовувати функцію дублювання фактури.",
        [
            ("Powtarzalne faktury za czynsz i media", """
<p>W <strong>Fakturnik</strong> zapisujesz najemcę w Kartotece oraz stałe pozycje (Czynsz, Energia, Woda) w katalogu usług, dzięki czemu co miesiąc wystawiasz fakturę w mniej niż pół minuty.</p>"""),
        ],
        [
            ("Регулярні фактури за оренду в 2 кліки", """
<p>Збережіть орендаря в Картотеці, а позиції (Оренда, Електрика, Вода) — у Каталозі послуг Fakturnik, щоб щомісяця формувати рахунок за 20 секунд.</p>"""),
        ],
        [("Czy najem prywatny na rzecz osoby fizycznej bez firmy wymaga KSeF?", "Nie, wynajem wyłącznie na rzecz konsumentów (B2C) nie podlega obowiązkowi KSeF."),],
        [("Чи потрібен KSeF при оренді квартири звичайній фізособі?", "Ні, оренда B2C для приватних осіб звільнена від обов’язкового KSeF."),],
    ),

    # --- CLUSTER 8: praktyka-ksef-i-prawo ---
    _art(
        "jak-pobrac-faktury-zakupowe-z-ksef",
        "praktyka-ksef-i-prawo",
        "Jak pobierać faktury zakupowe (kosztowe) z KSeF automatycznie na komputer?",
        "Як автоматично завантажувати вхідні (витратні) фактури з KSeF на комп’ютер?",
        "Od 2026 roku dostawcy nie będą wysyłać Ci faktur mailem — musisz je pobierać z KSeF. Zobacz automatyczną synchronizację Subject2 i filtr spamu w Fakturnik.",
        "Із 2026 року постачальники не мусять слати фактури поштою — їх треба забирати з KSeF. Як працює автосинхронізація Subject2 і фільтр спаму у Fakturnik.",
        ["jak pobrać faktury zakupowe z KSeF", "synchronizacja Subject2 KSeF", "faktury kosztowe KSeF"],
        ["як скачати вхідні фактури з KSeF", "витратні фактури KSeF", "синхронізація Subject2"],
        "Fakturnik łączy się z API KSeF 2.0 (Subject2), pobiera przyrostowo nowe faktury kosztowe wystawione na Twój NIP, parsuje ich XML do czytelnego podglądu PDF i pozwala oznaczyć niechciane dokumenty jako 'Odrzucona / Spam'.",
        "Fakturnik підключається до KSeF 2.0 (Subject2), завантажує нові витратні фактури на ваш NIP, рендерить їх у зручний 1-сторінковий PDF і дозволяє відсіювати помилкові/спам-документи.",
        [
            ("Auto-synchronizacja przy starcie i tryb Multi-NIP", """
<p>W Ustawieniach możesz włączyć <strong>Auto-synchronizację przy uruchomieniu</strong>, a dla biur rachunkowych dostępny jest przycisk <code>Synchronizuj wszystkie NIP</code>.</p>"""),
        ],
        [
            ("Автосинхронізація при запуску та Multi-NIP", """
<p>У Налаштуваннях можна увімкнути автоматичне завантаження нових фактур при старті програми, а в режимі Biuro — синхронізувати всі NIP однією кнопкою.</p>"""),
        ],
        [("Co zrobić, jeśli oszust wystawi w KSeF pustą fakturę na mój NIP?", "W Fakturnik oznaczasz taki dokument statusem Mini-EOD 'Odrzucona / Błąd' — nie trafi wtedy do eksportu księgowego (.epp, Optima, JPK)."),],
        [("Що робити, якщо хтось помилково або шахрайськи виставив фактуру на мій NIP?", "Позначте її статусом «Відхилена / Помилка» у Mini-EOD — вона не потрапить у бухгалтерський експорт."),],
    ),
    _art(
        "jak-sprawdzic-fakture-ksef-po-numerze",
        "praktyka-ksef-i-prawo",
        "Jak sprawdzić autentyczność faktury KSeF po numerze lub kodzie QR?",
        "Як перевірити справжність фактури KSeF за номером або QR-кодом?",
        "Dostałeś PDF faktury od kontrahenta? Sprawdź, czy dokument faktycznie figuruje w KSeF za pomocą kodu QR KOD I oraz 35-znakowego Numeru KSeF.",
        "Отримали PDF-фактуру від постачальника? Як перевірити її реальність у KSeF за QR-кодом KOD I та 35-значним номером KSeF.",
        ["jak sprawdzić fakturę KSeF", "numer KSeF weryfikacja", "kod QR weryfikacja faktury"],
        ["перевірка фактури KSeF", "номер KSeF", "QR код фактура"],
        "Każda faktura zarejestrowana w KSeF otrzymuje unikalny 35-znakowy Numer KSeF (np. 5260250995-20260401-XXXXXX-XX) oraz kod QR KOD I z linkiem weryfikacyjnym opartym na skrócie SHA-256 pliku XML.",
        "Кожна зареєстрована фактура отримує унікальний 35-значний номер KSeF (наприклад, 5260250995-20260401-XXXXXX-XX) та QR-код KOD I із SHA-256 хешем XML-файлу.",
        [
            ("Weryfikacja w Twojej bazie Fakturnik", """
<p>Zsynchronizowane z KSeF faktury w <strong>Fakturnik</strong> automatycznie mają przypisany oryginalny Numer KSeF i status pobranego UPO, co wyklucza pomyłkę co do autentyczności dokumentu.</p>"""),
        ],
        [
            ("Звірка у вашому архіві Fakturnik", """
<p>Синхронізовані документи у <strong>Fakturnik</strong> завжди містять офіційний номер KSeF і підтвердження UPO, що гарантує їхню юридичну чинність.</p>"""),
        ],
        [("Czy numer faktury nadany przez mój program (P_2) to to samo co Numer KSeF?", "Nie — P_2 to Twój własny numer (np. FV/2026/04/01), a Numer KSeF nadaje system Ministerstwa Finansów po przyjęciu XML."),],
        [("Чи власний номер фактури (P_2) і Numer KSeF — це одне й те саме?", "Ні — P_2 задаєте ви самі (напр. FV/2026/04/01), а 35-значний Numer KSeF присвоює сервер Мінфіну."),],
    ),
    _art(
        "token-ksef-czy-certyfikat-p12-co-wybrac",
        "praktyka-ksef-i-prawo",
        "Token KSeF czy certyfikat .p12? Co wybrać w KSeF 2.0",
        "Токен KSeF чи сертифікат .p12? Що обрати у KSeF 2.0",
        "Porównanie uwierzytelniania w KSeF 2.0: certyfikat KSeF Typ 1/2 (.p12), podpis XAdES oraz Profil Zaufany. Co jest najwygodniejsze w codziennej pracy?",
        "Порівняння методів авторизації в KSeF 2.0: сертифікат KSeF Тип 1/2 (.p12), XAdES та Profil Zaufany. Що обрати на практиці?",
        ["token KSeF czy certyfikat", "certyfikat KSeF 2.0", "uwierzytelnianie KSeF"],
        ["токен KSeF чи сертифікат", "авторизація KSeF 2.0"],
        "W KSeF 2.0 kluczową rolę przejmują dedykowane certyfikaty KSeF (Typ 1 do sesji API oraz Typ 2 do kodów QR offline24) w pliku .p12. Dla sporadycznej pracy świetnie sprawdza się Profil Zaufany.",
        "У KSeF 2.0 основним надійним інструментом стають сертифікати KSeF (Тип 1 для API та Тип 2 для offline24 QR) у файлі .p12. Для рідких відправок підходить також Profil Zaufany.",
        [
            ("Dlaczego warto wgrać .p12 do Fakturnik?", """
<p>Z wgranym certyfikatem <code>.p12</code> (chronionym przez Windows DPAPI) <strong>Fakturnik</strong> odnawia sesję automatycznie w tle — wysyłasz faktury i pobierasz UPO jednym kliknięciem bez ciągłego logowania.</p>"""),
        ],
        [
            ("Чому зручніше підключити .p12 у Fakturnik?", """
<p>Із сертифікатом <code>.p12</code> (захищеним через DPAPI) програма сама автоматично відкриває і закриває сесії KSeF у фоні без повторного логіну.</p>"""),
        ],
        [("Czy Fakturnik przechowuje hasło do mojego certyfikatu .p12 w bazie w formie jawnej?", "Nigdy — zarówno plik .p12, jak i jego hasło są szyfrowane sprzętowo przez Windows DPAPI (CryptProtectData)."),],
        [("Чи зберігається пароль від .p12 у базі відкритим текстом?", "Ніколи — і сертифікат, і пароль шифруються через Windows DPAPI."),],
    ),
    _art(
        "nota-korygujaca-w-ksef-czy-istnieje",
        "praktyka-ksef-i-prawo",
        "Nota korygująca w KSeF — dlaczego znika i jak ją zastąpić?",
        "Коригуюча нота (nota korygująca) у KSeF — чому зникає та чим замінити?",
        "W obowiązkowym KSeF nabywca nie wystawi już noty korygującej nawet przy literówce w nazwie lub adresie. Zobacz, jak poprawiać błędy formalne przez fakturę KOR.",
        "В обов’язковому KSeF покупець більше не може виставити ноту коригуючу навіть при помилці в назві чи адресі. Як виправляти реквізити через KOR.",
        ["nota korygująca KSeF", "błąd w adresie na fakturze KSeF", "korekta danych nabywcy KSeF"],
        ["коригуюча нота KSeF", "помилка в реквізитах KSeF"],
        "W KSeF zlikwidowano instytucję noty korygującej wystawianej przez nabywcę. Każdy błąd — nawet literówkę w adresie lub NIP — musi skorygować sprzedawca za pomocą faktury korygującej (KOR) w KSeF.",
        "У KSeF скасовано коригуючі ноти від покупця. Будь-яку помилку (навіть у назві чи адресі) має виправити продавець шляхом виставлення фактури KOR у KSeF.",
        [
            ("Błyskawiczna korekta danych nabywcy", """
<p>W <strong>Fakturnik</strong> sprawdzasz dane kontrahenta z Białej Listy VAT przed wysyłką, a w razie pomyłki tworzysz korektę <code>KOR</code> jednym kliknięciem.</p>"""),
        ],
        [
            ("Запобігання помилкам до відправки", """
<p>Перевірка контрагента за Biała Lista VAT у <strong>Fakturnik</strong> заповнює точні реквізити автоматично, а при потребі <code>KOR</code> створюється в 1 клік.</p>"""),
        ],
        [("Co zrobić, jeśli sprzedawca wpisał zły NIP nabywcy w KSeF?", "Należy wystawić fakturę korygującą do zera dla błędnego NIP oraz nową, poprawną fakturę z właściwym NIP nabywcy."),],
        [("Що робити, якщо в KSeF вказано чужий/помилковий NIP покупця?", "Потрібно виставити коректу «до нуля» на помилковий NIP і нову фактуру з правильним NIP."),],
    ),
    _art(
        "bledy-walidacji-schema-fa3-1-0e-rozwiazania",
        "praktyka-ksef-i-prawo",
        "Najczęstsze błędy walidacji XSD FA(3) 1-0E i szybkie rozwiązania",
        "Найчастіші помилки валідації XSD FA(3) 1-0E та їх швидке вирішення",
        "Błąd schematu XSD w KSeF (np. kolejność elementów, format daty, puste tagi JST/GV)? Zobacz, jak lokalna walidacja przed wysyłką eliminuje 100% błędów technicznych.",
        "Помилка XSD у KSeF (порядок тегів, формат дати, порожні JST/GV)? Як локальна XSD-перевірка усуває 100% технічних відмов.",
        ["błędy XSD FA(3)", "FA3_schemat.xsd walidacja", "błąd 400 schema KSeF"],
        ["помилки XSD FA(3)", "валідація FA3_schemat.xsd"],
        "Większość technicznych odrzuceń XML w KSeF wynika ze złej kolejności tagów (XSD sequence), błędnego formatu daty RRRR-MM-DD, braku znaczników JST/GV lub pustych węzłów. Fakturnik waliduje każdy XML lokalnie przeciwko FA3_schemat.xsd przed połączeniem z serwerem.",
        "Більшість технічних відмов KSeF спричинена порушенням порядку тегів XSD, формату дати або відсутністю JST/GV. Fakturnik перевіряє XML локально за офіційним FA3_schemat.xsd ще до запиту на сервер.",
        [
            ("Przetestowane na wszystkich 26 oficjalnych przykładach MF", """
<p>Generator XML w <strong>Fakturnik</strong> jest automatycznie testowany w naszej bazie testów na wszystkich 26 oficjalnych plikach przykładowych FA(3) opublikowanych przez Ministerstwo Finansów.</p>"""),
        ],
        [
            ("Перевірено на всіх 26 офіційних прикладах Мінфіну", """
<p>Наш генератор і парсер XML проходять автотести на всіх 26 офіційних зразках FA(3) від Міністерства фінансів Польщі.</p>"""),
        ],
        [("Czy mogę zapisać sam plik XML FA(3) bez wysyłania do KSeF?", "Tak — przycisk 'Zapisz szkic ▾ → Zapisz XML FA(3)' eksportuje zwalidowany plik XML na dysk."),],
        [("Чи можна зберегти чистий XML FA(3) на диск без відправки?", "Так — у меню збереження є окрема кнопка «Зберегти XML FA(3)»."),],
    ),
    _art(
        "limity-api-ksef-429-paczki-batch",
        "praktyka-ksef-i-prawo",
        "Limity zapytań KSeF API (błąd 429) i wysyłka wsadowa większych paczek",
        "Ліміти запитів KSeF API (помилка 429) і пакетна відправка великих обсягів",
        "Wysyłasz kilkadziesiąt lub kilkaset faktur jednocześnie? Zobacz, jak działa automatyczna obsługa nagłówka Retry-After (429) i sesje Batch w Fakturnik.",
        "Відправляєте десятки чи сотні фактур одночасно? Як працює автоповтор при коді 429 (Retry-After) та пакетна відправка у Fakturnik.",
        ["limit KSeF 429", "Retry-After KSeF API", "wysyłka batch KSeF"],
        ["ліміт KSeF 429", "пакетна відправка KSeF"],
        "API KSeF 2.0 nakłada limity częstotliwości zapytań (HTTP 429 Too Many Requests). Klient sieciowy w Fakturnik automatycznie odczytuje nagłówek Retry-After, odczekuje bezpieczny czas i ponawia wysyłkę lub pobieranie UPO bez utraty danych.",
        "API KSeF 2.0 має ліміти на частоту запитів (HTTP 429). Клієнт у Fakturnik автоматично зчитує заголовок Retry-After, робить паузу та повторює відправку чи завантаження UPO без збоїв.",
        [
            ("Bezpieczna wysyłka wielopozycyjnych paczek", """
<p>Zaznacz wiele szkiców na liście faktur i kliknij <strong>Wyślij zaznaczone</strong> — program obsłuży sesję wsadową, a po jej zamknięciu pobierze numery KSeF i UPO dla każdego dokumentu.</p>"""),
        ],
        [
            ("Надійна масова відправка", """
<p>Виділіть потрібні чернетки у списку й натисніть <strong>Відправити вибрані</strong> — програма сама проведе сесію і завантажить UPO для кожного документа.</p>"""),
        ],
        [("Czy przy błędzie 429 muszę wysyłać faktury ponownie ręcznie?", "Nie, klient KSeF w Fakturnik obsługuje retry automatycznie."),],
        [("Чи потрібно вручну перезапускати відправку при помилці 429?", "Ні, клієнт Fakturnik обробляє повторні спроби автоматично."),],
    ),
    _art(
        "kurs-nbp-na-fakturze-korygujacej-ksef",
        "praktyka-ksef-i-prawo",
        "Kurs NBP na fakturze korygującej w walucie obcej w KSeF",
        "Курс НБП на коригуючій фактурі в іноземній валюті у KSeF",
        "Jaki kurs waluty zastosować przy wystawianiu korekty (KOR) w EUR lub USD do KSeF? Zasady kursu historycznego vs bieżącego dla opustów i pomyłek.",
        "Який курс валюти застосовувати при створенні коректи (KOR) в EUR або USD у KSeF? Історичний курс проти поточного.",
        ["kurs waluty na korekcie KSeF", "faktura korygująca EUR NBP"],
        ["курс НБП коректа KSeF", "коригуюча фактура в EUR"],
        "Co do zasady przy korekcie błędu lub zwrotu towaru stosuje się kurs historyczny z faktury pierwotnej, natomiast przy zbiorczym opuście/rabacie po wystawieniu faktury — kurs z dnia poprzedzającego wystawienie korekty. Fakturnik pozwala zachować kurs oryginału lub pobrać aktualny z NBP.",
        "При виправленні помилки чи поверненні зазвичай береться історичний курс первинної фактури, а при новій знижці — курс НБП перед датою коректи. У Fakturnik можна залишити старий курс або підтягнути новий із НБП.",
        [
            ("Spójność pól KursWaluty i P_14_1W", """
<p>W edytorze <strong>Fakturnik</strong> pole kursu jest zawsze widoczne dla walut obcych, a przycisk <em>Pobierz NBP</em> pozwala w ułamku sekundy dopasować kurs do wybranej daty.</p>"""),
        ],
        [
            ("Точний розрахунок P_14_1W", """
<p>У <strong>Fakturnik</strong> курс автоматично перераховує польський еквівалент VAT для схеми FA(3).</p>"""),
        ],
        [("Czy w eksporcie do Fakturownia/Optima kurs NBP jest przekazywany?", "Tak, zachowywany jest zarówno kod waluty, jak i przelicznik PLN."),],
        [("Чи передається курс НБП при експорті в бухгалтерію?", "Так, зберігаються і валюта, і курс/сума в PLN."),],
    ),
    _art(
        "jak-przeniesc-archiwum-faktur-ksef-na-nowy-komputer",
        "praktyka-ksef-i-prawo",
        "Jak przenieść bazę faktur KSeF i archiwum UPO na nowy komputer?",
        "Як перенести базу фактур KSeF і архів UPO на новий комп’ютер?",
        "Zmieniasz laptopa z Windows? Zobacz, jak jednym kliknięciem wykonać spójny backup ACID bazy SQLite i przenieść wszystkie faktury oraz archiwum UPO.",
        "Змінюєте ноутбук із Windows? Як в 1 клік зробити ACID-бекап бази SQLite та перенести всі фактури й архів UPO.",
        ["przeniesienie bazy KSeF", "backup SQLite Fakturnik", "archiwum faktur nowy komputer"],
        ["перенесення бази KSeF", "бекап Fakturnik", "новий комп'ютер фактури"],
        "Wszystkie dane programu Fakturnik przechowywane są w jednym katalogu %APPDATA%\\KSeFBridge (database.sqlite oraz archive/upo). W Ustawieniach zrobisz spójny backup ZIP bazy danych jednym kliknięciem.",
        "Усі дані Fakturnik лежать в одній папці %APPDATA%\\KSeFBridge (database.sqlite та archive/upo). У Налаштуваннях можна за секунду створити цілісний ZIP-бекап бази.",
        [
            ("Bezpieczne ponowne wgranie certyfikatu .p12 na nowym PC", """
<p>Ze względu na sprzętowe szyfrowanie <strong>Windows DPAPI</strong> powiązane z konkretnym komputerem i kontem Windows, na nowym laptopie wystarczy ponownie wskazać swój plik <code>.p12</code> i wpisać hasło w Ustawieniach — cała historia faktur i UPO z bazy odtworzy się natychmiast.</p>"""),
        ],
        [
            ("Чому на новому ПК треба заново вказати .p12?", """
<p>Оскільки <strong>Windows DPAPI</strong> прив’язує шифрування ключа до конкретного пристрою та облікового запису Windows, це захищає ваш сертифікат від викрадення. На новому ПК достатньо один раз підключити файл <code>.p12</code> заново.</p>"""),
        ],
        [("Czy archiwum PDF i XML UPO można trzymać w folderze OneDrive lub na dysku sieciowym?", "Tak — w Ustawieniach eksportu możesz wskazać dowolną własną ścieżkę docelową dla folderu archiwum UPO."),],
        [("Чи можна зберігати папку архіву UPO в синхронізованій папці або на іншому диску?", "Так, у Налаштуваннях можна вибрати будь-яку кастомну папку для архіву UPO."),],
    ),
    _art(
        "wysylka-faktury-ksef-mailem-do-klienta-pdf",
        "praktyka-ksef-i-prawo",
        "Wysyłka faktury KSeF mailem do klienta (.eml + załącznik PDF z kodem QR)",
        "Відправка фактури KSeF клієнту на e-mail (.eml + вкладення PDF із QR-кодом)",
        "Jak wysłać klientowi zagranicznemu lub w trybie offline24 gotową fakturę PDF z kodem QR jednym kliknięciem? Generator szkicu .eml w Fakturnik.",
        "Як відправити закордонному клієнту або в режимі offline24 готовий PDF із QR-кодом в 1 клік? Генератор чернеток .eml у Fakturnik.",
        ["wysłanie faktury mailem KSeF", "szkic eml PDF faktura", "PDF z QR mailem"],
        ["відправка фактури поштою KSeF", "чернетка eml PDF"],
        "Przycisk 'Wyślij e-mail' w edytorze Fakturnik automatycznie generuje 1-stronicowy PDF faktury z kodem QR, tworzy gotową wiadomość .eml po polsku (z adresem nabywcy, tematem i podsumowaniem kwoty) i otwiera ją w Twoim programie pocztowym (np. Outlook).",
        "Кнопка «Надіслати e-mail» у редакторі Fakturnik генерує PDF із QR-кодом, формує готовий лист .eml польською мовою (із сумою, номером і адресою клієнта) та відкриває його у вашому поштовому клієнті (наприклад, Outlook).",
        [
            ("Profesjonalna komunikacja z kontrahentem", """
<p>Nie musisz ręcznie eksportować PDF-a na Pulpit ani załączać go w przeglądarce — cały załącznik i treść przygotowują się jednym kliknięciem.</p>"""),
        ],
        [
            ("Жодного ручного збереження PDF на Робочий стіл", """
<p>Лист із вкладеним PDF відкривається миттєво — залишається лише натиснути «Надіслати» в Outlook або іншому клієнті.</p>"""),
        ],
        [("W jakim języku generowana jest treść wiadomości e-mail?", "Domyślnie treść e-maila dla kontrahenta powstaje w języku polskim, gotowa do wysłania polskiej firmie lub księgowej."),],
        [("Якою мовою створюється текст листа клієнту?", "За замовчуванням польською мовою — готово для польських контрагентів і бухгалтерів."),],
    ),
    _art(
        "przechowywanie-certyfikatu-p12-windows-dpapi",
        "praktyka-ksef-i-prawo",
        "Jak działa szyfrowanie Windows DPAPI dla certyfikatów KSeF i kluczy API?",
        "Як працює шифрування Windows DPAPI для сертифікатів KSeF і API-ключів?",
        "Dlaczego Fakturnik używa natywnego Windows DPAPI (CryptProtectData) zamiast zwykłego pliku konfiguracyjnego? Przegląd bezpieczeństwa kryptograficznego.",
        "Чому Fakturnik використовує нативний Windows DPAPI (CryptProtectData) замість звичайних конфігів? Огляд криптографічного захисту.",
        ["Windows DPAPI CryptProtectData", "bezpieczeństwo klucza KSeF p12"],
        ["Windows DPAPI захист", "безпека сертифіката p12"],
        "Windows Data Protection API (DPAPI) szyfruje wrażliwe dane (certyfikaty .p12, hasła, tokeny sesyjne i klucze API Fakturownia/inFakt) kluczami pochodnymi od poświadczeń zalogowanego użytkownika Windows oraz modułu sprzętowego urządzenia.",
        "Windows DPAPI шифрує чутливі дані (файли .p12, паролі, токени сесій та API-ключі) ключами, прив’язаними до поточного користувача Windows і конкретного ПК.",
        [
            ("Zero haseł w plikach tekstowych", """
<p>Nawet jeśli ktoś skopiuje plik <code>database.sqlite</code> na inny komputer, nie odszyfruje zapisanych w nim certyfikatów ani kluczy API.</p>"""),
        ],
        [
            ("Жодних відкритих паролів на диску", """
<p>Навіть якщо хтось скопіює файл <code>database.sqlite</code> на інший комп’ютер, розшифрувати сертифікати чи API-ключі неможливо.</p>"""),
        ],
        [("Czy muszę wpisywać hasło do bazy przy każdym uruchomieniu programu?", "Nie — odblokowanie przez Windows DPAPI odbywa się automatycznie w ramach Twojej zalogowanej sesji Windows."),],
        [("Чи треба щоразу вводити майстер-пароль при запуску?", "Ні, Windows DPAPI автоматично розшифровує ключі всередині вашої захищеної сесії Windows."),],
    ),
    _art(
        "anulowanie-faktury-w-ksef-czy-mozliwe",
        "praktyka-ksef-i-prawo",
        "Czy można anulować lub usunąć wysłaną fakturę w KSeF? (Korekta do zera)",
        "Чи можна скасувати або видалити відправлену фактуру в KSeF? (Коректа до нуля)",
        "Wysłana faktura w KSeF nie może zostać skasowana ani edytowana. Zobacz, jak prawidłowo wyzerować błędnie wystawiony dokument przez korektę KOR.",
        "Відправлену в KSeF фактуру не можна видалити чи відредагувати. Як правильно обнулити помилковий документ через коректу KOR.",
        ["anulowanie faktury KSeF", "jak usunąć fakturę z KSeF", "korekta do zera FA(3)"],
        ["скасування фактури KSeF", "як видалити фактуру в KSeF", "коректа до нуля"],
        "W KSeF nie istnieje funkcja 'usuń' ani 'anuluj' dla dokumentu, któremu nadano Numer KSeF. Jedynym prawnym sposobem wycofania omyłkowo wystawionej faktury jest wystawienie faktury korygującej (KOR) zerującej pozycje do 0,00 PLN.",
        "У KSeF не існує кнопки «видалити» або «скасувати» для документа з номером KSeF. Єдиний законний спосіб — виставити коригуючу фактуру (KOR), яка обнуляє позиції до 0,00 PLN.",
        [
            ("Korekta zerująca w Fakturnik", """
<p>Otwórz wysłaną fakturę, wybierz <strong>Wystaw korektę (KOR)</strong>, ustaw ilość po korekcie na <code>0</code> i podaj przyczynę (np. „Błędnie wystawiona faktura / rezygnacja”) — program wygeneruje pełny XML z parą <code>StanPrzed=1</code> i pozycją zerującą.</p>"""),
        ],
        [
            ("Швидке обнулення через KOR у Fakturnik", """
<p>Відкрийте фактуру, натисніть <strong>Створити коректу (KOR)</strong>, виставте кількість після корекції на <code>0</code> і вкажіть причину — програма сформує валідний XML зі <code>StanPrzed=1</code>.</p>"""),
        ],
        [("Czy niezapłacony szkic przed wysyłką można usunąć?", "Tak, szkice lokalne przed nadaniem Numeru KSeF możesz dowolnie edytować i usuwać."),],
        [("Чи можна видалити локальну чернетку до відправки в KSeF?", "Так, до отримання номера KSeF чернетки вільно редагуються й видаляються."),],
    ),
    _art(
        "ksef-2-0-vs-1-0-co-sie-zmienilo",
        "praktyka-ksef-i-prawo",
        "KSeF 2.0 vs KSeF 1.0 — najważniejsze zmiany techniczne i biznesowe",
        "KSeF 2.0 проти KSeF 1.0 — головні технічні та бізнесові зміни",
        "Co różni nową architekturę KSeF 2.0 (schemat FA(3) 1-0E, tryb offline24, certyfikaty Typ 1/2, kody QR KOD I/II) od starego KSeF 1.0?",
        "Чим нова архітектура KSeF 2.0 (схема FA(3) 1-0E, offline24, сертифікати Тип 1/2, QR-коди KOD I/II) відрізняється від старого KSeF 1.0?",
        ["KSeF 2.0 vs KSeF 1.0", "zmiany KSeF 2.0", "FA(3) zamiast FA(2)"],
        ["KSeF 2.0 vs KSeF 1.0", "зміни KSeF 2026"],
        "KSeF 2.0 wprowadza obowiązującą strukturę FA(3) 1-0E zamiast FA(2), ustandaryzowany tryb offline24 (1 dzień roboczy na dosłanie), dedykowane certyfikaty KSeF Typ 1 (API) i Typ 2 (offline QR) oraz obowiązkowe kody QR KOD I i KOD II na wizualizacjach.",
        "KSeF 2.0 приносить обов’язкову схему FA(3) 1-0E замість FA(2), режим offline24 (1 робочий день на досилання), сертифікати Тип 1 (API) і Тип 2 (офлайн QR) та обов’язкові QR-коди KOD I/II.",
        [
            ("Pełna gotowość Fakturnik na KSeF 2.0", """
<p><strong>Fakturnik</strong> został zaprojektowany od podstaw pod API <code>/v2</code> i schemat <code>FA(3) 1-0E</code> — nie jest starą nakładką na KSeF 1.0.</p>"""),
        ],
        [
            ("Fakturnik створений одразу під KSeF 2.0", """
<p><strong>Fakturnik</strong> із першого дня проєктувався під нове API <code>/v2</code> та схему <code>FA(3) 1-0E</code>.</p>"""),
        ],
        [("Czy stare faktury FA(2) trzeba konwertować do FA(3)?", "Nie, stare dokumenty pozostają w archiwum jako FA(2), a nowe i nowe korekty wystawia się już w FA(3)."),],
        [("Чи треба конвертувати старі фактури FA(2) у FA(3)?", "Ні, старі документи лишаються як FA(2), а всі нові документи та коректи виставляються вже у FA(3)."),],
    ),
]
