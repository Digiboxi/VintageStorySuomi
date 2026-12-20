#!/usr/bin/env python3
"""Tekee modien käännösten katselmointierät.

Erät kirjoitetaan nimellä work/batches/mods/<domain>-9NN.json. Niissä on samat kentät
kuin käännöserissä, ja lisäksi fi-kentässä on nykyinen suomennos. Katselmoija kirjoittaa vain
korjatut id:t tiedostoon work/out/mods/<domain>-9NN.json. merge.py levittää korjaukset kaikkiin
saman tekstin avaimiin, ja koska 9NN lajittuu käännöserien jälkeen, korjaukset ohittavat
alkuperäiset käännökset.

Käyttö: tools/mod_review_chunk.py [--items 1200]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vslang as vl  # noqa: E402

BATCHES = vl.ROOT / "work" / "batches" / "mods"
OUT = vl.ROOT / "work" / "out" / "mods"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--items", type=int, default=1200)
    args = ap.parse_args()
    by_domain: dict[str, list[dict]] = {}
    for p in sorted(BATCHES.glob("*-[0-8][0-9][0-9].json")):
        domain = p.stem.rsplit("-", 1)[0]
        ours = vl.our_lang(domain)
        for it in json.loads(p.read_text(encoding="utf-8")):
            fi = ours.get(it["id"], "")
            if not fi:
                continue
            by_domain.setdefault(domain, []).append(
                {"id": it["id"], "en": it["en"], "fi": fi, "keys": it["keys"][:3], "n_keys": len(it["keys"])})
    for domain, items in by_domain.items():
        n_parts = max(1, round(len(items) / args.items))
        size = -(-len(items) // n_parts)
        names = []
        for i in range(n_parts):
            part = items[i * size:(i + 1) * size]
            p = BATCHES / f"{domain}-{901 + i}.json"
            p.write_text(json.dumps(part, ensure_ascii=False, indent=1), encoding="utf-8")
            names.append(f"{p.stem} ({len(part)})")
        print(f"{domain}: " + ", ".join(names))


if __name__ == "__main__":
    main()
