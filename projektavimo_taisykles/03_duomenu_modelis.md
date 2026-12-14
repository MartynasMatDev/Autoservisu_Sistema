# 03. Duomenų modelis

Šaltiniai: modelio „Esybių klasių diagrama“ (paketas „2 Esybių klasės“), SQL diagrama (paketas
„7 Duomenų bazės schema / **EsybiuKlases**“) ir iš jos sugeneruotas `DB/script.ddl`. Senoji schema
„7 … / DB / 2 Esybių klasės“ – nebenaudojama (`06_…` P67). Atsakingas – pagal spalvą esybių diagramoje.

**DB kūrimas:** domeno lentelės kuriamos **iš `DB/script.ddl`**, ne Django migracijomis (`migrate` pirma paleidžia
DDL – `apps/main/db_schema.py`). Visi domeno modeliai – `managed = False` su `db_table` / `db_column` pagal DDL.
Pakeitus DDL: pakeisti `DB/script.ddl`, pataisyti modelius, perkurti DB (`docker compose down -v`).

**Taisyklės:**
- Django modeliai turi atitikti šias esybes. Naujų esybių ar laukų **nepridėti** be komandos sprendimo; suprojektuotų – neišmesti.
- Esybių diagramoje visų atributų kardinalumas `[1]`, todėl **privalomumą nustato DDL** (`NOT NULL` / `CHECK`).
- Tipų atitikmenys (esybių diagramoje – UML tipai): `String` → `CharField` / `TextField`; `Integer` → `IntegerField` /
  `PositiveIntegerField`; `Real` (pinigai, DDL `numeric(10,2)`) → `DecimalField(max_digits=10, decimal_places=2)`;
  `Date` → `DateField`; `Time` → `TimeField`; `Boolean` → `BooleanField`; enumeracija → `CharField(choices=…)` su DDL `CHECK`.

## Esybės pagal atsakingus narius

| Esybė | Atsakingas | Django modelis |
|---|---|---|
| Naudotojas | Kristupas | `accounts.Naudotojas` (`AUTH_USER_MODEL`, DDL lentelė `Naudotojas`) |
| Meistras | Kristupas | `accounts.Meistras` (proxy, `typeSelector = 'Meistras'`) |
| Klientas | Martynas | `accounts.Klientas` (proxy, `typeSelector = 'Klientas'`) |
| Vadybininkas | Lukas | `accounts.Vadybininkas` (proxy, `typeSelector = 'Vadybininkas'`) |
| Automobilis | Viltė | `vehicles.Automobilis` |
| Vizitas | Lukas | `vehicles.Vizitas` |
| Paslauga | Gustas | `services.Paslauga` |
| Uzsakymas | Gustas | `orders.Uzsakymas` |
| UzsakymoDalis | Gustas / Viltė | `orders.UzsakymoDalis` |
| Dalis | Viltė | `inventory.Dalis` |
| DaliesPrognoze | Martynas | `inventory.DaliesPrognoze` |
| Saskaita | Martynas | `billing.Saskaita` |
| Mokejimas | Lukas | `billing.Mokejimas` |

## Atributai

### Naudotojas (abstrakti bazė; paveldi Klientas, Vadybininkas, Meistras)
| Atributas | Modelyje | Privalomas (DDL) | Kode |
|---|---|:-:|---|
| vardas | String | ✅ | `first_name` |
| pavarde | String | ✅ | `last_name` |
| elPastas | String | ✅ | `email` (registruojant – unikalus) |
| prisijungimoVardas | String | ✅ | `username` (unikalus formose) |
| slaptazodis | String | ✅ | `password` (Django hash) |
| sukurimoData | Date | ✅ | `sukurimo_data` |
| *typeSelector* | tik DDL | ✅ | `tipas` – rolė (`Klientas` / `Vadybininkas` / `Meistras`); `apps/main/roles.py` |

Visų rolių laukai – toje pačioje lentelėje (DB NULL), rolei privalomus tikrina DDL `CHECK` ir rolės formos.

