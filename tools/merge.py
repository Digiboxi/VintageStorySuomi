#!/usr/bin/env python3
"""Yhdistää käännöserät (work/out/*.json) modin tiedostoon mod/assets/game/lang/fi.json.

Jokainen avain tarkistetaan validate.check-funktiolla. Virheelliset jätetään pois ja listataan.
Avaimet tallennetaan en.json:n järjestyksessä, ja tuntemattomat avaimet hylätään.

Käyttö: tools/merge.py [work/out/b001.json ...]   (oletus: kaikki work/out/*.json)
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vslang as vl  # noqa: E402
from validate import check  # noqa: E402


def main() -> int:
    files = [Path(a) for a in sys.argv[1:]] or sorted((vl.ROOT / "work" / "out").glob("*.json"))
    en = vl.game_lang("en")
    target = vl.MOD_DIR / "assets" / "game" / "lang" / "fi.json"
    ours = vl.load_lang(target)
    added = changed = rejected = 0
    for f in files:
        try:
            data = vl.load_lang(f)
        except Exception as e:
            print(f"{f.name}: EI JÄSENNY ({e})")
            rejected += 1
            continue
        bad = []
        for k, v in data.items():
            if k not in en:
                bad.append((k, "tuntematon avain"))
                continue
            errs, _ = check(k, en[k], v)
            if errs:
                bad.append((k, "; ".join(errs)))
                continue
            if not str(v).strip():
                continue  # tyhjää ei kirjoiteta
            if k in ours:
                changed += ours[k] != v
            else:
                added += 1
            ours[k] = v
        rejected += len(bad)
        print(f"{f.name}: {len(data)} avainta, hylätty {len(bad)}")
        for k, msg in bad[:10]:
            print(f"    {k}: {msg}")
    order = {k: i for i, k in enumerate(en)}
    vl.save_lang(target, dict(sorted(ours.items(), key=lambda kv: order.get(kv[0], 1 << 30))))
    print(f"Yhteensä: lisätty {added}, muutettu {changed}, hylätty {rejected}; modissa nyt {len(ours)} avainta")
    return 0


if __name__ == "__main__":
    sys.exit(main())
