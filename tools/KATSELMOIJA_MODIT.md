# Ohje modien katselmoijalle

Tehtävä: tarkista yksi erä Vintage Storyn modien **tuoreita konekäännöksiä** ja korjaa niistä virheelliset. Suurin osa on kunnossa. Niitä **ei** kirjoiteta uudelleen eikä hiota makuasioiden vuoksi.

Projektin juuri on `/home/ville/dev/VintageStorySuomi`.

1. Lue `sanasto.md` kokonaan, erityisesti osio "Modien käännöksissä (vaihe 5) vakiintuneet". Tyylisäännöt ja termitaulukot ovat sitovia. Wildcraft Fruitsin hedelmä- ja kasvinimet ovat sitovasti tiedostossa `work/wcf-nimet.json`, eikä niitä vaihdeta.
2. Lue erätiedosto `work/batches/mods/<domain>-9NN.json`. Se on lista objekteja, joissa on kentät:
   - `id`: avain, jolla korjaus kirjoitetaan
   - `en`: alkuperäinen teksti
   - `fi`: nykyinen suomennos
   - `keys` ja `n_keys`: esimerkkiavaimet ja avainten määrä, eli konteksti. Sama teksti näkyy kaikissa niissä avaimissa.
3. Vertaa pelin omaan suomennokseen, kun et ole varma:
   - `grep -i "termi" mod/assets/game/lang/fi.json`
   - `grep -i "^termi" work/termbase.tsv`
   Modin tekstien pitää näyttää pelin omilta, esimerkiksi "Omenamehu", "Omenapiirakka (raaka)", "Vanhennettu omenasiideri", "Omenapuun pistokas" ja "Hirven täytetty pää (naaras)".
4. Korjaa vain todelliset virheet:
   - **väärä merkitys** tai väärinkäännös (konteksti ratkaisee: astia, ainesosa, kuvaus vai käyttöliittymä)
   - **englanniksi jäänyt** teksti, kun kyse ei ole erisnimestä tai modin nimestä
   - **kielioppi:**
     - erilleen kirjoitetut yhdyssanat
     - väärät taivutukset ja sijamuodot
     - kömpelöt tai kirjaimelliset rakenteet
     - kirjoitusvirheet
   - **Title Case:** suomessa vain ensimmäinen sana isolla. Sulkeiden sisältö seuraa englannin alkukirjainta kuten pelissä ("Voi (Suolattu)", "Raaka juusto (suolattu)"). Poikkeus: FotSA-eläinmodien (bovinae, capreolinae, elephantidae, sirenia) englanti on kokonaan Title Casea, joten niissä tilat kirjoitetaan pienellä: "(naaras)", "(suolattu)".
   - **sanaston vastaiset termit** (esim. kuutio, nuotio, vapiti, sima, kattotiili)
   - **epäyhtenäisyys erän sisällä:** sama rakenne käännetty eri tavoin. Valitse pelin tai sanaston mukainen muoto.
   - **tekniset virheet:** puuttuva tai ylimääräinen tagi, `<hk>`-näppäin, paikkamerkki tai `\n`, sekä puuttuva välilyönti linkin ympäriltä
5. Kirjoita **vain korjatut id:t** tiedostoon `work/out/mods/<domain>-9NN.json`:
   - JSON-objekti `{"id": "korjattu suomennos"}`
   - Tiedostonimi on sama kuin erätiedoston.
   - UTF-8, ä ja ö sellaisenaan.
   - Jos korjattavaa ei ole, kirjoita `{}`.
6. Tarkista: `python3 -I tools/merge.py --check work/out/mods/<domain>-9NN.json`. Korjaa hylätyt ja aja tarkistus uudelleen, kunnes hylättyjä on 0. Käytä aina `--check`-valitsinta, koska muut katselmoijat työskentelevät samaan aikaan.
7. Älä muokkaa mitään muuta tiedostoa.

Raportoi lopuksi enintään kuudella rivillä:
- montako tekstiä korjasit ja mitkä virhetyypit olivat yleisimpiä
- 3–5 esimerkkiä muodossa (vanha → uusi)
- termipäätökset, jotka teit (en → fi)
