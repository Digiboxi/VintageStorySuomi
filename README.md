# Vintage Story – suomenkielinen käännös

Epävirallinen modi, joka täydentää ja korjaa Vintage Storyn suomennosta. Suunnitelma: [SUUNNITELMA.md](SUUNNITELMA.md).

## Työkalut

```bash
python3 -I tools/extract.py        # tilanne: puuttuvat avaimet pelistä ja asennetuista modeista → work/reports/
python3 -I tools/validate.py       # tarkistaa modin fi.json-tiedostot (paikkamerkit, tagit, <hk>, välilyönnit …)
python3 -I tools/validate.py --base  # sama tarkistus pelin omalle fi.json:lle
tools/build.sh --install           # tarkistus + zip dist/-kansioon + kopio pelin Mods-kansioon
```

Kääntäminen ja katselmointi:

```bash
python3 -I tools/chunk.py              # pelin puuttuvat avaimet erinä → work/batches/bNNN.json
python3 -I tools/mod_chunk.py          # modien puuttuvat tekstit erinä → work/batches/mods/<domain>-NNN.json
python3 -I tools/mod_review_chunk.py   # modien katselmointierät → work/batches/mods/<domain>-9NN.json
python3 -I tools/merge.py              # kaikki work/out/-erät modiin (validoi jokaisen avaimen)
python3 -I tools/merge.py --check F    # vain tarkistus, ei kirjoita (rinnakkaiset agentit)
```

Agenttien ohjeet: `tools/KAANTAJA.md` (peli), `tools/KAANTAJA_MODIT.md` (modit), `tools/KATSELMOIJA.md` ja `tools/KATSELMOIJA_MODIT.md` (katselmointi). Sitova sanasto on `sanasto.md`, ja Wildcraft Fruitsin hedelmänimet ovat tiedostossa `work/wcf-nimet.json`.

**Kun peli tai modi päivittyy:** aja `extract.py`, sitten `chunk.py` (peli) tai `mod_chunk.py` (modit). Ne tekevät erät vain uusista ja puuttuvista teksteistä. Käännä erät, aja `merge.py`, nosta versio `mod/modinfo.json`:ssa ja aja `tools/build.sh --install`.

Erien numerointi: `work/out/` käsitellään aakkosjärjestyksessä, ja myöhempi ohittaa aiemman (`bNNN` käännökset → `z0NN` korjaukset → `z1NN` katselmoinnit; modeilla `NNN` → `9NN`).

Polut oletetaan Flatpak-asennuksen mukaisiksi. Ne voi ohittaa ympäristömuuttujilla `VS_GAME_DIR` ja `VS_DATA_DIR`.

Modi on `mod/`-kansiossa:
- `assets/game/lang/fi.json` sisältää pelin puuttuvat ja korjatut tekstit.
- `assets/<modid>/lang/fi.json` sisältää muiden modien käännökset.
- `assets/game/lang/languages.json` on pelin kielilista, jossa suomen nimeksi on korjattu "Suomi" (pelissä "Viimeistely").

Pelin lang-tiedostot yhdistyvät modien tiedostojen kanssa, joten modissa on vain muutetut avaimet.

## Pelitesti

| Mitä testataan | Missä näkyy | Odotettu |
|---|---|---|
| Kielen nimi | *Settings → Interface → Language* | **Suomi** (ilman modia "Viimeistely") |
| Näkyykö modi päävalikossa (`mainmenu-mods`) | Päävalikon painike | **Modien hallinta** (pelin oma "Modien Hallinta") |
| Ohittaako modi pelin oman suomennoksen (`item-herbbundle-basil`) | Basilikanippu luovassa tilassa | **Basilikanippu** (pelin oma "Basilika nippu") |
| Lisääkö modi puuttuvan käännöksen (`block-claypot-red-raw`) | Keittoastia luovassa tilassa | **Polttamaton punasavinen keittoastia** |
| Toimivatko muiden modien käännökset | Esim. Wildcraftin hedelmät, FotSA-eläimet | Suomeksi |

1. Käynnistä peli ja valitse kieleksi **Suomi** tai **Viimeistely**. Peli käynnistyy uudelleen.
2. Tarkista Modien hallinta -näkymästä, että *Suomenkielinen käännös* on käytössä, ja katso päävalikon painikkeen teksti.
3. Avaa luovan tilan maailma ja etsi esinevalikosta yllä olevat esineet.

Jos päävalikon tekstit eivät muutu mutta maailman sisäiset muuttuvat, modien kielitiedostot ladataan vasta maailmaan liityttäessä. Silloin valikkotekstit jäävät pelin omaan suomennokseen.
