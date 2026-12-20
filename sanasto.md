# Sanasto ja tyyliohje

Pelin oma `fi.json` on suurimmaksi osaksi johdonmukainen **sanavalinnoissa**, mutta siinä on toistuvia **kielioppivirheitä**: yhdyssanoja on kirjoitettu erikseen ("Raaka punasavi laatta"), otsikoissa on isoja alkukirjaimia ("Modien Hallinta") ja välilyöntejä puuttuu.

Uusissa käännöksissä noudatetaan näitä sääntöjä:
- Sanavalinnat otetaan nykyisestä suomennoksesta ja tästä sanastosta.
- Kielioppi tehdään aina oikein, vaikka vanha sisarteksti olisi virheellinen. Vanhat korjataan vaiheessa 4.

## Tyylisäännöt

1. **Yhdyssanat yhteen:** *andesiittiharkkokivi*, *kuparipaanu*, *punasavinen*, *vismuttipronssiharkko*. Väri tai ominaisuus on erillinen adjektiivi: *musta pronssiharkko*, *punainen kattotiili*.
2. **Isot alkukirjaimet:** vain tekstin ja nimen ensimmäinen sana, ei englannin Title Casea. Sulkujen sisällä noudatetaan englantia: "(Polished)" → "(Kiillotettu)", "(blue center accent)" → "(sininen keskikorostus)".
3. **Rakenne:** esineiden nimet perusmuodossa, ja sulkutarkenteet säilyvät rakenteeltaan.
4. **Älä muuta näitä:**
   - avaimet
   - paikkamerkit `{0}`, `{0:0.#}`, `{npcname}`, `{{npcname}}`
   - tagit `<a href=…>`, `<font …>`, `<br>`, `<strong>`, `<i>`, `<icon …>`, `<itemstack …>`
   - `<hk>…</hk>`-näppäinnimet
   - `\n`-rivinvaihdot
   - Poikkeus: linkkien `handbooksearch://`-hakusanan saa ja kannattaa suomentaa, koska käsikirjaa haetaan pelin kielellä.
5. **Monikkomuodot** `{p0:nolla|yksi|monta}`: kaikki muodot suomennetaan ja muotojen määrä pysyy samana. `#` on luku. Esim. `{p0:alle tunnin|tunnin|# tuntia}`.
6. **Taivutus paikkamerkin kanssa:** paikkamerkkiä ei taivuteta päätteellä ("{0}n" on kielletty). Muotoile mieluummin "Pelaaja {0}", "kohde: {0}" tai "{0} – …".
7. **Välilyönnit:** linkin, tagin ja paikkamerkin ympärille tulevat samat välilyönnit kuin englanniksi.
8. **Puhuttelu:** pelaajaa sinutellaan ("Valitse…", "Et voi…").
9. **Käyttöliittymä:** lyhyesti. Napit imperatiivissa ("Tallenna", "Luo uusi maailma").
10. **Dialogit ja tarinatekstit:** luontevaa ja tunnelmallista suomea, ei sanatarkkaa. Puhujan tyyli säilyy (murre → arkikieli, juhlava → juhlava).

## Termit

