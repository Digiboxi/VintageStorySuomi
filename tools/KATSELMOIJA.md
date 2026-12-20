# Ohje katselmoijalle (vaihe 4)

Tehtävä: tarkista yksi erä Vintage Storyn **vanhoja** suomennoksia ja korjaa niistä virheelliset. Suurin osa käännöksistä on kunnossa. Niitä **ei** kirjoiteta uudelleen eikä hiota makuasioiden vuoksi.

Projektin juuri on `/home/ville/dev/VintageStorySuomi`.

1. Lue `sanasto.md` kokonaan. Tyylisäännöt ja kaikki termitaulukot ovat sitovia.
2. Lue erätiedosto `work/review/rNNN.json`. Se on lista objekteja, joissa on kentät:
   - `key`
   - `en` (alkuperäinen)
   - `fi` (nykyinen suomennos)
   - `flags`: automaattiset vihjeet. Ne voivat olla vääriä hälytyksiä, joten arvioi ne itse. Avain voi olla virheellinen ilman vihjettäkin.
3. Korjaa vain todelliset virheet:
   - **väärä merkitys** tai väärinkäännös (esim. "Viimeistely" sanalle Finnish)
   - **englanniksi jäänyt** teksti tai monikkomuoto (`{p0:…}`), kun kyse ei ole erisnimestä
   - **kielioppi:**
     - erilleen kirjoitetut yhdyssanat ("Teräs lyhty" → "Teräslyhty", "Bauksiitti harkkokivikuutiot" → "Bauksiittiharkkokivet")
     - väärät taivutukset
     - kirjoitusvirheet ("Pavelimen")
   - **Title Case:** "Pakkautunut Maa" → "Pakkautunut maa", "Mistä Löytää" → "Mistä löytää". Erisnimet ja sulkujen sisällön englannin mukainen iso alkukirjain jäävät.
   - **sanaston vastaiset termit:**
     - palikka/blokki → kuutio
     - paanuharja → kattotiili
     - Olut (mead) → sima
     - termit, joista on sanastossa toinen muoto
   - **epäyhtenäisyys:** sama englanninkielinen teksti käännetty eri tavoin. Valitse paras ja käytä sitä kaikissa.
   - **tekniset virheet:**
     - puuttuva tai ylimääräinen tagi, `<hk>`-näppäin, paikkamerkki tai `\n`
     - puuttuva välilyönti linkin ympäriltä
     - tyhjä arvo
4. Kirjoita **vain korjatut avaimet** tiedostoon `work/out/z1NN-katselmointi.json`:
   - JSON-objekti `{"avain": "korjattu suomennos"}`
   - NN on erän numero. Esimerkiksi erä r003 kirjoitetaan tiedostoon z103-katselmointi.json.
   - UTF-8, ä ja ö sellaisenaan.
5. Tarkista: `python3 -I tools/validate.py work/out/z1NN-katselmointi.json --domain game --max 200`. Korjaa kaikki VIRHE-rivit ja aja tarkistus uudelleen.
6. Älä muokkaa mitään muuta tiedostoa.

Raportoi lopuksi enintään kuudella rivillä:
- montako avainta korjasit ja mitkä virhetyypit olivat yleisimpiä
- 3–5 esimerkkiä muodossa (vanha → uusi)
- termipäätökset, jotka teit (en → fi)
