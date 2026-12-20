# Vintage Story – suomenkielinen käännös: suunnitelma

Päivitetty 2026-12-20. Pelin versio koneella: **1.22.7** (Flatpak).

## 1. Nykytila (mitattu koneelta)

| | Määrä |
|---|---|
| Englanninkielisiä merkkijonoja (`assets/game/lang/en.json`) | 16 129 avainta, noin 104 000 sanaa |
| Käännetty `fi.json`:ssä | 7 777 avainta (48 %) |
| Puuttuu | **8 352 avainta, noin 70 000 sanaa** |
| Käännetty, mutta sama kuin englanniksi | 167 |
| `fi.json`:ssä vanhentuneita avaimia | 4 |
| Paikkamerkkivirheet (`{0}`, `{1}` …) olemassa olevissa | 0 |

- Pelin kielivalikossa suomi näkyy nimellä **"Viimeistely"** (Finnish → *finish* käännetty väärin) ja merkinnällä "34 % complete".
- Laatuongelmia näkyy jo pistokokeissa, esim. *"Basilika nippu"* (pitäisi olla *Basilikanippu*).
- Puuttuvat kategorioittain: `item` 2006, `block` 1535, `clutter` 588, `dialogue` 553, `itemdesc` 371, `meal`/`pie` 329, `skinpart` 169, `worldconfig` 118, `lore` 103, `handbook` 97 …
- Kaikki pelin tekstit ovat `game`-domainissa (`survival`- ja `creative`-domaineilla ei ole omia lang-tiedostoja).
- Asennetuista 25 modista vain yhdellä (fastmap) on `fi.json`. Muut näkyvät englanniksi, vaikka peli olisi suomeksi.

## 2. Miten käännökset toimivat

**Lang-tiedostot** ovat JSON-tiedostoja polussa `assets/<domain>/lang/<kielikoodi>.json`, avain–arvo-pareina. Avaimissa voi olla jokerimerkkejä (`block-lantern-small-*-silver`). Arvoissa on paikkamerkkejä (`{0}`), rivinvaihtoja (`\n`) ja VTML-muotoilua (`<font>`, `<a href>`, `<strong>`), joiden pitää säilyä ennallaan.

**Tiedostot yhdistetään.** Modit toimittavat osittaisia `assets/game/lang/en.json`-tiedostoja (esim. SmithingPlus: 16 riviä), eivätkä ne korvaa pelin koko tiedostoa. Siksi oma modi voi tuoda pelkät puuttuvat tai korjatut avaimet. *Vielä varmistettava pelissä:* voittaako modin arvo pelin oman `fi.json`:n arvon samalle avaimelle.

**Viralliset käännökset** tehdään Crowdinissa:
- peli: https://crowdin.com/project/vintage-story-game (pelkkä tili riittää osallistumiseen)
- modit: https://crowdin.com/project/vintage-story-mods (yhteisön modikäännökset, joita BetterTranslations-modi jakaa)

## 3. Toteutusvaihtoehdot

| | A. Vain Crowdin | B. Oma käännösmodi | **C. Modi + Crowdin (suositus)** |
|---|---|---|---|
| Kenelle | Kaikille pelaajille | Itselle (ja ModDB:hen, jos julkaistaan) | Molemmille |
| Nopeus | Hidas: odotetaan oikolukijan hyväksyntää ja pelin julkaisua | Heti pelattavissa | Heti, ja myöhemmin virallinen |
| Työkalut | Crowdinin selaineditori, ei massatuontia ilman oikeuksia | Omat skriptit ja tekoälykäännös erissä | Skriptit tuottavat molemmat |
| Modien tekstit | Vain mods-projektin kautta | Kyllä, samaan modiin | Kyllä |
| Riski | Vähäinen | Pelin päivitys voi muuttaa avaimia (hoidetaan diff-skriptillä) | Kuten B |

**Suositus: C.** Käännetään työkaluilla omaksi content-modiksi, jota voi pelata ja testata saman tien. Valmiit ja pelissä tarkistetut käännökset viedään sitten Crowdiniin, jolloin ne päätyvät peliin kaikille. Konekäännöstä ei kannata kipata Crowdiniin sellaisenaan, vaan ensin oikoluetaan ja testataan.

## 4. Projektin rakenne

```
VintageStorySuomi/
├── SUUNNITELMA.md
├── sanasto.md                    # termit: knapping, clay forming, temporal stability …
├── tools/
│   ├── extract.py                # en vs fi -diff → työjono (puuttuvat, samat kuin en, vanhentuneet)
│   ├── chunk.py                  # jakaa työjonon ~150 avaimen eriin prefiksin mukaan
│   ├── validate.py               # JSON, paikkamerkit, VTML-tagit, \n, pituusvaroitukset, sanastotarkistus
│   ├── merge.py                  # kokoaa erät → mod/assets/…/lang/fi.json
│   └── build.sh                  # zip + kopio/symlinkki Mods-kansioon
├── work/                         # erät: work/game/item-001.json …
└── mod/
    ├── modinfo.json              # type: "content", modid: "suomikaannos"
    └── assets/
        ├── game/lang/fi.json     # puuttuvat + korjatut pelin tekstit
        └── <modid>/lang/fi.json  # asennettujen modien käännökset
```

