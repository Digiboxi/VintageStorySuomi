# Vintage Story – suomenkielinen käännös

Epävirallinen modi, joka täydentää ja korjaa Vintage Storyn suomennosta. Suunnitelma: [SUUNNITELMA.md](SUUNNITELMA.md).

## Työkalut

```bash
python3 -I tools/extract.py        # tilanne: puuttuvat avaimet pelistä ja asennetuista modeista → work/reports/
python3 -I tools/validate.py       # tarkistaa modin fi.json-tiedostot (paikkamerkit, tagit, <hk>, välilyönnit …)
python3 -I tools/validate.py --base  # sama tarkistus pelin omalle fi.json:lle
tools/build.sh --install           # tarkistus + zip dist/-kansioon + kopio pelin Mods-kansioon
```

Polut oletetaan Flatpak-asennuksen mukaisiksi. Ne voi ohittaa ympäristömuuttujilla `VS_GAME_DIR` ja `VS_DATA_DIR`.

Modi on `mod/`-kansiossa:
- `assets/game/lang/fi.json` sisältää pelin puuttuvat ja korjatut tekstit.
- `assets/<modid>/lang/fi.json` sisältää muiden modien käännökset.

Pelin lang-tiedostot yhdistyvät modien tiedostojen kanssa, joten modissa on vain muutetut avaimet.

## Vaiheen 0 pelitesti

Modissa on neljä testiavainta:

| Mitä testataan | Avain | Missä näkyy | Odotettu teksti |
|---|---|---|---|
| Näkyykö modi päävalikossa | `mainmenu-mods` | Päävalikon painike | **Modien hallinta** (pelissä nyt "Modien Hallinta") |
| Ohittaako modi pelin oman suomennoksen | `item-herbbundle-basil` | Basilikanipun nimi luovassa tilassa | **Basilikanippu** (pelissä nyt "Basilika nippu") |
| Lisääkö modi puuttuvan käännöksen | `block-claypot-red-raw` | Polttamaton punasavinen keittoastia | **Polttamaton punasavinen keittoastia** (nyt englanniksi) |
| sama | `block-claypot-red-fired` | Poltettu keittoastia | **Punainen keraaminen keittoastia** |

1. Käynnistä peli. Kohdassa *Settings → Interface → Language* valitse **Viimeistely** (= suomi). Peli käynnistyy uudelleen.
2. Tarkista Modien hallinta -näkymästä, että *Suomenkielinen käännös 0.1.0* on käytössä, ja katso päävalikon painikkeen teksti.
3. Avaa luovan tilan maailma ja etsi esinevalikosta basilikanippu ja keittoastiat.
4. Kirjaa tulokset alle.

Tulokset:
- [ ] Päävalikko:
- [ ] Ohitus:
- [ ] Puuttuvan lisäys:

Jos päävalikon teksti ei muutu mutta maailman sisäiset muuttuvat, modien lang-tiedostot ladataan vasta maailmaan liityttäessä. Silloin valikkotekstit pitää korjata Crowdinin kautta.