### Klientas
| Atributas | Modelyje | Privalomas | Kode |
|---|---|:-:|---|
| adresas | String | ✅ (CHECK) | `adresas` |
| sutinkaGautiPranesimus | Boolean, default false | ✅ (CHECK) | `sutinka_gauti_pranesimus` |

### Vadybininkas
| Atributas | Modelyje | Privalomas | Kode |
|---|---|:-:|---|
| idarbinimoData | Date | ✅ (CHECK) | `idarbinimo_data` |
| atlyginimas | Real | ✅ (CHECK) | `atlyginimas` (Decimal) |
| darboTelefonas | String | ✅ (CHECK) | `darbo_telefonas` |

### Meistras
| Atributas | Modelyje | Privalomas | Kode |
|---|---|:-:|---|
| kvalifikacija | String | ✅ (CHECK) | `kvalifikacija` |
| darboStazas | Integer, default 0 | ✅ (CHECK) | `darbo_stazas` |
| valandinisIkainis | Real | ✅ (CHECK) | `valandinis_ikainis` (Decimal) |
| idarbinimoData | Date | ✅ (DDL be CHECK – P15) | `idarbinimo_data` (forma – privalomas) |
| maxUzsakymuSkaicius | Integer, default 3 | ✅ (CHECK) | `max_uzsakymu_skaicius` |
| uzimtas | Boolean, default false | ✅ (CHECK) | `uzimtas` (atnaujina priskyrimas) |

### Automobilis
| Atributas | Modelyje | Privalomas | Kode |
|---|---|:-:|---|
| vin | String (DDL `varchar(17)`) | ✅ | `vin` (unikalus) |
| valstybinisNr | String (DDL `varchar(10)`) | ✅ | `valstybinis_nr` |
| marke | String | ✅ | `marke` |
| modelis | String | ✅ | `modelis` |
| pagaminimoMetai | Integer (DDL `smallint`) | ❌ | `pagaminimo_metai` |
| rida | Integer | ❌ | `rida` |
| kuroTipas | String | ❌ | `kuro_tipas` (pasirinkimai) |
| vinPatikrintas | Boolean, default false | ✅ | `vin_patikrintas` |

### Vizitas
| Atributas | Modelyje | Privalomas | Kode |
|---|---|:-:|---|
| data | Date | ✅ | `data` |
| laikas | Time | ✅ | `laikas` (`TimeField`) |
| problemosAprasymas | String | ❌ | `problemos_aprasymas` |
| busena | VizitoBusena | ✅ | `busena`: `suplanuotas` (numatyta), `patvirtintas`, `atliktas`, `atsauktas` |
| sukurimoData | Date | ✅ | `sukurimo_data` |

### Paslauga
| Atributas | Modelyje | Privalomas (DDL) | Kode |
|---|---|:-:|---|
| pavadinimas | String | ✅ | `pavadinimas` |
| aprasymas | String | ❌ | `aprasymas` |
| kaina | Real | ✅ | `kaina` (Decimal) |
| trukmeValandomis | Real, default 1 | ✅ | `trukme_valandomis` |
| reikalingaKvalifikacija | String | ❌ | `reikalinga_kvalifikacija` |

### Uzsakymas
| Atributas | Modelyje | Privalomas | Kode |
|---|---|:-:|---|
| sukurimoData | Date | ✅ | `sukurimo_data` |
| planuojamaPabaigosData | Date | ❌ | `planuojama_pabaigos_data` |
| busena | UzsakymoBusena | ✅ | `busena`: `naujas` (numatyta), `vykdomas`, `laukiaDaliu`, `atliktas` |
| bendraKaina | Real, default 0 | ✅ | `bendra_kaina` (Decimal, **su PVM**) |
| pastaba | String | ❌ | `pastaba` |

### UzsakymoDalis
| Atributas | Modelyje | Privalomas | Kode |
|---|---|:-:|---|
| kiekis | Integer, default 1 | ✅ | `kiekis` (≥ 1) |

