# 02. Panaudojimo atvejai (PA) pagal atsakingus narius

Šaltinis – MagicDraw modelis (`Autoservisų sistema_Patikrinimui.mdzip`, 2026-12-13): PA diagrama,
sekų diagramos (paketas „3 Panaudojimo atvejai“; paketo „5“ kopijos pasenusios – P61), analizės klasių diagramos (paketas „5 Analizės klasių
diagramos“), duomenų srautų diagramos (paketas „4 Duomenų srautai“).

**Kaip naudotis programuojant.** Kiekvienas PA turi:
- **Aktoriai** – kas gali jį vykdyti (teisės – `01_aktoriai_ir_teises.md`);
- **Eiga** – sekų diagramos žingsniai. Tai **privaloma** elgsena: validacijos, alternatyvūs scenarijai,
  pranešimai ir langas, kuris rodomas pabaigoje. Kur diagrama klaidinga, nurodyta teisinga eiga ir nuoroda į auditą (`06_…`);
- **Analizės klasės** – langai (boundary), valdiklis (control), esybės (entity), išorinės sąsajos;
- **Duomenų srautai** – ką procesas skaito / rašo (iš DSD);
- **Kodas** – kur įgyvendinta ir kokia būsena.

Bendra taisyklė visiems kūrimo / redagavimo PA: sistema patikrina duomenis; jei jie neteisingi –
**klaidos pranešimas, niekas neišsaugoma**; jei teisingi – išsaugo ir rodo nurodytą langą.

