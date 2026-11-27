# Info2 – mobilná aplikácia Info Designer

Klikateľný prototyp mobilnej aplikácie modulu **Info Designer** platformy Wertyz (EMLines). Info2 je webová aplikácia pre telefón: otvára sa v prehliadači a dá sa pridať na plochu ako aplikácia s vlastnou ikonou.

Info2 vychádza z desktopovej verzie **Info Designer B v53**. Používa jej dáta, roly a oprávnenia, priradenia aj náhľady snímok. Nanovo je len rozhranie pre telefón. Na telefóne sa otvorí Info2, na počítači a tablete desktopová verzia.

- **Verzia:** číslo je v `zdroje/verzia.txt` (teraz 1), čas zostavenia dopĺňa `build.py`. Obe vidno v aplikácii vo Viac úplne dole a na úvodnej stránke.
- **Jazyk rozhrania:** slovenčina.
- **Veľkosť:** navrhnuté pre telefón 390 × 844 px; na širšej obrazovke sa aplikácia zobrazí v strede.

## Čo aplikácia vie

**Režim aplikácie** (Viac › Nastavenia › Režim aplikácie; pri prvom spustení sa aplikácia opýta):

| | Jednoduchý | Úplný |
|---|---|---|
| Určený na | rýchle úkony v teréne | všetko ako v počítači |
| Spodná lišta | Domov, Playlisty, Miesta, Viac | Domov, Obsah, Miesta, Správy, Viac |
| Playlisty | úpravy: poradie, trvanie, fotka, snímka zo zoznamu, zverejnenie | aj vytvorenie, kópia, predvolený, mazanie |
| Snímky a rozloženia | úprava snímky z playlistu | tvorba snímok a rozložení, mazanie |
| Správy | rýchla správa na Domove, história vo Viac | záložka Správy |
| Galéria | vo Viac, nahrávanie | aj presun do priečinka a mazanie |
| Skupiny miest | prezeranie | aj tvorba a úpravy |
| Zvuky, nastavenia systému | – | áno |

Režim nemení oprávnenia, tie vždy určuje rola. Funkcia z úplného režimu v jednoduchom ukáže „Toto je v úplnom režime“ s tlačidlom na prepnutie.

**Vzhľad** (Viac › Nastavenia › Vzhľad): Svetlý, Tmavý alebo Podľa telefónu. Náhľady displejov ostávajú v oboch vzhľadoch také, ako vyzerá skutočný displej.

**AI asistent** je tlačidlo „AI“ v hlavičke každej obrazovky. Pozná obrazovku, z ktorej ste ho otvorili, a ponúkne k nej otázky. Tlačidlom **+** priložíte fotku, video alebo súbor (najviac 10 súborov, každý do 100 MB); asistent ich nahrá do galérie, pridá ako snímky do playlistu alebo z dokumentu navrhne text správy. **Nový chat** v hlavičke panela vymaže konverzáciu aj prílohy. V prototype asistent odpovedá z ukážkových údajov podľa kľúčových slov, nie jazykovým modelom.

**Ďalej:** rýchla správa (komu, hotové texty, priorita, poloha na obrazovke, platnosť s kolieskami času, náhľad), zverejnenie obsahu (čo, kde, kedy), miesta so zoznamom a mapou Slovenska, detail miesta, schvaľovanie zmien playlistu a obsahu partnerov, zvuky a hlásenia, nastavenia (AI, zdroje dát, cloud, zdieľanie, oprávnenia, zariadenia, zvuk), hľadanie, prepnutie účtu, spodná lišta je vždy viditeľná.

**Ukážkové účty** (Viac › Prepnúť účet):