Pirminis raktas – pora (dalis, užsakymas). Naudoja „Sukurti užsakymą“ (pasirinktos dalys), „Peržiūrėti / Redaguoti
užsakymą“, „Prognozuoti dalies poreikį“ (sunaudojimo istorija).

### Dalis
| Atributas | Modelyje | Privalomas | Kode |
|---|---|:-:|---|
| pavadinimas | String | ✅ | `pavadinimas` |
| gamintojas | String | ❌ | `gamintojas` |
| katalogoNr | String (DDL `varchar(50)`) | ✅ | `katalogo_nr` – „dalies kodas“, unikalus |
| kaina | Real | ✅ | `kaina` (Decimal) |
| likutis | Integer, default 0 | ✅ | `likutis` |
| minimalusLikutis | Integer, default 0 | ✅ | `minimalus_likutis` |
| prognozuojamasPoreikis | Integer | ❌ | `prognozuojamas_poreikis` – rašo tik prognozavimas; `None` = neprognozuota / trūksta duomenų |
| vieta | String | ❌ | `vieta` |

### DaliesPrognoze
| Atributas | Modelyje | Privalomas | Kode |
|---|---|:-:|---|
| data | Date | ✅ | `data` (per dieną – viena dalies prognozė) |
| kiekis | Integer, default 0 | ✅ | `kiekis` (poreikis 4 savaitėms) |
| patikimumas | DDL `numeric(4,3)` | ✅ | `patikimumas` (0–1, Decimal) |
| pakankaDuomenu | Boolean, default true | ✅ | `pakanka_duomenu` (`False` = prognozei trūksta duomenų) |

### Saskaita
| Atributas | Modelyje | Privalomas | Kode |
|---|---|:-:|---|
| israsymoData | Date | ✅ | `israsymo_data` |
| apmokejimoTerminas | Date | ✅ | `apmokejimo_terminas` |
| suma | Real | ✅ | `suma` (be PVM) |
| pvmSuma | Real | ✅ | `pvm_suma` |
| busena | SaskaitosBusena | ✅ | `busena`: `neapmoketa` (numatyta), `apmoketa` |
| apmokejimoData | Date | ❌ | `apmokejimo_data` |

Stripe mokėjimo ID sąskaitoje **nesaugomas** (P17) – `Saskaita.stripe_mokejimo_id` yra savybė, imama iš paskutinio
Mokėjimo su `stripe_id` (žr. `06_…` P69).

### Mokejimas
| Atributas | Modelyje | Privalomas | Kode |
|---|---|:-:|---|
| data | Date | ✅ | `data` |
| suma | Real | ✅ | `suma` |
| budas | String (DDL `varchar(30)`) | ✅ | `budas` |
| stripeId | String | ❌ | `stripe_id` |

## Ryšiai