| Englanti | Suomi | Huom. |
|---|---|---|
| block (rakennuspalikka) | kuutio | "block" tilavuusyksikkönä: kuutio |
| slab / stairs | laatta / portaat | *andesiittimukulakivilaatta* |
| ashlar (block) | harkkokivi | *graniittiharkkokivi*, monikossa *graniittiharkkokivet* |
| cobblestone | mukulakivi | |
| bricks | tiilet | *tulisavitiilet* |
| ceramic tile | kaakeli | |
| ceramic shingle | kattotiili | aiemmin "paanuharja", korjataan |
| (copper/wooden) shingle | paanu | *kuparipaanu* |
| roof ridge | katonharja | *olkikatonharja* |
| clay / red clay / blue clay / fire clay, fireclay | savi / punasavi / sinisavi / tulisavi | |
| raw (savi) / raw (ruoka) | polttamaton / raaka | |
| fired | poltettu | |
| ceramic | keraaminen | |
| cooking pot | keittoastia | |
| bowl / crock / storage vessel | kulho / ruukku / säilytysastia | |
| mold (valu) / mold (home) | muotti / home | |
| crucible / anvil / tongs / helve hammer | upokas / alasin / pihdit / hamari | |
| ingot / plate / nugget / ore / bits | harkko / levy / hippu / malmi / palat | |
| knapping | kiveniskentä | |
| quern | jauhinkivi | |
| log / quarter log / debarked / plank, board | tukki / neljännestukki / kuorittu / lauta | |
| aged / very aged / ruined | vanha / hyvin vanha / tuhoutunut | |
| reinforced / taxidermied / ornate | vahvistettu / täytetty / koristeellinen | |
| polished / chiseled | kiillotettu / taltattu | |
| male / female / juvenile / adult | uros / naaras / nuori / aikuinen | sioilla vakiintunut karju/emakko |
| temporal gear / temporal stability / temporal storm | aikojen ratas / ajallinen vakaus / aikamyrsky | |
| rift / rust world | aikarepeämä / ruostemaailma | |
| drifter / locust / bowtorn / shiver | vaeltaja / sirkka / repeilijä / värisijä | |
| surface / deep / tainted / corrupt | maanpäällinen / maanalainen / tahraantunut / turmeltunut | |
| seraph | serafi | |
| trader | kauppias | |
| handbook / hotbar / tool mode | käsikirja / pikapalkki / työkalutila | |
| clutter / lore / journal / tapestry | romu / tarina / päiväkirja / ryijy | |
| world / seed (maailman) | maailma / siemenluku | |
| server / singleplayer / multiplayer | palvelin / yksinpeli / moninpeli | |
| mod / mod manager / mod database | modi / modien hallinta / moditietokanta | |
| spoiled / rot | pilaantunut / mätä | |
| prospecting | malminetsintä | |
| smelting / smithing / casting | sulatus / takominen / valaminen | |
| forge / bloomery / kiln / firepit | ahjo / harkkouuni / polttouuni / nuotio | *beehive kiln* = mehiläispesäuuni |
| bellows | palkeet | |

Kun termiä ei löydy tästä, katsotaan erän `examples`-kentän vanhoja käännöksiä ja `work/termbase.tsv`:tä. Jos sielläkään ei ole, käytetään vakiintunutta suomen kielen termiä (kasvit, eläimet, kivilajit ja mineraalit oikeilla suomenkielisillä nimillään).

### Pilotissa (b006) vakiintuneet

| Englanti | Suomi |
|---|---|
| cleaver / cleaver blade | lihakirves / lihakirveen terä |
| helve hammer head / toggle | hamarin pää / nokkatappi |
| mannequin / display case | mallinukke / vitriini |
| clutch / brake / transmission | kytkin / jarru / vaihteisto |
| crystal / cluster | kristalli / kristalliryhmä |
| glow worms | kiiltomadot |
| upset (takominen) / heavy hit | tyssää / raskas isku |
| damage tier | vahinkotaso |
| rotbeast | mätäpeto |
| variant N | muunnelma N |
| plumb and square | luotilanka ja suorakulma |
| "N mil blocks" | N miljoonaa kuutiota |
| prosentit | "100 %" (välilyönti ennen %-merkkiä) |

### Vahvistetut lajinimet

| Englanti | Suomi |
|---|---|
| devil's bolete | piruntatti |
| lobster (sieni) | hummerisieni |
| funeral bell (Galerina marginata) | myrkkynääpikkä (laji.fi) |
| sickener (Russula emetica) | tulipunahapero (laji.fi) |
| tapir's liver (Fistulina hepatica) | häränkieli (laji.fi) |
| pink oyster (Pleurotus djamor) | vaaleanpunainen osterivinokas (ei vakiintunutta nimeä, kuvaileva) |
| wavy cap (Psilocybe cyanescens) | aaltomadonlakki (ei vakiintunutta nimeä; suku = madonlakit) |

