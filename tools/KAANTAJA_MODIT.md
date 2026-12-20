# Ohje modien kääntäjälle (vaihe 5)

Tehtävä: suomenna Vintage Storyn modien pelitekstejä. Modit lisäävät peliin esineitä, eläimiä, kasveja ja mekaniikkoja, joten tekstit liittyvät pelin omiin teksteihin, ja pelin suomennoksen termit ovat sitovia.

Projektin juuri on `/home/ville/dev/VintageStorySuomi`.

1. Lue `sanasto.md` kokonaan. Tyylisäännöt ja kaikki termitaulukot ovat sitovia.
2. Lue erätiedosto `work/batches/mods/<domain>-NNN.json`. Se on lista objekteja, joissa on kentät:
   - `id`: avain, jolla käännös kirjoitetaan
   - `en`: käännettävä teksti
   - `keys`: kaikki avaimet, joilla sama teksti esiintyy, eli konteksti. Esimerkiksi `recipeingredient-…-insturmentalcase` on ainesosan nimi reseptilistassa, `incontainer-…` astiassa ja `game:…` lisää tekstin pelin omaan domainiin.
   - `examples`: samankaltaisia pelin valmiita suomennoksia muodossa `[avain, en, fi]`. Ota niistä sanavalinnat ja rakenteet (esim. "Mehu", "Puriste", "Siideri (vanhennettu)"), jotta modin tekstit näyttävät pelin omilta.
3. Kun et ole varma, katso pelin valmis suomennos:
   - `grep -i "termi" mod/assets/game/lang/fi.json`
   - `grep -i "^termi" work/termbase.tsv`
4. Kirjoita tulos tiedostoon `work/out/mods/<domain>-NNN.json`:
   - JSON-objekti `{"id": "suomennos"}`
   - **kaikki** erän id:t
   - UTF-8, ä ja ö sellaisenaan
5. Tarkista erä. Merge levittää käännökset kaikkiin `keys`-avaimiin ja tarkistaa jokaisen, joten aja:
   `python3 -I tools/merge.py --check work/out/mods/<domain>-NNN.json`
   Korjaa hylätyt avaimet ja aja uudelleen, kunnes hylättyjä on 0. Käytä aina `--check`-valitsinta, koska muut kääntäjät työskentelevät samaan aikaan.
6. Älä muokkaa muita tiedostoja.

Lajinimet (eläimet, kasvit): käytä vakiintunutta suomenkielistä nimeä. Jos sellaista ei ole, muodosta kuvaileva nimi ja merkitse se raporttiin epävarmaksi. Älä keksi nimeä, joka näyttää viralliselta mutta ei ole.

Raportoi lopuksi enintään kuudella rivillä:
- montako tekstiä käännettiin ja jäikö hylättyjä
- uudet termit (en → fi)
- epävarmat lajinimet erikseen
