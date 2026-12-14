# 06. Projekto neatitikimai (auditas pagal MagicDraw modelį)

**Šaltinis:** MagicDraw modelis `projektavimo_taisykles/Autoservisų sistema_Patikrinimui.mdzip` (komandos eksportas
2026-12-13), analizuotas tiesiogiai iš modelio XML: panaudojimo atvejai, sekų diagramų žinutės ir fragmentai, analizės
klasių diagramos, duomenų srautai, esybės, SQL schema, navigavimo planas, sistemos architektūra. Palyginta su ankstesne
modelio versija (2026-12-12): ką komanda jau pataisė, pažymėta **✅ ištaisyta**.

## Kaip skaityti

Kiekvienas punktas turi:
- **Kas negerai** – paprastais žodžiais;
- **Kur** – kurioje diagramoje;
- **Kaip pataisyti diagramą** – ką konkrečiai pakeisti MagicDraw'e;
- **Kaip elgtis kode** – ką daryti programuojant (kol diagrama nepataisyta arba pagal komandos sprendimą).

Svarba: 🔴 keičia sistemos elgseną arba duomenis · 🟠 diagramos viena kitai prieštarauja · 🟡 kosmetika.

Kode, kur elgiamasi pagal punktą, paliekamas komentaras `# TODO(projektas): Pn` arba nuoroda `(06_… Pn)`.

**Sekų diagramų šaltinis** – paketas „3 Panaudojimo atvejai“. Paketo „5 Analizės klasių diagramos“ sekų diagramų kopijos
pasenusios (P61) – jomis nesiremti.

## Suvestinė (kas liko taisyti diagramose)