### Kierroksella 1 vakiintuneet (sitovat kierrokselle 2)

| Englanti | Suomi |
|---|---|
| Nadiyan (esineen nimessä) | Nadiyan (sellaisenaan): *Nadiyan sudenhammaskäsivarsinauha* |
| Nadiyan (kansa, proosassa) | nadiyalainen |
| henkilö- ja paikannimet | alkuperäisinä (Jonas, Tobias, Bearfirth) |
| Diet of Kings | Kuninkaiden kokous |
| Forlorn Hope | Hylätty toivo (pieni t; "Hylätty toivo -vyö", "Hylätyn toivon ritarikunta") |
| Blackguard X | Öykkärin X |
| firepit | nuotio (ei tulisija) |
| temporal storm | aikamyrsky |
| cassava | kassava |
| plank | lauta |
| ore grade poor / medium / rich / bountiful | köyhä / keskirikas / rikas / erittäin rikas ("Rikas {0} -kimpale", "Laatu: rikas") |
| crystallized (malmi) | kiteytynyt |
| The Devastation / The Lens / the Rot | Tuhomaa / Linssi / Mätä |
| Traveler (tarinahahmo) | Kulkija |
| mead | sima |
| pot pie | patapiirakka |
| crock | ruukku |
| gears (valuutta) | rattaat ("5 ratasta") |
| translocator / automaton | translokaattori / automaatti |
| (Tier N) | (Taso N) |
| thatch / straw roof | olkikatto / irto-olkikatto |
| refractory brick | tulenkestävä tiili |
| barber surgeon | välskäri |
| Farsighted / Nearsighted | Pitkänäköinen / Likinäköinen |
| elk | vapiti (ei kanadanhirvi) |
| bloomery | harkkouuni |
| henbox | munintapesä |
| raw / soaked / scraped hide, pelt | talja |
| prepared / oiled hide | vuota |
| saddlebags | satulalaukut |
| ore node | malmiesiintymä |
| fishing pole / bait | onki / syötti |
| skep | mehiläiskori |
| quenching / tempering | karkaisu / päästö |
| coordinate overlay | koordinaattinäyttö |
| chunk (maailman lohko) | lohko |
| groundlings | maahiset |

## Modien käännöksissä (vaihe 5) vakiintuneet

| en | fi |
|---|---|
| Head Mount | X:n täytetty pää (naaras/uros/vasa) |
| Taxidermy | Täytetty X (uros) |
| (Partially) Tamed | (osittain) kesytetty |
| Pelt / Oiled Hide | -talja / rasvattu …vuota |
| Tusks (norsu) | syöksyhampaat |
| calf (nauta) / fawn (hirvieläin) / calf (norsu, merilehmä) | vasikka / vasa / poikanen |
| clipping (green) / (dry) | pistokas (tuore) / (kuivunut) |
| scion / growth / root sucker | varte / verso / juurivesa |
| chacha / liqueur / puree / nut bar | -tšatša / -likööri / -sose / -patukka |
| pomace wine | puristeviini |
| trellis | säleikkö |
| construction site (Shipwright) | rakennuspaikka |
| frame / super / brood box (mehiläiset) | kehä / hunajalaatikko / sikiölaatikko |
| map marker | karttamerkki |
| growth (Wildcraft) | X:n verso ("Tyrnin verso", "Kuollut tyrnin verso") |
| havupuun leaves | neulaset ("Pinjan neulaset ({0})") |
| tick (asetus) / True, False | päivityskerta / Kyllä, Ei |
| Wildcraftin hedelmä- ja kasvinimet | work/wcf-nimet.json |

Sulkeiden alkukirjain seuraa englantia kuten pelissä. Poikkeus: FotSA-eläinmodien englanti on kokonaan Title Casea, joten niissä tilat ovat pienellä ("(naaras)", "(suolattu)").
