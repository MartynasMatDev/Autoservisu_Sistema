# 05. Funkcijų hierarchija ir duomenų srautai

Šaltiniai: modelio (`Autoservisų sistema_Patikrinimui.mdzip`, 2026-12-13) „Funkcijų hierarchija“ (paketas „1 …“) ir
duomenų srautų diagramos (paketas „4 Duomenų srautai“) – **4 posistemių** DSD: Vizitų ir IS naudotojo, Vadybininko,
Darbuotojo, Automatinių funkcijų ir kliento. Asmeninės narių DSD iš modelio pašalintos.

**Taisyklė:** tai **visas** sistemos funkcijų sąrašas. Funkcija, kurios čia nėra, nekuriama. Kode procesas skaito
ir rašo tik tas saugyklas (esybes), kurios nurodytos jo srautuose.

## Funkcijų hierarchija

**Autoserviso valdymo sistema**

| Grupė | Funkcija | Atsakingas | Atitinka PA |
|---|---|---|---|
| Naudotojų dalies valdymas | Registracija | Martynas | Registruotis |
| | Prisijungimas | Kristupas | Prisijungti |
| | Darbuotojo sukūrimas | Kristupas | Sukurti darbuotoją |
| | Paskyros redagavimas | Lukas | Redaguoti paskyrą |
| | Paskyros šalinimas | Lukas | Šalinti paskyrą |
| | Darbuotojo duomenų redagavimas | Kristupas | Redaguoti darbuotoją |
| | Darbuotojo duomenų peržiūra | Kristupas | Peržiūrėti darbuotoją |
| | El. laiškų siuntimas kliento informavimui | Viltė | (Redaguoti užsakymą dalis – P21, P39) |
| Darbų dalies valdymas | Vizito sukūrimas / redagavimas / peržiūra | Lukas | Sukurti / Redaguoti / Peržiūrėti vizitą |
| | Užsakymo sukūrimas | Kristupas | Sukurti užsakymą |
| | Užsakymo peržiūra / redagavimas | Gustas | Peržiūrėti / Redaguoti užsakymą |
| | Paslaugos sukūrimas / redagavimas / peržiūra | Gustas | Sukurti / Redaguoti / Peržiūrėti paslaugą |
| | Automatinis mechaniko priskyrimas užsakymui | Kristupas | Priskirti meistrą užsakymui |
| Automobilių ir inventoriaus dalies valdymas | Dalies įvedimas į dalių likučių sąrašą | Viltė | Įvesti dalį |
| | Dalies likučių peržiūra | Martynas | Peržiūrėti dalies likutį |
| | Dalies likučio redagavimas | Viltė | Redaguoti dalies likutį |
| | Dalies poreikio prognozavimas | Martynas | Prognozuoti dalies poreikį |
| | Automobilio sukūrimas / peržiūra | Viltė | Sukurti / Peržiūrėti automobilį |
| | Automobilio VIN patikrinimas išorinėje sistemoje | Gustas | (Sukurti automobilį dalis – P21) |
| Finansų dalies valdymas | Sąskaitos sukūrimas / peržiūra / redagavimas | Martynas | Sukurti / Peržiūrėti / Redaguoti sąskaitą |
| | Sąskaitos apmokėjimas | Lukas | Apmokėti sąskaitą |

## Duomenų srautai pagal funkcijas

Formatas: **skaito** (iš saugyklos / išorinio subjekto) · **rašo** (į saugyklą / išorinį subjektą). Duomenys – kabutėse.
Saugykla „Naudotojas“ apima ir Klientą, Vadybininką, Meistrą (viena lentelė).