| Účet | Rola | Čo smie |
|---|---|---|
| Miroslav Heglas | Administrátor | všetko vrátane zdrojov dát a oprávnení |
| Ján Varga | Moderátor | skladá playlisty, zverejňuje, schvaľuje |
| Katarína Tóth | Editor (14 miest) | upravuje snímky; zmeny bežiaceho playlistu posiela na schválenie |
| Martin Polák | Dispečer (6 miest) | pozerá obsah a posiela správy |
| Lucia Horváth | Pozorovateľ (3 miesta) | len prezerá |
| Mesto Riečany | Partner | vkladá obsah do svojej plochy a posiela ho na schválenie |

Ide o prototyp na odsúhlasenie návrhu, nie o produkčnú aplikáciu. Údaje sú ukážkové a držia sa len v pamäti prehliadača, po obnovení stránky sa vrátia na začiatok (zapamätá sa len režim a vzhľad). Odoslanie na zariadenia je simulované.

## Spustenie

**Na GitHub Pages:**
1. Nahrajte obsah tohto priečinka do repozitára (napríklad `Info2`).
2. V repozitári otvorte Settings › Pages.
3. V časti „Build and deployment“ nastavte Source na „Deploy from a branch“, vetvu `main` a priečinok `/ (root)`.
4. Po minúte bude aplikácia na adrese `https://<účet>.github.io/Info2/`.

Úvodná stránka `index.html` ukáže aplikáciu v rámčeku telefónu s popisom. V telefóne sa úvodná stránka sama prepne do aplikácie (`app/`). Ak chcete úvodnú stránku vidieť aj v telefóne, pridajte k adrese `#nahlad`.

**Lokálne:**

```
python3 -m http.server 8000
```

Potom otvorte http://localhost:8000/. Samotná aplikácia `app/index.html` je jeden súbor a otvorí sa aj dvojklikom, ikona na plochu a kontrola novej verzie však fungujú len cez webový server.

Aplikácia pri behu potrebuje internet len na písmo Source Sans 3 z Google Fonts. Bez neho sa použije systémové písmo.

## Obsah repozitára

```
index.html                 úvodná stránka: telefón s aplikáciou, režimy, účty, návod na plochu
.nojekyll                  GitHub Pages súbory nespracúva (zverejní ich tak, ako sú)
app/                       samotná aplikácia
  index.html               celá aplikácia v jednom súbore (generuje zdroje/build.py)
  manifest.json            údaje pre pridanie na plochu telefónu (názov Info2, ikony, farby)
  version.json             číslo verzie a čas zostavenia – podľa neho telefón spozná novú verziu
  ikony/                   ikona Info2: favicon, iPhone, Android (aj maskable)
zdroje/
  verzia.txt               číslo verzie
  build.py                 poskladá app/index.html, app/version.json a verziu na úvodnej stránke
  extrahuj_desktop.py      prevezme logiku z novej verzie desktopu Info Designer B
  aplikacia/               mobilné rozhranie Info2
    m.css                  štýly (identita Wertyz, svetlý a tmavý vzhľad)
    m_core.js              navigácia, hlavička, spodná lišta, panely, spoločné prvky
    m_mode.js              režim aplikácie (jednoduchý / úplný)
    m_home.js              Domov, Teraz sa zobrazuje, Miesta a mapa, Detail miesta, Skupiny, Zverejniť obsah
    m_content.js           Obsah: playlisty, snímky, rozloženia, galéria a ich editory
    m_msg.js               Správy a Rýchla správa
    m_ai.js                AI asistent, prílohy, Nový chat
    m_more.js              Viac, Schvaľovanie, Zvuky, Nastavenia, hľadanie, spustenie
    ver.js                 kontrola novej verzie v telefóne
  desktop/                 logika a dáta desktopu Info Designer B v53 (bez zmeny)
    blk00.js … blk20.js    vložené skripty desktopu okrem rámu Wertyz a spustenia
    nahlady.css            štýly náhľadov displeja z desktopu
  vendor/
    vue.global.prod.js     Vue 3.4.21
    LICENSE-vue.txt        licencia Vue (MIT)
  ikona/
    ikona.svg              ikona so zaoblenými rohmi (favicon, Android, úvodná stránka)
    ikona-plna.svg         ikona na celú plochu – iPhone (180 px) a Android maskable
```