| Atsakingas | 🔴 | 🟠 | 🟡 | Liko | Ištaisyta 2026-12-13 |
|---|:-:|:-:|:-:|---|---|
| [Martynas Matutis](#martynas-matutis) | 1 | 4 | 4 | P47, P46, P49, P32, P19, P69, P48, P1, P44 | P2, P3, P6, P18, P23, P24, P35, P50 |
| [Kristupas Paulauskas](#kristupas-paulauskas) | 0 | 1 | 3 | P70, P15, P72, P73 | P4, P14, P28, P33, P34, P53 |
| [Lukas Dargevičius](#lukas-dargevičius) | 0 | 1 | 4 | P55, P27, P64, P65, P66 | P10, P26, P31, P37, P54, P56 |
| [Viltė Gluoksnytė](#viltė-gluoksnytė) | 0 | 0 | 1 | P75 | P7, P20, P38, P58 |
| [Gustas Šadbaras](#gustas-šadbaras) | 0 | 1 | 0 | P70 (su Kristupu) | P16, P25, P29, P60 |
| [Bendri](#bendri-visi-arba-keli-nariai) | 0 | 2 | 6 | P61, P9, P39, P44, P62, P67, P68, P21/P22 | P5, P8, P11, P12, P13, P17, P40, P63, P45 |

Atšaukti (❎) punktai – [skyriaus pabaigoje](#atšaukti-punktai).

---

## Martynas Matutis

Atsakomybė: PA „Registruotis“, „Peržiūrėti sąskaitą“, „Sukurti sąskaitą“, „Redaguoti sąskaitą“,
„Peržiūrėti dalies likutį“, „Prognozuoti dalies poreikį“; esybės Klientas, Sąskaita, Dalies prognozė.

### P47 🔴 „Sukurti sąskaitą“: `alt` fragmentas vis dar sugadintas
- **Kas negerai:** pridėta „Patikrinti sąskaitos duomenis“, bet:
  - žinutė prieš ją – **be pavadinimo** („&lt;Message&gt;“; buvo „Patvirtinti sąskaitos duomenis“);
  - šaka *[Duomenys neteisingi]* **tuščia**;
  - „Sukurti sąskaita“ ir „Pateikti klaidos pranešimą“ – **už** `alt` ribų, po jo (pagal diagramą sąskaita sukuriama ir
    klaida rodoma visada);
  - šakoje *[Duomenys teisingi]* tik pranešimas (su klaida „su sukurtą“), o pačio sukūrimo nėra.
- **Kur:** sekų diagrama „Sukurti sąskaitą“.
- **Kaip pataisyti diagramą:** žinutę pavadinti „Patvirtinti sąskaitos duomenis“; į *[Duomenys teisingi]* perkelti
  „Sukurti sąskaitą“ (prieš pranešimą), pranešimą pataisyti į „…apie sėkmingai sukurtą sąskaitą“; į *[Duomenys neteisingi]*
  perkelti „Pateikti klaidos pranešimą“. Žinutes reikia „įmesti“ į operandus (paveikslėlyje gali atrodyti gerai).
- **Kaip elgtis kode:** sukurti tik po sėkmingos patikros. **Būsena:** įgyvendinta kode.

### P46 🟠 „Registruotis“: po registracijos – pagrindinis langas ar prisijungimas?
- **Kas negerai:** komanda nusprendė (2026-12-13): po registracijos grįžtama į **Prisijungimo langą**, prisijungus –
  Pagrindinis langas (kaip navigavimo plane: Registracijos langas — Prisijungimo langas). Bet sekų diagramoje šakoje
  *[duomenys teisingi…]* pridėta „Pateikti **pagrindinį** langą“, o analizės diagramoje – *Registracijos valdiklis →
  Pagrindinis langas*.
- **Kur:** sekų diagrama „Registruotis“, analizės diagrama „Registruotis“.
- **Kaip pataisyti diagramą:** „Pateikti pagrindinį langą“ → „Pateikti prisijungimo langą“; analizės diagramoje
  Pagrindinis langas → Prisijungimo langas.
- **Kaip elgtis kode:** naudotojas neprijungiamas, rodomas pranešimas ir Prisijungimo langas. **Būsena:** įgyvendinta kode.

### P49 🟠 „Redaguoti sąskaitą“: viena žinutė liko ne vietoje
- **Kas negerai:** sargai sukeisti teisingai (P3), pridėti „Patikrinti duomenis“ ir Stripe (P23), bet žinutė
  „Pateikti pakeistus duomenis“ liko **pačiame diagramos gale, už `alt`**.
- **Kaip pataisyti diagramą:** perkelti į šaką *[Sąskaita neapmokėta]* – tarp „Pateikti sąskaitos redagavimo formą“ ir
  „Patikrinti duomenis“. Pataisyti rašybą „Pasirinti sąskaitą“ → „Pasirinkti sąskaitą“.
- **Kaip elgtis kode:** forma → pakeisti duomenys → patikra → [teisingi] išsaugoti / [neteisingi] klaida. **Būsena:** įgyvendinta.

### P69 🟡 „Redaguoti sąskaitą“: Stripe atnaujinimas niekada neįvyksta (naujas)
- **Kas negerai:** po P17 sprendimo Stripe ID saugomas tik **Mokėjime** (`Mokejimas.stripeId`), o Mokėjimas sukuriamas tik
  **po sėkmingo** apmokėjimo. Apmokėtos sąskaitos redaguoti negalima, todėl `opt` *[Sąskaitai jau sukurtas Stripe mokėjimas]*
  niekada nebūna teisingas – Stripe dalis „Redaguoti sąskaitą“ PA praktiškai nevykdoma.
- **Kaip pataisyti diagramą (pasirinkti):** (a) pašalinti Stripe iš „Redaguoti sąskaitą“ (PA ryšys, analizės „Stripe sąsaja“,
  DSD srautas, sekų `opt`); arba (b) grąžinti į Sąskaitą `stripeMokejimoId` (PaymentIntent ID, sukuriamas pradėjus mokėti).
- **Kaip elgtis kode:** `stripe_client.atnaujinti_saskaita` paliktas – kviečiamas, bet be Stripe ID nieko nedaro.

### P32 🟠 „Sukurti sąskaitą“: analizės ir DSD diagramose nėra Užsakymo (liko)
- **Kas negerai:** sistema pateikia užsakymų sąrašą ir formą su užsakymo duomenimis, bet analizės diagramoje Sąskaitos
  valdiklis jungiasi tik su Sąskaita, o DSD „Sąskaitos sukūrimas“ (Vadybininko posistemė) neskaito Užsakymo.
- **Kaip pataisyti diagramą:** analizės diagramoje prie Sąskaitos valdiklio pridėti esybę Uzsakymas; DSD – srautą
  *Uzsakymas → Sąskaitos sukūrimas: „Užsakymo duomenys“*.
- **Kaip elgtis kode:** valdiklis skaito užsakymus be sąskaitos; sumos – iš užsakymo. **Būsena:** įgyvendinta kode.

### P19 🟠 „Prognozuoti dalies poreikį“: ką gauna Vadybininkas? (liko)
- **Kas negerai:** PA ir analizės diagramose Vadybininkas susietas (per Dalių sąrašo langą), bet DSD
  („Automatinių funkcijų ir kliento posistemė“) nėra jokio srauto Vadybininkui, sekų diagramoje – tik Laikmatis.
- **Kaip pataisyti diagramą:** DSD pridėti srautą *Dalies poreikio prognozavimas → Vadybininkas: „Prognozės ir pranešimai“*.
- **Kaip elgtis kode:** prognozuoja tik Laikmatis (kas valandą); vadybininkas Dalių sąrašo lange mato pranešimą, Dalies
  peržiūros lange – prognozės detales; rankinio paleidimo nėra.

### P48 🟡 Tuščia diagrama „Sukurti sąskaitą1“ (liko)
- **Kaip pataisyti diagramą:** ištrinti (paketas „3 Panaudojimo atvejai / … / Vadybininko posistemė“).

### P1 🟡 „Registruotis“: aktoriai nesutampa (liko tik ši dalis)
- **Kas negerai:** tipo pasirinkimas pašalintas ✅, bet PA diagramoje „Registruotis“ – *Vizitų naudotojas*, sekų diagramoje –
  *IS naudotojas*. Registruojasi dar neprisijungęs asmuo, kuris tampa Klientu.
- **Kaip pataisyti diagramą:** abiejose diagramose naudoti tą patį aktorių (pvz. Klientas arba „IS naudotojas“).
- **Kaip elgtis kode:** registracija – tik klientams. **Būsena:** įgyvendinta.

### P44 🟡 Rašybos klaidos Martyno diagramose (liko)
- „Gražinti“ → „Grąžinti“ („Peržiūrėti sąskaitą“, „Peržiūrėti dalies likutį“); „pranęšimą“ → „pranešimą“
  („Peržiūrėti dalies likutį“); „Pasirinti“ (P49); „su sukurtą“ (P47).

### ✅ Ištaisyta diagramose
| # | Kas pataisyta |
|---|---|
| P1 (dalis) | Sekų diagramoje nebėra paskyros tipo pasirinkimo – registruojasi tik klientai |
| P24 | „Išsaugoti duomenis“ – sėkmės šakoje |
| P2 | „Peržiūrėti sąskaitą“ gyvavimo linija – Vizitų naudotojas |
| P3, P23 | „Redaguoti sąskaitą“ – sargai teisingi, yra Stripe gyvavimo linija ir „Atnaujinti mokėjimo duomenis“ |
| P6 | „Prognozuoti dalies poreikį“ – fragmentai teisingi; Laikmatis – **kas valandą** (ir funkcijų hierarchijoje) |
| P35 | Asmeninės DSD pašalintos; posistemės DSD rašo į Dalis ir DaliesPrognoze |
| P18 | `DaliesPrognoze.pakankaDuomenu : Boolean` |
| P50 | Klientas nebeturi `vardas` |

---

## Kristupas Paulauskas

Atsakomybė: PA „Prisijungti“, „Sukurti užsakymą“, „Priskirti meistrą užsakymui“, „Sukurti / Redaguoti / Peržiūrėti
darbuotoją“; esybės Naudotojas, Meistras.

### P70 🟠 Dalies likučio mažinimas užsakyme nesuprojektuotas (naujas; Kristupas + Gustas)
- **Kas negerai:** kode pridedant dalį prie užsakymo (kuriant – „Sukurti užsakymą“, redaguojant – „Redaguoti užsakymą“)
  **mažinamas `Dalis.likutis`**, o trūkstant likučio užsakymas nesukuriamas / dalis nepridedama. Projekte to nėra:
  DSD „Užsakymo sukūrimas“ ir „Užsakymo redagavimas“ į Dalis **nerašo**, sekų diagramose likučio patikros nėra, o
  užsakymo būsena `laukiaDaliu` rodo, kad užsakymas gali būti sukurtas ir **be** dalių sandėlyje.
- **Kaip pataisyti diagramą (komandai nuspręsti):** (a) jei likutis turi mažėti – DSD pridėti srautą
  *Užsakymo sukūrimas / redagavimas → Dalis: „Sunaudotas kiekis“*, sekų diagramose – `alt` [likučio pakanka] / [nepakanka →
  būsena „laukia dalių“]; (b) jei ne – kode likučio nemažinti (likutį keičia tik „Redaguoti dalies likutį“).
- **Kaip elgtis kode:** iki sprendimo – `# TODO(projektas): P70` (`apps/orders/views.py::add_part_to_order`).

### P15 🟡 `Meistras.idarbinimoData` be CHECK (liko)
- **Kas negerai:** DDL meistrui tikrina kvalifikaciją, stažą ir kt., bet ne `idarbinimoData` (vadybininkui – tikrina).
- **Kaip pataisyti diagramą:** SQL diagramoje pridėti CHECK `typeSelector <> 'Meistras' or idarbinimoData is not null`.
- **Kaip elgtis kode:** laikoma privaloma (forma).

### P72 🟡 DSD „Užsakymo sukūrimas“ nebeskaito jokių esybių (naujas)
- **Kas negerai:** Vadybininko posistemės DSD pašalinti srautai iš Automobilis, Paslauga, Dalis, bet nepridėtas Vizitas –
  procesas gauna tik „Užsakymo duomenis“ iš Vadybininko. Sekų ir analizės diagramose naudojami Vizitas, Paslauga, Dalis.
- **Kaip pataisyti diagramą:** srautai *Vizitas → „Vizito duomenys“*, *Paslauga → „Paslaugų duomenys“*,
  *Dalis → „Dalių duomenys“* į „Užsakymo sukūrimas“.

### P73 🟡 DSD „Prisijungimas“: srauto kryptis (naujas)
- **Kas negerai:** *Prisijungimas ⇒ Naudotojas: „Prisijungimo duomenys“* – prisijungimas į Naudotoją **rašo**, nors turėtų
  **skaityti**; dingo srautas IS naudotojui („Prisijungimo rezultatas“).
- **Kaip pataisyti diagramą:** *Naudotojas ⇒ Prisijungimas: „Naudotojo duomenys“*; *Prisijungimas ⇒ IS naudotojas:
  „Prisijungimo rezultatas“*.

### ✅ Ištaisyta diagramose
| # | Kas pataisyta |
|---|---|
| P4 | „Sukurti užsakymą“: renkamasi **vizitas**; analizės diagramoje – Vizitas |
| P33 | Analizės diagramoje prie Užsakymų valdiklio – Dalis ir Vizitas |
| P34 | Darbuotojo kūrimas / redagavimas – be pareigų pasirinkimo; analizės diagramose Naudotojas, Vadybininkas, Meistras |
| P28 | „Peržiūrėti darbuotoją“ – žinutės pervadintos |
| P14 | Naudotojas – tik `typeSelector` (be `role`) |
| P53 | Pakete „3“ – viena detali „Priskirti meistrą“ versija (pakete „5“ – sena kopija, P61) |

---

## Lukas Dargevičius

Atsakomybė: PA „Redaguoti paskyrą“, „Šalinti paskyrą“, „Sukurti / Peržiūrėti / Redaguoti vizitą“, „Apmokėti sąskaitą“;
esybės Vadybininkas, Vizitas, Mokėjimas.

### P55 🟠 „Sukurti vizitą“: nėra Automobilio (liko)
- **Kas negerai:** vizitas privalomai susietas su automobiliu, bet analizės diagramoje Vizitų valdiklis nesusietas su
  Automobilis, o DSD „Vizito sukūrimas“ neskaito Automobilio.
- **Kaip pataisyti diagramą:** pridėti esybę Automobilis (analizės) ir srautą *Automobilis → Vizito sukūrimas* (DSD).

### P27 🟡 „Sukurti / Redaguoti vizitą“: nėra šakos neteisingiems duomenims (liko)
- **Kas negerai:** `alt` turi tik [Laikas laisvas] / [Laikas užimtas]; „Sukurti vizitą“ patikra vis dar pavadinta
  „Peržiūrėti įvestus duomenis“ (redagavime jau „Patikrinti naujus vizito duomenis“).
- **Kaip pataisyti diagramą:** pridėti šaką [Duomenys neteisingi] → „Pateikti klaidos pranešimą“; pervadinti patikrą.
- **Kaip elgtis kode:** neteisingi duomenys – klaidos pranešimas. **Būsena:** įgyvendinta.

### P64 🟡 „Šalinti paskyrą“: kai su paskyra susiję užsakymai / sąskaitos (naujas)
- **Kas negerai:** kode paskyros, su kuria susiję užsakymai ar sąskaitos, pašalinti negalima (jie turi išlikti) – rodoma
  klaida. Sekų diagramoje tokios šakos nėra.
- **Kaip pataisyti diagramą:** šakoje [Slaptažodis teisingas] pridėti `alt` [yra susijusių užsakymų / sąskaitų] →
  „Pateikti pranešimą, kad paskyros pašalinti negalima“.
- **Kaip elgtis kode:** kaip dabar (`apps/accounts/views.py::profile_delete`).

### P65 🟡 Kas yra „laikas užimtas“? (naujas, prielaida)
- **Kas negerai:** sekų diagramose [Laikas laisvas] / [Laikas užimtas], bet niekur neapibrėžta, kada laikas užimtas.
- **Kode (PRIELAIDA):** užimtas, jei tą pačią datą ir laiką jau yra kitas neatšauktas vizitas (`VizitasForm.laikas_laisvas`).
- **Kaip pataisyti diagramą:** aprašyti taisyklę PA aprašyme arba sekų diagramos komentare.

### P66 🟡 Kas keičia vizito būseną? (naujas)
- **Kas negerai:** esybėje `VizitoBusena`: suplanuotas, patvirtintas, atliktas, atsauktas. Kode (komandos sprendimas)
  klientas redaguodamas gali pakeisti būseną tik į „atsauktas“; kaip ir kas nustato „patvirtintas“ / „atliktas“ –
  nė vienoje diagramoje nėra.
- **Kaip pataisyti diagramą:** „Redaguoti vizitą“ sekų diagramoje pridėti `opt` [klientas atšaukia vizitą]; nuspręsti, kas
  keičia kitas būsenas (pvz. vadybininkas redaguodamas arba automatiškai sukūrus užsakymą).

### ✅ Ištaisyta diagramose
| # | Kas pataisyta |
|---|---|
| P54 | `Vizitas.laikas : Time` |
| P10 | Pašalintas ryšys Klientas — Vizitas |
| P26 | „Apmokėti sąskaitą“: „nustatyti apmokėjimo datą“, „Sukurti mokėjimo įrašą“ |
| P31 | Analizės diagramoje „Apmokėti sąskaitą“ – Stripe sąsaja ir Stripe |
| P37 | Asmeninė DSD pašalinta; posistemės DSD rašo į Mokejimas |
| P56 | Naudotojo žinutės – `synchCall` |

---

## Viltė Gluoksnytė

Atsakomybė: PA „Peržiūrėti automobilį“, „Sukurti automobilį“, „Įvesti dalį“, „Redaguoti dalies likutį“;
funkcija „El. laiškų siuntimas kliento informavimui“; esybės Automobilis, Dalis.

### P75 🟡 „Sukurti automobilį“: smulkmenos naujoje versijoje (naujas)
- **Kas negerai:**
  - šakoje [Automobilio VIN neteisingas] „Pateikti klaidos pranešimą“ nubraižyta **du kartus**;
  - `opt` [Automobilį įveda vadybininkas] šakoje *[Įvestas klientas yra sistemoje]* – „Išsaugoti klientą“, nors klientas
    jau yra – turėtų būti „Priskirti klientą automobiliui“;
  - naudotojas įveda tik VIN, bet valstybinio numerio VIN sistema negrąžina (kode jis įvedamas formoje).
- **Kaip pataisyti diagramą:** ištrinti pasikartojantį pranešimą; pervadinti žinutę; prie „Įvesti automobilio VIN“
  pridėti valstybinį Nr. (pvz. „Įvesti automobilio VIN ir valstybinį Nr.“).

### ✅ Ištaisyta diagramose
| # | Kas pataisyta |
|---|---|
| P7, P38 | DSD – naudotojas pateikia VIN, duomenis grąžina VIN išorinė sistema (asmeninė DSD pašalinta) |
| P20 | `opt` [Automobilį įveda vadybininkas] – kliento įvedimas ir patikra |
| P58 | `pagaminimoMetai : Integer`, `katalogoNr : String` |

---

## Gustas Šadbaras

Atsakomybė: PA „Sukurti / Redaguoti / Peržiūrėti paslaugą“, „Peržiūrėti užsakymą“, „Redaguoti užsakymą“;
funkcija „Automobilio VIN patikrinimas išorinėje sistemoje“; esybės Paslauga, Užsakymas.

Liko: **P70** (dalies likučio mažinimas redaguojant užsakymą – kartu su Kristupu, žr. aukščiau).

**Svarbu programuojant (nauja eiga):** „Redaguoti užsakymą“ – išsaugojus, `opt` *[būsena pakeista į „atliktas“]* →
„Išsiųsti el. laišką klientui“. Laiškas siunčiamas **tik** tada, kai būsena pasikeičia į „atliktas“ (ne po kiekvieno redagavimo).

### ✅ Ištaisyta diagramose
| # | Kas pataisyta |
|---|---|
| P25 | Laiškas siunčiamas **po** išsaugojimo, tik pakeitus būseną į „atliktas“ |
| P29 | „Sukurti paslaugą“ – „Patikrinti įvestus duomenis“ |
| P16 | DDL: `pavadinimas`, `kaina`, `trukmeValandomis` – NOT NULL |
| P60 | „Paslaugos kūrimo / redagavimo / sąrašo langas“, „Užsakymo redagavimo langas“, „Paslaugos valdiklis“ |

---

## Bendri (visi arba keli nariai)

### P61 🟠 Sekų diagramų kopijos pakete „5“ pasenusios (pablogėjo)
- **Kas negerai:** visos sekų diagramos yra ir pakete „3 Panaudojimo atvejai“, ir pakete „5 Analizės klasių diagramos“.
  Komanda taisė paketo „3“ diagramas, todėl **17 kopijų pakete „5“ dabar skiriasi** (pvz. „Registruotis“ ten vis dar su
  paskyros tipo pasirinkimu): Registruotis, Redaguoti paskyrą, Sukurti / Peržiūrėti / Redaguoti vizitą, Sukurti automobilį,
  Sukurti užsakymą, Sukurti paslaugą, Sukurti / Redaguoti darbuotoją, Priskirti meistrą užsakymui, Sukurti sąskaitą,
  Redaguoti sąskaitą, Redaguoti užsakymą, Apmokėti sąskaitą, Prognozuoti dalies poreikį.
- **Kaip pataisyti diagramą:** ištrinti sekų diagramas iš paketo „5 Analizės klasių diagramos“ (palikti tik analizės diagramas).
- **Kaip elgtis kode:** remtis paketu „3“.

### P9 🟠 Likę šabloniniai elementai (liko)
- **Kas negerai:** analizės diagrama **„PA Prisijungti“** (paketas „Informacinė sistema "A"/Posistemė A“) ir
  **„Sistemos architektūra“** (paketai „Posistemė A/B/C“, klasės „Administravimo langas“, „Valdiklis“…) – kurso šablono likučiai.
- **Kaip pataisyti diagramą:** ištrinti „PA Prisijungti“ ir paketą „Informacinė sistema "A"“; „Sistemos architektūrą“
  perdaryti: 4 posistemės, jų langai ir valdikliai, esybių paketas, išorinės sistemos (VIN, Stripe, El. paštas, Laikmatis).
- **Kaip elgtis kode:** architektūra kode – Django programėlės `accounts`, `vehicles`, `services`, `orders`, `inventory`, `billing`, `main`.

### P67 🟡 Modelyje dvi DB schemos (naujas)
- **Kas negerai:** pakete „7 Duomenų bazės schema“ yra aktuali schema **`EsybiuKlases`** (iš jos – `DB/script.ddl`) ir sena
  **`DB/2 Esybių klasės`** (su būsenų „lookup“ lentelėmis).
- **Kaip pataisyti diagramą:** seną schemą ištrinti.

### P68 🟡 Funkcijų hierarchijoje atsirado operacijos (naujas)
- **Kas negerai:** funkcijų klasėse atsirado operacijos „Pasirinti sąskaitą“, „Patvirtinti sąskaitos duomenis“,
  „Inicijuoti dalių poreikio prognozavimą (kas valandą)“ – tai sekų diagramų žinutės, pririštos prie funkcijų klasių.
- **Kaip pataisyti diagramą:** pašalinti operacijas iš funkcijų hierarchijos (žinutės sekų diagramose lieka).

### P39 🟡 Laiško klientui funkcija be DSD proceso (liko)
- **Kas negerai:** funkcijų hierarchijoje „El. laiškų siuntimas kliento informavimui“ (Viltė) – grupėje „Naudotojų dalies
  valdymas“, bet DSD tokio proceso nėra: laišką siunčia „Užsakymo redagavimas“ (Gustas).
- **Kaip pataisyti diagramą:** funkciją perkelti į „Darbų dalies valdymas“ po „Užsakymo redagavimas“ arba DSD pridėti procesą.
- **Kaip elgtis kode:** laiškas – „Redaguoti užsakymą“ dalis (`apps/orders/notifications.py::informuoti_klienta`).

### P21, P22 🟡 Funkcijos be atskiro PA, skirtingi pavadinimai (informacija)
- „Automobilio VIN patikrinimas išorinėje sistemoje“ (Gustas) – „Sukurti automobilį“ (Viltė) dalis; „El. laiškų siuntimas
  kliento informavimui“ (Viltė) – „Redaguoti užsakymą“ (Gustas) dalis.
- Laikoma tuo pačiu: „Automatinis mechaniko priskyrimas užsakymui“ ↔ „Priskirti meistrą užsakymui“; „Dalies įvedimas į dalių
  likučių sąrašą“ ↔ „Įvesti dalį“; „Dalies likučių peržiūra“ ↔ „Peržiūrėti dalies likutį“; „Registracija“ ↔ „Registruotis“.

### P44 🟡 Rašybos klaidos (liko)
- Langai: „Nadotojo peržiūros langas“, „Automobilų sąrašo langas“ (navigavimo plane ir analizės diagramose).
- Sekų diagramos: „prisijungimmo“ (Prisijungti), „naudotoja“, „pranešima“ (Šalinti paskyrą), Martyno – žr. aukščiau.

### P45 ✅ Perėjimai, kurių nebuvo navigavimo plane (ištaisyta 2026-12-14)
- Užsakymo peržiūros langas → Sąskaitos kūrimo langas pridėtas į navigavimo planą.
- Kiti (Automobilio peržiūros → Vizito sukūrimo; Vizito peržiūros → Užsakymo kūrimo / Automobilio peržiūros; Užsakymo
  peržiūros → Sąskaitos peržiūros / Vizito peržiūros) išimti iš kodo.
- **Kaip elgtis kode:** perėjimų, kurių plane nėra, nedaryti.

### P62 🟡 Funkcijų hierarchijoje maišoma notacija (liko)
- Dalis ryšių – kompozicija (◆), dalis – paprasta asociacija. Visur naudoti tą patį ryšio tipą.

### ✅ Ištaisyta diagramose
| # | Kas pataisyta |
|---|---|
| P5 | Esybė `UzsakymoDalis` (`kiekis`), ryšiai „naudoja“ (Uzsakymas) ir „yra“ (Dalis) |
| P8 | Pinigai – `Real` (DDL `numeric(10,2)`), Stripe ID – `String` |
| P11 | Enumeracijos `VizitoBusena`, `UzsakymoBusena`, `SaskaitosBusena` (DDL – CHECK) |
| P12 | Ryšiai pervadinti pagal prasmę (iveda, registruoja, sukuria, kuria, inventorizuoja, prideda, israso, redaguoja…), kardinalumai `0..1`, kur įrašą gali sukurti ne vadybininkas |
| P13 | DDL – galiojantis SQL (schema `EsybiuKlases`, FK su tipais ir unikaliais vardais) |
| P17 | Stripe ID saugomas tik `Mokejimas.stripeId` (bet žr. P69) |
| P40 | Viena lentelė Naudotojas – DSD saugykla Naudotojas apima Klientą, Vadybininką, Meistrą |
| P63 | PNG eksportai pašalinti; šaltinis – `.mdzip` modelis |

---

## Atšaukti punktai

| # | Buvo teigta | Iš tikrųjų |
|---|---|---|
| ❎ P30 | Trūksta 9 analizės klasių diagramų | Modelyje analizės diagramos yra **visiems 27 PA**; jos tiesiog nebuvo eksportuotos į PNG. |
| ❎ P36 | „Prognozuojamas kiekis“ rašomas į Užsakymą | Srautas eina **į Dalis**; iš Užsakymo tik skaitoma „Užsakymų istorija“. |
| ❎ P43 | Vizito redagavimo langas gali būti nepasiekiamas | Navigavimo plane Vizito peržiūros ir Vizito redagavimo langai sujungti. |
| ❎ P9 (sena) | „Prisijungti“ analizės diagramoje neteisingos esybės | Tai buvo šabloninė „PA Prisijungti“ diagrama (P9). |
| ❎ P41 | Vizito sukūrimas neskaito Automobilio | Sujungta su P55. |
| ❎ P42 | Sąskaitos kūrimas – nėra užsakymų pasirinkimo navigacijoje | Sujungta su P32 ir P45. |
