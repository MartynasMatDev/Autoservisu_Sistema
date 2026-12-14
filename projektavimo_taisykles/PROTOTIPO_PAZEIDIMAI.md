# Kodo nukrypimai nuo projekto (pagal atsakingus narius)

Tikrinta: 2026-12-13, lyginant kodą (`master`) su MagicDraw modeliu `Autoservisų sistema_Patikrinimui.mdzip` ir `01`–`06`
taisyklių failais. Čia – **kodo** problemos (ką taisyti programuojant). Pačių diagramų problemos – `06_projekto_priestaravimai.md`.

Svarba: 🔴 pažeidžia teises arba privalomą PA eigą / duomenų modelį · 🟠 trūksta suprojektuoto elemento arba pridėta
nesuprojektuota funkcija · 🟡 smulkmena. Būsena: ✅ ištaisyta · ⏳ liko.

Tikrinimo metu: 177 testai praeina, `ruff` ir `ty` klaidų nerado.

## Suvestinė

| Atsakingas | Liko 🔴 | Liko 🟠 | Liko 🟡 | Ištaisyta |
|---|:-:|:-:|:-:|:-:|
| [Martynas Matutis](#martynas-matutis) | 0 | 0 | 0 | 15 |
| [Kristupas Paulauskas](#kristupas-paulauskas) | 0 | 1 | 2 | 12 |
| [Lukas Dargevičius](#lukas-dargevičius) | 0 | 0 | 1 | 9 |
| [Viltė Gluoksnytė](#viltė-gluoksnytė) | 0 | 0 | 0 | 7 |
| [Gustas Šadbaras](#gustas-šadbaras) | 0 | 5 | 1 | 0 |
| [Bendri](#bendri) | 0 | 0 | 2 | 2 |

---

## Martynas Matutis

Registracija, sąskaitos (sukūrimas, peržiūra, redagavimas), dalies likučių peržiūra, dalies poreikio prognozavimas –
**įgyvendinta pagal projektą** (`02_…`). Diagramose dar liko taisyti – `06_…` P47, P46, P49, P32, P19, P69, P48.

| ID | Kas padaryta |
|---|---|
| ✅ E9 | Registracija: tik klientai (P1), el. pašto unikalumas, „paskyra jau egzistuoja“; po sėkmės – Prisijungimo langas (P46), prisijungus – Pagrindinis langas |
| ✅ N2 | Pašalintas nesuprojektuotas el. pašto patvirtinimas registruojantis |
| ✅ V4 | Formų etiketės „Prisijungimo vardas“, „Vardas“ |
| ✅ E2 | Redaguoti galima tik neapmokėtą sąskaitą |
| ✅ E3 | Sąskaitos būsena neredaguojama (keičia tik apmokėjimas); sumos – iš užsakymo |
| ✅ E4 | Sąskaitos kūrimas: užsakymų sąrašas → forma su užsakymo duomenimis |
| ✅ E14 | Sąskaitų filtravimas pagal kriterijus |
| ✅ N9 | Pašalintas „Atsisiųsti PDF“ |
| ✅ V3 (dalis) | Sąskaitos peržiūroje pašalinta nuoroda į užsakymą ir mokėjimų sąrašas |
| ✅ E13 | Dalies paieška pagal kodą, „dalies nėra sistemoje“ |
| ✅ N8 | Pašalintas „Užsakyti iš tiekėjo“ |
| ✅ E17 | Prognozavimą paleidžia tik Laikmatis **kas valandą** (kaip naujoje sekų diagramoje), per dieną – viena dalies prognozė; pranešimas vadybininkui, „trūksta duomenų“ |
| ✅ D1, D2, D6–D8 | `Mokejimas`, `DaliesPrognoze`; sąskaita be `saskaitos_nr`, `vadybininkas`, tik 2 būsenos; Stripe ID – iš Mokėjimo (P17) |
| ✅ D3–D5 | `Uzsakymas.vizitas` – privalomas, `automobilis` per vizitą, `vadybininkas` privalomas |
| ✅ D9, D11–D16 | Privalomi / neprivalomi laukai pagal DDL |

---

## Kristupas Paulauskas

Prisijungimas, užsakymo sukūrimas, meistro priskyrimas, darbuotojų sukūrimas / redagavimas / peržiūra – įgyvendinta.

| ID | Svarba | Vieta | Problema | Ką daryti | Būsena |
|---|:-:|---|---|---|:-:|
| K2 | 🟠 | `orders/views.py::order_create` → `add_part_to_order` | Kuriant užsakymą **mažinamas dalies likutis**, o trūkstant – užsakymas nesukuriamas. Projekte to nėra (`06_…` P70): DSD „Užsakymo sukūrimas“ į Dalis nerašo, yra būsena „laukiaDaliu“. | Komandai nuspręsti (P70). Iki tol – `# TODO(projektas): P70`. | ⏳ |
| K3 | 🟡 | `orders/views.py::assign_master`, `assign_master.html` | Laisvų meistrų sąraše pasirinktas meistras **iškart priskiriamas**. Sekų diagramoje: pasirinkti → „Išsaugoti meistro parinkimą“ → „Pateikti pasirinktą meistrą“ → „Patvirtinti“. | Po pasirinkimo iš sąrašo grįžti į siūlomo meistro vaizdą su pasirinktu meistru ir „Patvirtinti“. | ⏳ |
| K4 | 🟡 | `orders/views.py` | Dvi kainos skaičiavimo funkcijos: `apskaiciuoti_kaina` (kūrimas) ir `recalculate_total` (Gusto, redagavimas). | Palikti vieną (su Gustu). | ⏳ |
| ✅ E1 | | `apps/orders/priskyrimas.py` | Automatinis priskyrimas: laisvas – aktyvių užsakymų < maks.; mažiausiai užimtas pagal balą; nėra laisvų – pranešimas; `uzimtas` atnaujinamas | | ✅ |
| ✅ E5 | | `UzsakymoKurimoForm` | Kuriant būsenos nėra – visada „naujas“ | | ✅ |
| ✅ E6 | | | Privaloma bent viena paslauga | | ✅ |
| ✅ K1 | | | Renkamas **vizitas** (kaip naujoje sekų diagramoje, P4); siūlomi tik vizitai be užsakymo; dalys su kiekiu – `UzsakymoDalis` | | ✅ |
| ✅ E10, E11 | | `accounts/views.py` | Kuriami / redaguojami tik meistrai, pareigų keisti negalima (sprendimas, P34 – diagramose jau pataisyta) | | ✅ |
| ✅ E12 | | `employee_list` | Visi darbuotojai, paieška, „nerasta“ – pranešimas | | ✅ |
| ✅ E16 | | | Po kūrimo – darbuotojo / užsakymo peržiūros langas | | ✅ |
| ✅ N1, N3, N12, N13 | | | Pašalinti „Pamiršote slaptažodį?“, TODO apie el. laišką, kvalifikacijos tikrinimas priskiriant, demo naudotojų užuomina | | ✅ |

---

## Lukas Dargevičius

Paskyros redagavimas / šalinimas, vizitai, sąskaitos apmokėjimas – įgyvendinta.

| ID | Svarba | Vieta | Problema | Ką daryti | Būsena |
|---|:-:|---|---|---|:-:|
| L1 | 🟡 | `billing/views.py::invoice_pay` | Be Stripe raktų (`DEBUG`) – „bandomasis mokėjimas“ be išorinio kvietimo. Projekte nėra – kūrėjų įrankis. | Palikti tik `DEBUG` režime (taip ir yra); pažymėti `# PRIELAIDA:`. | ⏳ |
| ✅ T3 | | `accounts/views.py` | Redaguoti / šalinti paskyrą – tik Klientas ir Vadybininkas | | ✅ |
| ✅ E8 | | `profile_delete` | Slaptažodžio įvedimas ir tikrinimas; susiję užsakymai – pranešimas (`06_…` P64) | | ✅ |
| ✅ N4 | | `visit_detail.html` | Pašalintas atskiras „Atšaukti vizitą“ – klientas atšaukia redaguodamas būseną (sprendimas, `06_…` P66) | | ✅ |
| ✅ N5 | | `visit_form.html` | Pašalintas TODO apie patvirtinimo laišką | | ✅ |
| ✅ E18 | | `invoice_pay`, `stripe_client.py` | Kortelė įvedama sistemos lange (Stripe Elements); po sėkmės – Mokėjimas, būsena „apmoketa“, apmokėjimo data | | ✅ |
| ✅ E16 | | `visit_create` | Po sukūrimo – naujo vizito peržiūros langas | | ✅ |
| ✅ D18 | | `vehicles` | Vizito klientas – automobilio savininkas (ryšio Klientas — Vizitas nebėra) | | ✅ |
| ✅ D9, D12 | | modeliai | Vizito būsena numatyta „suplanuotas“; vadybininko laukai privalomi | | ✅ |

Prielaidos (suderinti, `06_…` P65, P66): „laikas užimtas“ – tą pačią datą ir laiką yra kitas neatšauktas vizitas;
klientas gali pakeisti vizito būseną tik į „atsauktas“.

---

## Viltė Gluoksnytė

Automobiliai (peržiūra, sukūrimas su VIN patikra), dalies įvedimas ir likučio redagavimas, laiško klientui funkcija –
įgyvendinta.

| ID | Kas padaryta |
|---|---|
| ✅ T1, T2 | „Peržiūrėti automobilį“ ir meniu „Automobiliai“ – ir Meistrui |
| ✅ T4 | „Sukurti automobilį“ gali Vadybininkas, su kliento pasirinkimu (kaip naujoje sekų diagramoje, P20) |
| ✅ N6, E15 | VIN tikrinamas pateikus formą, ne atskiru mygtuku; po sėkmės – automobilio peržiūros langas |
| ✅ E16 | Po dalies įvedimo – dalies peržiūros langas |
| ✅ D16 | `pagaminimo_metai`, `kuro_tipas` neprivalomi |
| ✅ | `apps/orders/notifications.py::informuoti_klienta` – laiškas klientui (kviečia Gustas, žr. G1) |

---

## Gustas Šadbaras

| ID | Svarba | Vieta | Problema | Ką daryti | Būsena |
|---|:-:|---|---|---|:-:|
| G1 | 🟠 | `orders/views.py::order_edit` | **Laiškas klientui nesiunčiamas.** Naujoje sekų diagramoje: išsaugojus, `opt` [būsena pakeista į „atliktas“] → „Išsiųsti el. laišką klientui“. | Po sėkmingo išsaugojimo, jei būsena pasikeitė į `atliktas` – `notifications.informuoti_klienta(uzsakymas)` (po transakcijos). | ✅ |
| N10 | 🟠 | `templates/orders/order_detail.html` | Rankinis „Informuoti klientą“ – laiškas turi būti automatinis. | Pašalinti mygtuką. | ✅ |
| N7 | 🟠 | `templates/services/service_detail.html` | „Šalinti“ paslaugą – tokio PA nėra. | Pašalinti mygtuką. | ✅ |
| E16 | 🟠 | `services/views.py::service_create` | Po sukūrimo rodomas sąrašas; sekų diagramoje – „Pateikti naujos paslaugos peržiūros langą“. | `redirect("services:service_detail", service.pk)`. | ⏳ |
| N11 | 🟠 | `orders:order_add_part`, `orders:part_search`, `order_detail.html`, `part_picker.html` | Atskiras „Pridėti dalį“ užsakymo peržiūros lange (POST endpoint'as) ir JSON paieška – tokių langų / perėjimų navigavimo plane nėra; pridedant **mažinamas likutis** (`06_…` P70). | Dalis keisti tik „Redaguoti užsakymą“ lange (analizės diagramoje yra Dalis); likučio mažinimą – pagal P70 sprendimą. | ⏳ |
| G2 | 🟡 | `orders/views.py`, `order_form.html`, `order_detail.html`, `part_picker.html` | Liko komentaras `<!-- full implementation goes here … -->`; komentarai ir funkcijų vardai angliškai (`recalculate_total`, `add_part_to_order`); `<style>` / `<script>` šablonuose vietoj `styles.css` / `app.js`, klasės ne iš stiliaus sistemos (`hover:bg-gray-100`). | Sutvarkyti pagal taisyklę 9 (`README.md`) ir bendrą stilių. | ⏳ |

Prielaidos (suderinti, `01_…`): meistras mato tik jam priskirtus užsakymus, redaguoja tik būseną ir pastabą
(`MeistroUzsakymasForm`); meistras redaguoja tik dalies likutį (`LikutisForm`, Viltė).

---

## Bendri

| ID | Svarba | Vieta | Problema | Ką daryti | Būsena |
|---|:-:|---|---|---|:-:|
| T5 | 🟡 | `partials/header.html`, `main/dashboard.html` | Naudotojui be rolės rodoma „Administratorius“ – tokios rolės nėra. | Rolės eilutės nerodyti. | ✅ |
| V6 | 🟡 | `partials/not_implemented_modal.html` | Antraštė „Notimplemented“. | „Funkcija neįgyvendinta“. | ✅ |
| ✅ V5 | | `main/dashboard.html` | „UserRole:“ → „Rolė:“ | | ✅ |
| ✅ D10/P11 | | modeliai, DDL | Būsenos – pagal enumeracijas (DDL CHECK: vizitas, užsakymas, sąskaita) | | ✅ |