| Narys | PA | Skaičius |
|---|---|:-:|
| [Martynas Matutis](#martynas-matutis) | Registruotis, Peržiūrėti sąskaitą, Sukurti sąskaitą, Redaguoti sąskaitą, Peržiūrėti dalies likutį, Prognozuoti dalies poreikį | 6 |
| [Kristupas Paulauskas](#kristupas-paulauskas) | Prisijungti, Sukurti užsakymą, Priskirti meistrą užsakymui, Sukurti darbuotoją, Redaguoti darbuotoją, Peržiūrėti darbuotoją | 6 |
| [Lukas Dargevičius](#lukas-dargevičius) | Redaguoti paskyrą, Šalinti paskyrą, Sukurti vizitą, Peržiūrėti vizitą, Redaguoti vizitą, Apmokėti sąskaitą | 6 |
| [Viltė Gluoksnytė](#viltė-gluoksnytė) | Peržiūrėti automobilį, Sukurti automobilį, Įvesti dalį, Redaguoti dalies likutį (+ funkcija „El. laiškų siuntimas kliento informavimui“) | 4 |
| [Gustas Šadbaras](#gustas-šadbaras) | Sukurti paslaugą, Redaguoti paslaugą, Peržiūrėti paslaugą, Peržiūrėti užsakymą, Redaguoti užsakymą (+ funkcija „Automobilio VIN patikrinimas išorinėje sistemoje“) | 5 |

---

## Martynas Matutis

### Registruotis
- **Posistemė:** Vizitų ir IS naudotojo. **Aktoriai:** PA diagramoje – Vizitų naudotojas; sekų diagramoje – IS naudotojas (`06_…` P1).
- **Eiga:**
  1. Naudotojas atidaro registracijos formą → sistema ją pateikia.
  2. Pateikia registracijos duomenis → sistema juos patikrina.
  3. `alt` (registruojasi tik klientai – paskyros tipo nėra, P1)
     - [duomenys teisingi ir el. paštas neužimtas] → išsaugo → pranešimas apie sėkmingą registraciją → **Prisijungimo langas**;
       prisijungus – Pagrindinis langas (komandos sprendimas; diagramoje dar „Pateikti pagrindinį langą“ – P46);
     - [duomenys neteisingi] → klaidos pranešimas;
     - [paskyra jau egzistuoja] → pranešimas, kad paskyra jau egzistuoja.
- **Analizės klasės:** Registracijos langas, Pagrindinis langas (pagal sprendimą – Prisijungimo langas, P46) · Registracijos valdiklis · Naudotojas.
- **Duomenų srautai:** Vizitų naudotojas → „Naudotojo duomenys“ → Registracija → Naudotojas.
- **Kodas:** `accounts:register` (`apps/accounts/views.py::register`, `forms.py::RegisterForm`). **Įgyvendinta.**

### Peržiūrėti sąskaitą
- **Posistemė:** Vizitų ir IS naudotojo. **Aktoriai:** Vizitų naudotojas (Klientas, Vadybininkas).
- **Eiga:**
  1. Atidaro sąskaitų sąrašą → sistema grąžina sąrašą.
  2. `opt` [nori filtruoti]: įveda paieškos kriterijus → sistema pateikia atfiltruotą sąrašą.
  3. Pasirenka sąskaitą → sistema pateikia sąskaitą.
- **Analizės klasės:** Pagrindinis langas, Sąskaitų sąrašo langas, Sąskaitos peržiūros langas · Sąskaitos valdiklis · Sąskaita.
- **Duomenų srautai:** Sąskaita → „Sąskaitos duomenys“ → Sąskaitos peržiūra → Vizitų naudotojas.
- **Kodas:** `billing:invoice_list` (filtras), `billing:invoice_detail`. Klientas mato tik savo sąskaitas. **Įgyvendinta.**

### Sukurti sąskaitą
- **Posistemė:** Vadybininko. **Aktoriai:** Vadybininkas.
- **Eiga** (pataisyta pagal P47 – diagramoje `alt` sugadintas):
  1. Atidaro sąskaitos kūrimo langą → sistema pateikia **užsakymų sąrašą**.
  2. Pasirenka užsakymą → sistema pateikia **sąskaitos formą su užsakymo duomenimis**.
  3. Patvirtina sąskaitos duomenis → sistema patikrina.
  4. `alt` [teisingi] → sukuria sąskaitą → pranešimas apie sėkmingai sukurtą sąskaitą; [neteisingi] → klaidos pranešimas.
- **Analizės klasės:** Sąskaitų sąrašo langas, Sąskaitos kūrimo langas, Sąskaitos peržiūros langas · Sąskaitos valdiklis ·
  Sąskaita (+ Užsakymas, P32).
- **Duomenų srautai:** Vadybininkas → „Sąskaitos duomenys“ → Sąskaitos sukūrimas → Sąskaita.
- **Kodas:** `billing:invoice_create` (be `?uzsakymas` – užsakymų be sąskaitos sąrašas; su juo – forma). Suma ir PVM – iš
  užsakymo bendros kainos (su PVM); būsena „Neapmokėta“. **Įgyvendinta.**

### Redaguoti sąskaitą
- **Posistemė:** Vadybininko. **Aktoriai:** Vadybininkas, Stripe.
- **Eiga** (diagramoje „Pateikti pakeistus duomenis“ nubraižyta gale, už `alt` – P49):
  1. Atidaro sąskaitų sąrašą → pasirenka sąskaitą.
  2. `alt`
     - [neapmokėta] → redagavimo forma → pateikia pakeistus duomenis → sistema patikrina →
       `alt` [teisingi] → išsaugo pakeitimus → atnaujina Stripe (P23) → pranešimas apie sėkmę; [neteisingi] → klaidos pranešimas;
     - [apmokėta] → pranešimas „apmokėtos sąskaitos redaguoti negalima“.
- **Analizės klasės:** Pagrindinis langas, Sąskaitų sąrašo langas, Sąskaitos peržiūros langas, Sąskaitos redagavimo langas ·
  Sąskaitos valdiklis · Sąskaita · **Stripe sąsaja** → Stripe.
- **Duomenų srautai:** Sąskaita → „Pradiniai sąskaitos duomenys“ → Sąskaitos redagavimas → Vadybininkas;
  Vadybininkas → „Nauji sąskaitos duomenys“ → Sąskaitos redagavimas → Sąskaita; Sąskaitos redagavimas → „Sąskaitos duomenys“ → Stripe.
- **Kodas:** `billing:invoice_edit`, `apps/billing/stripe_client.py::atnaujinti_saskaita`. Būsenos keisti negalima. **Įgyvendinta.**
  Stripe atnaujinamas tik jei sąskaitai jau yra Stripe mokėjimas – po P17 sprendimo to praktiškai nebūna (P69).

### Peržiūrėti dalies likutį
- **Posistemė:** Darbuotojo. **Aktoriai:** Darbuotojas (Vadybininkas, Meistras).
- **Eiga:**
  1. Įveda dalies kodą → sistema ieško dalies.
  2. `alt` [rasta] → informacija apie dalį ir jos likutį; [nerasta] → pranešimas, kad dalies nėra sistemoje.
- **Analizės klasės:** Dalių sąrašo langas, Dalies peržiūros langas · Dalių valdiklis · Dalis.
- **Duomenų srautai:** Dalis → „Dalies duomenys“ → Dalies likučių peržiūra → Darbuotojas.
- **Kodas:** `inventory:part_list?kodas=…` (paieška pagal `katalogo_nr`), `inventory:part_detail`. **Įgyvendinta.**

### Prognozuoti dalies poreikį
- **Posistemė:** Automatinių funkcijų ir kliento. **Aktoriai:** Laikmatis (inicijuoja), Vadybininkas (PA diagramoje ir
  analizės diagramoje susietas per Dalių sąrašo langą – P19).
- **Eiga:**
  1. Laikmatis inicijuoja dalių poreikio prognozavimą **kas valandą**. Per dieną saugoma viena dalies prognozė
     (`DaliesPrognoze.data` – `date`), vėlesni tos dienos paleidimai ją atnaujina.
  2. `loop` [kiekvienai daliai] → `alt`
     - [pakanka duomenų] → surinkti dalies sunaudojimo istoriją → apskaičiuoti poreikio prognozę → išsaugoti prognozę →
       `opt` [likutis mažesnis už prognozuojamą poreikį] → sukurti pranešimą vadybininkui;
     - [nepakanka duomenų] → pažymėti, kad prognozei trūksta duomenų.
- **Analizės klasės:** Laikmačio sąsaja, Dalių sąrašo langas · Prognozavimo valdiklis · Dalis, Užsakymas, Dalies prognozė.
- **Duomenų srautai:** Laikmatis → „Paleidimo signalas“; Dalis → „Dalies likučio duomenys“; Užsakymas → „Užsakymų istorija“;
  → Dalis „Prognozuojamas kiekis“; → Dalies prognozė „Dalies poreikio prognozė“.
- **Kodas:** `apps/inventory/prognozavimas.py` (eiga), `apps/inventory/prognozes_modeliai.py` (algoritmas),
  `manage.py prognozuoti_dalis --laikmatis` (Laikmatis, compose servisas `laikmatis`). Vadybininkas Dalių sąrašo lange
  mato pranešimą, Dalies peržiūros lange – dalies prognozės detales; rankinio paleidimo UI nėra (P19). **Įgyvendinta.**

---

## Kristupas Paulauskas

### Prisijungti
- **Posistemė:** Vizitų ir IS naudotojo. **Aktoriai:** IS naudotojas (visos rolės).
- **Eiga:** atidaro prisijungimo langą → įveda duomenis → sistema tikrina → `alt` [teisingi] → prijungia, Pagrindinis langas;
  [neteisingi] → klaidos pranešimas.
- **Analizės klasės:** Prisijungimo langas, Pagrindinis langas · Prisijungimo valdiklis · Naudotojas.
  (Diagrama „PA Prisijungti“ – kurso šablono likutis, ignoruoti – P9.)
- **Duomenų srautai:** IS naudotojas → „Prisijungimo duomenys“ → Prisijungimas ↔ Naudotojas (DSD kryptis klaidinga – P73).
- **Kodas:** `accounts:login` (Django `LoginView`). **Veikia.**

### Sukurti užsakymą
- **Posistemė:** Vadybininko. **Aktoriai:** Vadybininkas.
- **Eiga:**
  1. Atidaro užsakymo kūrimo langą.
  2. Pasirenka **vizitą** (automobilis – per vizitą, P4) ir paslaugas (bent viena).
  3. `opt` [reikalingos dalys] → pasirenka dalis (ir kiekį – `UzsakymoDalis`, P5).
  4. Patvirtina → sistema tikrina → `alt` [teisingi] → apskaičiuoja kainą → išsaugo → užsakymo peržiūros langas; [neteisingi] → klaida.
  - Naujo užsakymo būsena „Naujas“ (nustato sistema).
- **Analizės klasės:** Užsakymų sąrašo langas, Užsakymo kūrimo langas, Užsakymo peržiūros langas · Užsakymų valdiklis ·
  Vizitas, Paslauga, Dalis, Užsakymas.
- **Duomenų srautai:** Vadybininkas → „Užsakymo duomenys“ → Užsakymo sukūrimas → Užsakymas (skaitymo srautų iš Vizito,
  Paslaugos, Dalies DSD nėra – P72).
- **Kodas:** `orders:order_create` (`UzsakymoKurimoForm`, `UzsakymoDaliuForm`). Kaina = paslaugų kainos + dalių kaina × kiekis
  (su PVM). Siūlomi tik vizitai be užsakymo. **Įgyvendinta.** Kode dar mažinamas dalies likutis – nesuprojektuota (P70).

### Priskirti meistrą užsakymui (funkcija „Automatinis mechaniko priskyrimas užsakymui“)
- **Posistemė:** Vadybininko. **Aktoriai:** Vadybininkas.
- **Eiga:**
  1. Užsakymų sąrašas → pasirenka užsakymą → užsakymo peržiūros langas → „Priskirti meistrą“.
  2. Sistema ieško laisvų meistrų → `alt`
     - [rastas] → parenka **mažiausiai užimtą** meistrą → pateikia siūlomą meistrą →
       `opt` [nori kito] → laisvų meistrų sąrašas → pasirenka → išsaugo pasirinkimą → pateikia pasirinktą meistrą;
       → patvirtina priskyrimą → išsaugo → užsakymo peržiūros langas;
     - [else] → pranešimas apie laisvų meistrų nebuvimą.
- **Analizės klasės:** Pagrindinis langas, Užsakymų sąrašo langas, Užsakymo peržiūros langas, Laisvų meistrų sąrašo langas ·
  Užsakymų valdiklis · Meistras, Užsakymas.
- **Duomenų srautai:** Meistras → „Meistrų užimtumo duomenys“ → Automatinis mechaniko priskyrimas → Vadybininkas „Siūlomas
  meistras“; Vadybininkas → „Pasirinktas meistras“; → Užsakymas „Pasirinktas meistras“.
- **Kodas:** `orders:assign_master`, `apps/orders/priskyrimas.py`. Laisvas – aktyvių (ne „Atliktas“) užsakymų mažiau nei
  `max_uzsakymu_skaicius`. Mažiausiai užimtas – mažiausias balas: 50 % aktyvūs / maks., 25 % darbo valandos per 30 d.,
  25 % uždarbis per 30 d. (valandos × įkainis), normuota tarp laisvų meistrų (komandos sprendimas). `?kitas=1` – laisvų
  meistrų sąrašas. `Meistras.uzimtas` atnaujinamas priskiriant. **Įgyvendinta.**

### Sukurti darbuotoją
- **Posistemė:** Vadybininko. **Aktoriai:** Vadybininkas.
- **Eiga:** atidaro kūrimo langą → įveda darbuotojo duomenis → tikrina → `alt` [teisingi] → išsaugo → darbuotojo peržiūros
  langas; [neteisingi] → klaida.
- **Analizės klasės:** Darbuotojų sąrašo langas, Darbuotojo kūrimo langas, Darbuotojo peržiūros langas · Darbuotojų valdiklis ·
  Naudotojas, Vadybininkas, Meistras.
- **Duomenų srautai:** Vadybininkas → „Darbuotojo duomenys“ → Darbuotojo sukūrimas → Naudotojas.
- **Kodas:** `accounts:employee_create`. Kuriamas **tik meistras** – vadybininkas kito vadybininko sukurti negali
  (komandos sprendimas, P34). **Įgyvendinta.**

### Redaguoti darbuotoją
- **Eiga:** darbuotojų sąrašas → pasirenka → redagavimo langas → įveda naujus duomenis → patvirtina → tikrina →
  `alt` [teisingi] → išsaugo → darbuotojo peržiūros langas; [neteisingi] → klaida.
- **Analizės klasės:** Pagrindinis langas, Darbuotojų sąrašo langas, Darbuotojo peržiūros langas, Darbuotojo redagavimo langas ·
  Darbuotojų valdiklis · Naudotojas, Vadybininkas, Meistras.
- **Duomenų srautai:** Naudotojas → „Pradiniai darbuotojo duomenys“; Vadybininkas → „Nauji darbuotojo duomenys“ → Naudotojas.
- **Kodas:** `accounts:employee_edit`. Redaguojami tik meistrai, pareigų keisti negalima (sprendimas, P34). **Įgyvendinta.**

### Peržiūrėti darbuotoją
- **Eiga:** darbuotojų sąrašas → `opt` [nori ieškoti] → įveda paieškos kriterijus →
  atrinktų sąrašas → pasirenka → gauna duomenis → `alt` [rasti] → darbuotojo duomenys; [nerasti] → klaida.
- **Analizės klasės:** Pagrindinis langas, Darbuotojų sąrašo langas, Darbuotojo peržiūros langas · Darbuotojų valdiklis ·
  Naudotojas, Meistras.
- **Duomenų srautai:** Naudotojas → „Darbuotojo duomenys“ → Darbuotojo duomenų peržiūra → Vadybininkas.
- **Kodas:** `accounts:employee_list` (visi darbuotojai, paieška), `employee_detail`. **Įgyvendinta.**

---

## Lukas Dargevičius

### Redaguoti paskyrą
- **Aktoriai:** Vizitų naudotojas (Klientas, Vadybininkas).
- **Eiga:** atidaro paskyros redagavimo langą → įveda naujus duomenis → tikrina → `alt` [teisingi] → išsaugo → paskyros
  peržiūros langas; [neteisingi] → klaida.
- **Analizės klasės:** Naudotojo peržiūros langas, Naudotojo redagavimo langas · Naudotojų valdiklis · Naudotojas.
- **Duomenų srautai:** Naudotojas ↔ Paskyros redagavimas (pradiniai / nauji paskyros duomenys) ↔ Vizitų naudotojas.
- **Kodas:** `accounts:profile_edit` (tik Klientas, Vadybininkas). **Įgyvendinta.**

### Šalinti paskyrą
- **Aktoriai:** Vizitų naudotojas.
- **Eiga:** atidaro šalinimo langą → **įveda slaptažodį** → tikrina → `alt` [teisingas] → pašalina paskyrą → atjungia naudotoją →
  pranešimas apie sėkmę; [neteisingas] → klaida.
- **Analizės klasės:** Naudotojo peržiūros langas, Naudotojo šalinimo langas · Naudotojų valdiklis · Naudotojas.
- **Duomenų srautai:** Vizitų naudotojas → „Paskyros duomenys“ → Paskyros šalinimas → Naudotojas.
- **Kodas:** `accounts:profile_delete` (slaptažodžio patikra). **Įgyvendinta.** Jei su paskyra susiję užsakymai / sąskaitos –
  pašalinti negalima, pranešimas (diagramoje šakos nėra – P64).

### Sukurti vizitą
- **Aktoriai:** Vizitų naudotojas.
- **Eiga:** atidaro vizito kūrimo langą → įveda duomenis → tikrina → `alt` [laikas laisvas] → išsaugo → naujo vizito peržiūros langas;
  [laikas užimtas] → klaida. (Trūksta šakos neteisingiems duomenims – P27.) Būsena „suplanuotas“.
  „Laikas užimtas“ – kode prielaida: tą pačią datą ir laiką yra kitas neatšauktas vizitas (P65).
- **Analizės klasės:** Vizitų sąrašo langas, Vizito sukūrimo langas, Vizito peržiūros langas · Vizitų valdiklis · Vizitas (+ Automobilis, P55).
- **Duomenų srautai:** Vizitų naudotojas → „Vizito duomenys“ → Vizito sukūrimas → Vizitas.
- **Kodas:** `vehicles:visit_create`. **Įgyvendinta.**

### Peržiūrėti vizitą
- **Eiga:** vizitų sąrašo langas → vizito peržiūros langas. Klientas mato tik savo vizitus.
- **Analizės klasės:** Pagrindinis langas, Vizitų sąrašo langas, Vizito peržiūros langas · Vizitų valdiklis · Vizitas.
- **Kodas:** `vehicles:visit_list`, `visit_detail`. **Veikia.**

### Redaguoti vizitą
- **Eiga:** vizito redagavimo langas → įveda naujus duomenis → tikrina → `alt` [laikas laisvas] → išsaugo → vizito peržiūros
  langas; [laikas užimtas] → klaida. Klientas gali pakeisti būseną tik į „atsauktas“ (komandos sprendimas, P66).
- **Analizės klasės:** Vizito peržiūros langas, Vizito redagavimo langas · Vizitų valdiklis · Vizitas.
- **Duomenų srautai:** Vizitas ↔ Vizito redagavimas (pradiniai / nauji vizito duomenys) ↔ Vizitų naudotojas.
- **Kodas:** `vehicles:visit_edit`. **Įgyvendinta.**

### Apmokėti sąskaitą
- **Posistemė:** Automatinių funkcijų ir kliento. **Aktoriai:** Klientas, Stripe.
- **Eiga:** atidaro sąskaitos langą → įveda mokėjimo duomenis → sistema siunčia lėšų nurašymo užklausą į Stripe →
  `alt` [sėkmingas] → Stripe patvirtina → būsena „Apmokėta“ → apmokėjimo data → mokėjimo įrašas → patvirtinimas klientui;
  [atmestas] → Stripe klaida → klaidos pranešimas.
- **Analizės klasės:** Sąskaitų sąrašo langas, Sąskaitos peržiūros langas, Sąskaitos apmokėjimo langas · Sąskaitos valdiklis ·
  Sąskaita, Mokėjimas · Stripe sąsaja → Stripe.
- **Duomenų srautai:** Klientas → „Apmokėjimo duomenys“ → Sąskaitos apmokėjimas → Sąskaita, Mokėjimas, Stripe.
- **Kodas:** `billing:invoice_pay` (kortelė – Stripe Elements sistemos lange), `apps/billing/stripe_client.py::nurasyti_lesas`,
  `patikrinti_mokejima`. **Įgyvendinta.**

---

## Viltė Gluoksnytė

### Peržiūrėti automobilį
- **Aktoriai:** IS naudotojas (Klientas, Vadybininkas, **Meistras**).
- **Eiga:** automobilių sąrašo langas → automobilio peržiūros langas. Klientas mato tik savo automobilius.
- **Analizės klasės:** Pagrindinis langas, Automobilių sąrašo langas, Automobilio peržiūros langas · Automobilių valdiklis · Automobilis.
- **Duomenų srautai:** Automobilis → „Automobilio duomenys“ → Automobilio peržiūra → IS naudotojas.
- **Kodas:** `vehicles:car_list`, `car_detail`. **Įgyvendinta** (Klientas – tik savi automobiliai; Meistras, Vadybininkas – visi).

### Sukurti automobilį
- **Aktoriai:** Vizitų naudotojas, VIN išorinė sistema.
- **Eiga:** atidaro kūrimo langą → `opt` [įveda vadybininkas] → įveda klientą → sistema patikrina → [yra] priskiria / [nėra] klaida →
  įveda VIN → sistema siunčia VIN tikrinimui → `alt` [VIN teisingas] → VIN sistema grąžina duomenis → išsaugo → automobilio
  peržiūros langas; [neteisingas] → klaida, **neišsaugoma**.
- **Analizės klasės:** Automobilių sąrašo langas, Automobilio sukūrimo langas, Automobilio peržiūros langas · Automobilių
  valdiklis · Automobilis · **VIN išorinės sistemos sąsaja** → VIN išorinė sistema.
- **Duomenų srautai:** Vizitų naudotojas → „VIN“ → Automobilio sukūrimas → „VIN“ → VIN išorinė sistema → „Automobilio duomenys“ →
  Automobilio sukūrimas → Automobilis.
- **Kodas:** `vehicles:car_create`, VIN sąsaja `apps/vehicles/vin_client.py` (NHTSA vPIC). **Įgyvendinta.** Įvedama: VIN,
  valstybinis Nr. (privalomi), kiti laukai – neįvedus pildomi iš VIN sistemos (P7); vadybininkas pasirenka klientą (P20).

### Įvesti dalį
- **Aktoriai:** Vadybininkas.
- **Eiga:** dalies įvedimo langas → įveda duomenis → tikrina → `alt` [teisingi] → išsaugo → dalies peržiūros langas; [neteisingi] → klaida.
- **Analizės klasės:** Dalių sąrašo langas, Dalies įvedimo langas, Dalies peržiūros langas · Dalių valdiklis · Dalis.
- **Duomenų srautai:** Vadybininkas → „Dalies duomenys“ → Dalies įvedimas → Dalis.
- **Kodas:** `inventory:part_create`. **Įgyvendinta.**

### Redaguoti dalies likutį
- **Aktoriai:** Darbuotojas.
- **Eiga:** dalies redagavimo langas → redaguoja → tikrina → `alt` [teisingi] → išsaugo → dalies peržiūros langas; [neteisingi] → klaida.
- **Analizės klasės:** Dalių sąrašo langas, Dalies peržiūros langas, Dalies redagavimo langas · Dalių valdiklis · Dalis.
- **Duomenų srautai:** Dalis ↔ Dalies likučio redagavimas (pradiniai / nauji dalies duomenys) ↔ Darbuotojas.
- **Kodas:** `inventory:part_edit`. **Įgyvendinta** (Vadybininkas – visi dalies duomenys, Meistras – tik likutis).

### Funkcija „El. laiškų siuntimas kliento informavimui“
- Atskiro PA nėra – tai „Redaguoti užsakymą“ (Gustas) dalis (P21, P39). DSD: Užsakymas → El. laiškų siuntimas →
  „Pranešimo laiškas“ → El. pašto serveris.
- **Kodas:** `apps/orders/notifications.py::informuoti_klienta(uzsakymas)` – kviečia „Redaguoti užsakymą“
  (`orders:order_edit`, Gustas) po sėkmingo išsaugojimo, **kai būsena pakeista į „atliktas“**.

---

## Gustas Šadbaras

### Sukurti paslaugą
- **Eiga:** paslaugos kūrimo langas → įveda duomenis → tikrina → `alt` [teisingi] → išsaugo → naujos paslaugos peržiūros langas; [neteisingi] → klaida.
- **Analizės klasės:** Paslaugos sąrašo langas, Paslaugos kūrimo langas, Paslaugos peržiūros langas · Paslaugos valdiklis · Paslauga.
- **Duomenų srautai:** Vadybininkas → „Paslaugos duomenys“ → Paslaugos sukūrimas → Paslauga.
- **Kodas:** `services:service_create`. **Įgyvendinta**, bet po sukūrimo rodomas sąrašas, ne peržiūros langas (`PROTOTIPO_…` E16).

### Redaguoti paslaugą
- **Eiga:** paslaugos redagavimo langas → redaguoja → tikrina → `alt` [teisingi] → išsaugo → redaguotos paslaugos peržiūros langas; [neteisingi] → klaida.
- **Analizės klasės:** Paslaugos peržiūros langas, Paslaugos redagavimo langas · Paslaugos valdiklis · Paslauga.
- **Kodas:** `services:service_edit`. **Įgyvendinta.**

### Peržiūrėti paslaugą
- **Eiga:** paslaugų sąrašo langas → paslaugos peržiūros langas.
- **Analizės klasės:** Pagrindinis langas, Paslaugos sąrašo langas, Paslaugos peržiūros langas · Paslaugos valdiklis · Paslauga.
- **Kodas:** `services:service_list`, `service_detail`. **Veikia.**

### Peržiūrėti užsakymą
- **Aktoriai:** Darbuotojas (Vadybininkas, Meistras).
- **Eiga:** užsakymų sąrašo langas → užsakymo peržiūros langas.
- **Analizės klasės:** Pagrindinis langas, Užsakymų sąrašo langas, Užsakymo peržiūros langas · Užsakymų valdiklis ·
  Užsakymas, Paslauga, Dalis, Automobilis (peržiūroje rodomi ir šie duomenys).
- **Kodas:** `orders:order_list`, `order_detail`. **Veikia.**

### Redaguoti užsakymą
- **Aktoriai:** Darbuotojas, El. pašto serveris.
- **Eiga:** redagavimo langas → redaguoja → tikrina → `alt` [teisingi] → išsaugo → `opt` [būsena pakeista į „atliktas“] →
  **siunčia el. laišką klientui** → redaguoto užsakymo peržiūros langas; [neteisingi] → klaida.
- **Analizės klasės:** Užsakymo peržiūros langas, Užsakymo redagavimo langas · Užsakymų valdiklis · Užsakymas, Automobilis,
  Dalis, Paslauga · **El. pašto sąsaja** → El. pašto serveris.
- **Duomenų srautai:** Užsakymas ↔ Užsakymo redagavimas (pradiniai / nauji) ↔ Darbuotojas; → „Pranešimo laiškas“ → El. pašto serveris.
- **Kodas:** `orders:order_edit`. Pakeitus būseną į „atliktas“ – laiškas klientui; dalių pridėjimas mažina likutį – nesuprojektuota (P70).

### Funkcija „Automobilio VIN patikrinimas išorinėje sistemoje“
- Atskiro PA nėra – tai „Sukurti automobilį“ (Viltė) dalis (P21). Analizės klasė „VIN išorinės sistemos sąsaja“.