### Martynas Matutis
| Funkcija | DSD | Skaito | Rašo / siunčia |
|---|---|---|---|
| Registracija | Vizitų ir IS naud. | Vizitų naudotojas: „Naudotojo duomenys“ | Naudotojas: „Naudotojo duomenys“ (tik klientas – P1) |
| Sąskaitos peržiūra | Vizitų ir IS naud. | Saskaita: „Sąskaitos duomenys“ | Vizitų naudotojas: „Sąskaitos duomenys“ |
| Sąskaitos sukūrimas | Vadybininko | Vadybininkas: „Sąskaitos duomenys“ (Uzsakymas – trūksta, P32) | Saskaita: „Sąskaitos duomenys“ |
| Sąskaitos redagavimas | Vadybininko | Saskaita: „Pradiniai sąskaitos duomenys“; Vadybininkas: „Nauji sąskaitos duomenys“ | Saskaita: nauji; Vadybininkas: pradiniai; **Stripe**: „Sąskaitos duomenys“ (P69) |
| Dalies likučių peržiūra | Darbuotojo | Dalis: „Dalies duomenys“ | Darbuotojas: „Dalies duomenys“ |
| Dalies poreikio prognozavimas | Autom. funkcijų | **Laikmatis**: „Paleidimo signalas“; Dalis: „Dalies likučio duomenys“; Uzsakymas: „Užsakymų istorija“ | Dalis: „Prognozuojamas kiekis“; DaliesPrognoze: „Dalies poreikio prognozė“ (Vadybininkui srauto nėra – P19) |

### Kristupas Paulauskas
| Funkcija | DSD | Skaito | Rašo / siunčia |
|---|---|---|---|
| Prisijungimas | Vizitų ir IS naud. | IS naudotojas: „Prisijungimo duomenys“ | Naudotojas: „Prisijungimo duomenys“ (kryptis – P73) |
| Užsakymo sukūrimas | Vadybininko | Vadybininkas: „Užsakymo duomenys“ (Vizitas, Paslauga, Dalis – trūksta, P72) | Uzsakymas: „Užsakymo duomenys“ |
| Automatinis mechaniko priskyrimas | Vadybininko | Meistras: „Meistrų užimtumo duomenys“; Vadybininkas: „Pasirinktas meistras“ | Vadybininkas: „Siūlomas meistras“; Uzsakymas: „Pasirinktas meistras“ |
| Darbuotojo sukūrimas | Vadybininko | Vadybininkas: „Darbuotojo duomenys“ | Naudotojas: „Darbuotojo duomenys“ |
| Darbuotojo duomenų redagavimas | Vadybininko | Naudotojas: „Pradiniai darbuotojo duomenys“; Vadybininkas: „Nauji darbuotojo duomenys“ | Naudotojas: nauji; Vadybininkas: pradiniai |
| Darbuotojo duomenų peržiūra | Vadybininko | Naudotojas: „Darbuotojo duomenys“ | Vadybininkas: „Darbuotojo duomenys“ |

### Lukas Dargevičius
| Funkcija | DSD | Skaito | Rašo / siunčia |
|---|---|---|---|
| Paskyros redagavimas | Vizitų ir IS naud. | Naudotojas: „Pradiniai paskyros duomenys“; Vizitų naudotojas: „Nauji paskyros duomenys“ | Naudotojas: nauji; Vizitų naudotojas: pradiniai |
| Paskyros šalinimas | Vizitų ir IS naud. | Vizitų naudotojas: „Paskyros duomenys“ | Naudotojas: „Paskyros duomenys“ (pašalinimas) |
| Vizito sukūrimas | Vizitų ir IS naud. | Vizitų naudotojas: „Vizito duomenys“ (Automobilis – trūksta, P55) | Vizitas: „Vizito duomenys“ |
| Vizito peržiūra | Vizitų ir IS naud. | Vizitas: „Vizito duomenys“ | Vizitų naudotojas: „Vizito duomenys“ |
| Vizito redagavimas | Vizitų ir IS naud. | Vizitas: pradiniai; Vizitų naudotojas: „Nauji vizito duomenys“ | Vizitas: nauji; Vizitų naudotojas: pradiniai |
| Sąskaitos apmokėjimas | Autom. funkcijų | Klientas: „Apmokėjimo duomenys“ | Saskaita, Mokejimas, **Stripe**: „Apmokėjimo duomenys“ |