## Úpravy a zostavenie

1. Upravte súbory v `zdroje/aplikacia/`.
2. Z koreňa repozitára spustite (Python 3, bez ďalších balíkov):

```
python3 zdroje/build.py
```

Prepíše `app/index.html`, `app/version.json` a verziu na úvodnej stránke.

**Nová verzia desktopu:** keď príde nová verzia Info Designer B, prevezmite jej logiku a dáta:

```
python3 zdroje/extrahuj_desktop.py cesta/InfoDesigner_B_vXX.html
python3 zdroje/build.py
```

Skript uloží všetky vložené skripty desktopu okrem posledného (rám Wertyz a spustenie desktopu) do `zdroje/desktop/`. Štýly náhľadov `nahlady.css` neobnovuje – vyberajú sa v prehliadači z vykreslených náhľadov, treba ich obnoviť len vtedy, keď desktop mení vzhľad typov sekcií.

**Ikona:** zdroj je v `zdroje/ikona/`. Znak „i²“ nadväzuje na „i“ z ikony predchádzajúceho mobilného prototypu, tyrkysová „2“ označuje Info Designer 2 a spodný tyrkysový pás je akcent Wertyz. PNG v `app/ikony/` sa vytvoria napríklad nástrojom rsvg-convert:

```
rsvg-convert -w 512 -h 512 zdroje/ikona/ikona.svg -o app/ikony/ikona-512.png
rsvg-convert -w 192 -h 192 zdroje/ikona/ikona.svg -o app/ikony/ikona-192.png
rsvg-convert -w 32 -h 32 zdroje/ikona/ikona.svg -o app/ikony/ikona-32.png
rsvg-convert -w 180 -h 180 zdroje/ikona/ikona-plna.svg -o app/ikony/apple-touch-icon.png
rsvg-convert -w 512 -h 512 zdroje/ikona/ikona-plna.svg -o app/ikony/ikona-maskable-512.png
rsvg-convert -w 192 -h 192 zdroje/ikona/ikona-plna.svg -o app/ikony/ikona-maskable-192.png
```

## Nová verzia v telefóne

Prehliadač v telefóne má stránku uloženú v pamäti (GitHub Pages to povoľuje na 10 minút) a pri návrate do karty ju zo servera znova nesťahuje. Aplikácia si preto novú verziu stráži sama: pri otvorení a pri každom návrate do karty stiahne malý súbor `app/version.json` a porovná ho s časom zostavenia. Ak je na serveri novšia verzia, stiahne aplikáciu nanovo a načíta ju; ak sa to ani na druhý pokus nepodarí, ukáže oznam s tlačidlom Načítať. Rozpracovaný stav prototypu sa pri tom stratí, rovnako ako pri ručnom obnovení.

Pri vydaní novej verzie zvýšte číslo v `zdroje/verzia.txt`, spustite `python3 zdroje/build.py` a nahrajte všetky zmenené súbory vrátane `app/version.json`.

## Ikona na ploche telefónu

- **Android** (Chrome, Edge, Samsung Internet): otvorte aplikáciu, v ponuke prehliadača (⋮ alebo ☰) zvoľte „Pridať na plochu“ alebo „Inštalovať aplikáciu“.
- **iPhone** (Safari): otvorte aplikáciu, ťuknite na Zdieľať › „Pridať na plochu“.

Po spustení z plochy sa aplikácia otvorí bez panela prehliadača a s názvom Info2. Ak ste mali na ploche staršiu ikonu, odstráňte ju a pridajte znova.

## Licencie

Kód Vue (MIT) je v `zdroje/vendor/` s licenciou. Logika a dáta desktopu v `zdroje/desktop/` pochádzajú z prototypu Info Designer B (Wertyz, EMLines). Odporúčame **súkromný repozitár**.