| Ryšys (pavadinimas diagramoje) | Kardinalumas | DB (`DB/script.ddl`) | Kode |
|---|---|---|---|
| Klientas — **iveda** — Automobilis | 1 — 0..* | `fk_Klientas` NOT NULL | `Automobilis.savininkas` |
| Vadybininkas — **registruoja** — Automobilis | 0..1 — 0..* | `fk_Vadybininkas` NULL | `Automobilis.vadybininkas` (`editable=False`) |
| Automobilis — **turi** — Vizitas | 1 — 0..* | `fk_Automobilis` NOT NULL | `Vizitas.automobilis` |
| Vadybininkas — **sukuria** — Vizitas | 0..1 — 0..* | `fk_Vadybininkas` NULL | `Vizitas.vadybininkas` (`editable=False`) |
| Vizitas — **itrauktas** — Uzsakymas | 1 — 0..1 | `fk_Vizitas` NOT NULL UNIQUE | `Uzsakymas.vizitas` (OneToOne) |
| Paslauga — **itraukia** — Uzsakymas | 1..* — 0..* | lentelė `UzsakymoPaslauga` | `Uzsakymas.paslaugos` (M2M; ≥ 1 paslauga) |
| Uzsakymas — **naudoja** — UzsakymoDalis — **yra** — Dalis | 1 — 0..* — 1 | lentelė `UzsakymoDalis` | `Uzsakymas.dalys` (through) |
| Vadybininkas — **prideda** — Uzsakymas | 1 — 0..* | `fk_Vadybininkas` NOT NULL | `Uzsakymas.vadybininkas` |
| Meistras — **redaguoja** — Uzsakymas | 0..1 — 0..* | `fk_Meistras` NULL | `Uzsakymas.meistras` (kol nepriskirtas – NULL) |
| Uzsakymas — **apmokestinamas** — Saskaita | 1 — 0..1 | `fk_Uzsakymas` NOT NULL UNIQUE | `Saskaita.uzsakymas` (OneToOne) |
| Vadybininkas — **israso** — Saskaita | 1 — 0..* | `fk_Vadybininkas` NOT NULL | `Saskaita.vadybininkas` |
| Saskaita — **apmokama** — Mokejimas | 1 — 0..* | `fk_Saskaita` NOT NULL | `Mokejimas.saskaita` |
| Dalis — **gauna** — DaliesPrognoze | 1 — 0..* | `fk_Dalis` NOT NULL | `DaliesPrognoze.dalis` |
| Vadybininkas — **kuria** — Paslauga | 1 — 0..* | `fk_Vadybininkas` NOT NULL | `Paslauga.vadybininkas` (`editable=False`, nustato vaizdas) |
| Vadybininkas — **inventorizuoja** — Dalis | 1 — 0..* | `fk_Vadybininkas` NOT NULL | `Dalis.vadybininkas` (`editable=False`, nustato vaizdas) |
| Vadybininkas — **administruoja** — Meistras | 1 — 0..* | `Naudotojas.fk_Vadybininkas` NULL | `Naudotojas.administruojantis_vadybininkas` |

Pastabos:
- **Automobilis užsakymui** – per vizitą: `uzsakymas.vizitas.automobilis` (savybė `uzsakymas.automobilis`).
- **Klientas vizitui / užsakymui / sąskaitai** – per automobilį: `vizitas.automobilis.savininkas`
  (filtruoti `automobilis__savininkas=...`). Tiesioginio ryšio Klientas — Vizitas nėra.

## Įgyvendinimo susitarimai

- **PVM:** užsakymo `bendra_kaina` – su PVM. Sąskaitos `suma = bendra_kaina / (1 + PVM_TARIFAS)`, `pvm_suma` = skirtumas
  (`apps/billing/models.py::israsyti_sumas`; `PVM_TARIFAS = 0.21` nustatymuose).
- **Prognozė:** `Dalis.prognozuojamas_poreikis` – poreikis artimiausioms 4 savaitėms. Algoritmas – `apps/inventory/prognozes_modeliai.py`:
  poreikio klasifikacija (Syntetos–Boylan ADI / CV²), modeliai SVV, Holt'o slopinamo trendo glodinimas, tiesinė regresija,
  TSB; parametrų tinklelio paieška; atgalinis testavimas; ansamblis su svoriais ∝ 1/MAE; patikimumas = 1 − WAPE.
- **Pranešimas vadybininkui** (prognozavimas) – atskiros esybės nėra: rodomas Dalių sąrašo lange (dalys, kurių
  `likutis < prognozuojamas_poreikis`) ir išvedamas Laikmačio žurnale.
- **Būsenos** – pagal enumeracijas ir DDL `CHECK` (reikšmės mažosiomis, kaip DDL). Kas keičia vizito būsenas – `06_…` P66.
- **Dalies likutis** užsakyme – kode mažinamas, projekte nesuprojektuota (`06_…` P70).

## Ko modelyje NĖRA (nekurti be sprendimo)

Sąskaitos numerio (`saskaitos_nr` – sąskaita identifikuojama `#pk`), Stripe ID sąskaitoje, pranešimų lentelės, tiekėjų,
automobilio istorijos, administratoriaus profilio, slaptažodžio atkūrimo.