### Viltė Gluoksnytė
| Funkcija | DSD | Skaito | Rašo / siunčia |
|---|---|---|---|
| Automobilio sukūrimas | Vizitų ir IS naud. | Vizitų naudotojas: „VIN“; **VIN išorinė sistema**: „Automobilio duomenys“ | VIN išorinė sistema: „VIN“; Automobilis: „Automobilio duomenys“ |
| Automobilio peržiūra | Vizitų ir IS naud. | Automobilis: „Automobilio duomenys“ | IS naudotojas: „Automobilio duomenys“ |
| Dalies įvedimas | Vadybininko | Vadybininkas: „Dalies duomenys“ | Dalis: „Dalies duomenys“ |
| Dalies likučio redagavimas | Darbuotojo | Dalis: „Pradiniai dalies duomenys“; Darbuotojas: „Nauji dalies duomenys“ | Dalis: nauji; Darbuotojas: pradiniai |
| El. laiškų siuntimas kliento informavimui | – | DSD atskiro proceso nėra – laišką siunčia „Užsakymo redagavimas“ (P39) | – |

### Gustas Šadbaras
| Funkcija | DSD | Skaito | Rašo / siunčia |
|---|---|---|---|
| Paslaugos sukūrimas | Vadybininko | Vadybininkas: „Paslaugos duomenys“ | Paslauga: „Paslaugos duomenys“ |
| Paslaugos redagavimas | Vadybininko | Paslauga: pradiniai; Vadybininkas: „Nauji paslaugos duomenys“ | Paslauga: nauji; Vadybininkas: pradiniai |
| Paslaugos peržiūra | Vadybininko | Paslauga: „Paslaugos duomenys“ | Vadybininkas: „Paslaugos duomenys“ |
| Užsakymo peržiūra | Darbuotojo | Uzsakymas: „Užsakymo duomenys“ | Darbuotojas: „Užsakymo duomenys“ |
| Užsakymo redagavimas | Darbuotojo | Uzsakymas: pradiniai; Darbuotojas: „Nauji užsakymo duomenys“ | Uzsakymas: nauji; Darbuotojas: pradiniai; **El. pašto serveris**: „Pranešimo laiškas“ (kai būsena → „atliktas“) |
| Automobilio VIN patikrinimas | – | – (DSD procese „Automobilio sukūrimas“) | – |

## Išorinių sistemų integracijos (vienintelės leidžiamos)

| Sistema | Kada kviečiama | Ką siunčia / gauna | Atsakingas | Kodas |
|---|---|---|---|---|
| VIN išorinė sistema | „Sukurti automobilį“ pateikus formą | VIN → automobilio duomenys arba klaida | Viltė + Gustas | `apps/vehicles/vin_client.py` (NHTSA vPIC, `VIN_SISTEMOS_URL`) |
| Stripe | „Apmokėti sąskaitą“ (lėšų nurašymas), „Redaguoti sąskaitą“ (sumos atnaujinimas) | mokėjimo duomenys → patvirtinimas / klaida | Lukas, Martynas | `apps/billing/stripe_client.py` |
| El. pašto serveris | „Redaguoti užsakymą“ po sėkmingo išsaugojimo, kai būsena pakeista į „atliktas“ | pranešimo laiškas automobilio savininkui | Gustas + Viltė | `apps/orders/notifications.py` (`informuoti_klienta`); SMTP per `EMAIL_HOST` |
| Laikmatis | kas valandą | paleidimo signalas prognozavimui | Martynas | `manage.py prognozuoti_dalis --laikmatis` (compose `laikmatis`) |

Integracijas kapsuliuoti atskiruose moduliuose, kad testuose jas būtų galima pakeisti netikromis (mock).