Testiasennuksen polku (Flatpak): `~/.var/app/at.vintagestory.VintageStory/config/VintagestoryData/Mods/`. Huom: `~/.config/VintagestoryData/Mods` on vanha kopio, jota Flatpak-peli ei käytä.

## 5. Vaiheet

**Vaihe 0 – Pohja (½ päivää)**
- `git init`, skriptit `extract.py` ja `validate.py`, tyhjä modi.
- Testataan pelissä, että modi lataa ja ohittaa yhden avaimen (esim. kielen nimi "Viimeistely" → "Suomi", jos se onnistuu lang-tiedostolla; muuten vain jokin valikkoteksti).

**Vaihe 1 – Sanasto (½ päivää)**
- Kerätään ~150 toistuvaa pelitermiä (materiaalit, kivilajit, metallit, mekaniikat, käyttöliittymä) ja lukitaan suomennokset `sanasto.md`:hen. Pohjana käytetään nykyisen `fi.json`:n vakiintuneita ratkaisuja ja suomen kivi- ja kasvinimistöä.
- Ennen kääntämistä sinä hyväksyt sanaston, koska se ratkaisee yhtenäisyyden.

**Vaihe 2 – Pilotti: käyttöliittymä**
- Valikot, asetukset (`setting-*`), `worldconfig`, `worldattribute`, HUD. Ne näkyvät heti, ja niitä on vähän.
- Rakennetaan modi, pelataan ja korjataan. Samalla nähdään, mahtuvatko pitkät suomenkieliset sanat käyttöliittymään.

**Vaihe 3 – Pelin loput puuttuvat tekstit (~8 350 avainta)**
- Järjestys: esineet ja palikat (`item`, `block`, `itemdesc`, `clutter`) → ruoat → käsikirja (`handbook`) → dialogit ja tarinatekstit (`dialogue`, `lore`) → loput.
- Claude kääntää erissä sanaston kanssa, `validate.py` ajetaan jokaiselle erälle, ja sinä pistokoetarkistat.

**Vaihe 4 – Olemassa olevien 7 777 käännöksen tarkistus**
- Automaattiset löydökset: englanniksi jääneet (167), yhdyssanavirheet, sanastosta poikkeavat termit, epäyhtenäisyydet (sama englanninkielinen teksti, eri suomennos).
- Korjaukset menevät modiin ohituksina.

**Vaihe 5 – Asennettujen modien käännökset**
- 24 modia ilman `fi.json`:ia: `assets/<modid>/lang/fi.json` (ja tarvittaessa `assets/game/lang/fi.json`) samaan modiin.
- Tarkistetaan ensin, onko joku jo tehnyt käännöksen vintage-story-mods-Crowdiniin.

**Vaihe 6 – Upstream**
- Tarkistetut käännökset Crowdiniin (vintage-story-game). Jos Finnish-oikolukijaa ei ole, pyydetään roolia tai hyväksyntää projektin ylläpitäjiltä.
- Ilmoitetaan "Viimeistely"-virheestä.
- Vapaaehtoisesti: modin julkaisu ModDB:ssä.

**Pelipäivitykset:** `extract.py` ajetaan uutta versiota vasten. Se listaa uudet ja muuttuneet avaimet, ja vain ne käännetään.

## 6. Käännösohjeet (Claudelle ja ihmiselle)

- Paikkamerkit `{0}`, `{1}`, `{p0:…}`, VTML-tagit, `\n` ja avaimet säilyvät ennallaan. `validate.py` hylkää poikkeamat.
- Esineiden nimet perusmuodossa ja isolla alkukirjaimella kuten englanniksi. Sulkeissa olevat tarkenteet ("Grass (Short)") saman rakenteen mukaan.
- Yhdyssanat oikein (*basilikanippu*, *pronssimiekka*). Sijamuotoja vaativat lauseet muotoillaan niin, ettei paikkamerkin taivutus riko lausetta (esim. "Pelaaja: {0}" eikä "{0}n").
- Käyttöliittymätekstit tiiviisti. Varoitus, jos suomennos on yli 1,5 kertaa englanninkielisen pituinen.
- Tarinat ja dialogit vapaammin ja tunnelmaa säilyttäen.

## 7. Työmääräarvio

| Työ | Arvio |
|---|---|
| Pohja ja skriptit | ½ päivää |
| Sanasto | ½ päivää + sinun tarkistuksesi |
| Konekäännös 70 000 sanaa erissä | 1–2 päivää istuntoja |
| Ihmisen tarkistus ja pelitestaus | Tämä on suurin osuus: useita iltoja, käsikirjaa ja dialogeja kannattaa lukea pelissä |
| Modien käännökset | ½–1 päivää |

## 8. Avoimet asiat

1. Jakelu: vain oma käyttö, ModDB-julkaisu vai Crowdin (suositus: modi ensin, Crowdin perään).
2. Pelissä varmistettavaa: ohittaako modin `game/lang/fi.json` pelin oman arvon, ja voiko kielen näyttönimen ("Viimeistely") korjata modilla (se tulee `languages.json`:sta, ei lang-avaimesta).
3. Lisenssi: pelin tekstien käännösmodit ovat vakiintunut käytäntö (esim. BetterTranslations), mutta ModDB:hen julkaistaessa kuvaukseen kannattaa kirjoittaa, että kyse on epävirallisesta käännöksestä.
