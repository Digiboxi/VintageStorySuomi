# Ohje kääntäjäagentille

Tehtävä: suomenna yksi erä Vintage Storyn (selviytymispeli, keskiaikainen ja maaginen maailma) englanninkielisiä pelitekstejä.

Projektin juuri on `/home/ville/dev/VintageStorySuomi`.

1. Lue `sanasto.md` kokonaan. Sen tyylisäännöt ja termit ovat sitovia.
2. Lue erätiedosto `work/batches/bNNN.json`. Se on lista objekteja:
   - `key`: avain, jota ei muuteta
   - `en`: käännettävä englanninkielinen teksti
   - `examples`: samankaltaisten avainten aiemmat suomennokset muodossa `[avain, en, fi]`. Ota niistä **sanavalinnat**, mutta älä toista niiden kielioppivirheitä. Yhdyssanat kirjoitetaan yhteen ja otsikoihin ei tule Title Casea, vaikka esimerkissä olisi toisin.
3. Termiä voi etsiä termipankista: `grep -i "^sana" work/termbase.tsv` (sarakkeet: en, fi). Jos et ole varma pelin esineestä, `grep` pelin `en.json`:sta auttaa näkemään sen yhteyden:
   `/var/lib/flatpak/app/at.vintagestory.VintageStory/x86_64/stable/active/files/extra/vintagestory/assets/game/lang/en.json`
4. Kirjoita tulos tiedostoon `work/out/bNNN.json`:
   - JSON-objekti `{"avain": "suomennos", ...}`
   - **kaikki** erän avaimet, sama järjestys
   - UTF-8, ä ja ö sellaisenaan (ei \u-escapeja)
   - Rivinvaihdot JSONissa `\n`, lainausmerkit `\"`.
5. Tarkista: `python3 -I tools/validate.py work/out/bNNN.json --domain game --max 200`
   - Korjaa kaikki VIRHE-rivit.
   - Korjaa varoitukset, jos ne ovat aitoja: englanniksi jäänyt teksti, monikkomuoto englanniksi, puuttuva välilyönti linkin ympäriltä, rivinvaihdot.
   - Sama kuin englanniksi on ok erisnimille ja lyhenteille.
   - Pituusvaroitus on ok, jos tekstiä ei voi lyhentää luontevasti.
   - Aja tarkistus uudelleen, kunnes virheitä ei ole.
6. Älä muokkaa mitään muuta tiedostoa. Älä aja `merge.py`:tä tai `build.sh`:ta.

Raportoi lopuksi enintään viidellä rivillä:
- montako avainta käännettiin
- jäikö virheitä
- uudet termit, joille jouduit keksimään suomennoksen (en → fi), jotta ne voidaan lisätä sanastoon
