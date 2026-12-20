#!/usr/bin/env python3
"""Jakaa pelin vanhat suomennokset katselmointieriin (vaihe 4).

Mukaan tulevat avaimet, jotka on käännetty pelin omassa fi.json:ssa mutta joita
tämän projektin modi ei vielä ohita. Jokaiseen avaimeen liitetään automaattisten
tarkistusten vihjeet (flags), jotta katselmoija huomaa todennäköiset virheet.

Tulos: work/review/rNNN.json  [{"key", "en", "fi", "flags": [...]}, ...]
Katselmoija kirjoittaa vain korjatut avaimet: work/out/z1NN-katselmointi.json

Käyttö: tools/review_chunk.py [--words 4500]
"""
from __future__ import annotations

import argparse
import collections
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vslang as vl  # noqa: E402
from validate import check  # noqa: E402

REVIEW = vl.ROOT / "work" / "review"

MATERIALS = (
    "Andesiitti Basaltti Bauksiitti Graniitti Kalkkikivi Liitukivi Savikivi Peridotiitti Kupari Pronssi "
    "Rauta Teräs Messinki Tina Vismutti Kulta Hopea Lyijy Sinkki Olki Tammi Koivu Mänty Vaahtera Akaasia "
    "Punapuu Marmori Kvartsi Hiekkakivi Liuske Obsidiaani Punasavi Sinisavi Tulisavi Suosypressi Eebenpuu "
    "Purppurapuu Kivi Puu Savi Kuparikatto Olkikatto Liuskekatto"
).split()
SPLIT_RE = re.compile(r"\b(" + "|".join(MATERIALS) + r")\s+(?!ja\b|tai\b|on\b|ei\b)[a-zäö]{3,}")
WORD_RE = re.compile(r"[A-Za-zÄÖÅäöå]+")


def flags_for(key: str, en: str, fi: str, variants: dict[str, set[str]]) -> list[str]:
    out: list[str] = []
    errs, warns = check(key, en, fi)
    out += [f"VIRHE: {e}" for e in errs] + warns
    plain = re.sub(r"<[^>]+>|\{[^}]*\}", "", fi)
    words = WORD_RE.findall(plain)
    if len(plain) < 60 and len(words) >= 2 and any(w[0].isupper() for w in words[1:]):
        out.append("isoja alkukirjaimia keskellä (Title Case?)")
    if SPLIT_RE.search(fi):
        out.append("yhdyssana kirjoitettu erikseen?")
    if re.search(r"\b(palik|blokk|blokin)", fi, re.I):
        out.append("palikka/blokki → sanastossa kuutio")
    if re.search(r"paanuharj", fi, re.I):
        out.append("paanuharja → ceramic shingle = kattotiili")
    if len(variants.get(en, ())) > 1:
        out.append("sama englanninkielinen teksti käännetty eri tavoin: " + " | ".join(sorted(variants[en]))[:200])
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--words", type=int, default=4500)
    args = ap.parse_args()

    en = vl.game_lang("en")
    old = vl.game_lang("fi")
    ours = vl.our_lang("game")
    keys = [k for k in en if k in old and k not in ours and isinstance(old[k], str) and old[k].strip()]
    variants: dict[str, set[str]] = collections.defaultdict(set)
    for k in keys:
        variants[en[k]].add(old[k])

    REVIEW.mkdir(parents=True, exist_ok=True)
    for p in REVIEW.glob("r*.json"):
        p.unlink()
    batches: list[list[dict]] = [[]]
    words = 0
    flagged = 0
    for k in keys:
        f = flags_for(k, en[k], old[k], variants)
        flagged += bool(f)
        batches[-1].append({"key": k, "en": en[k], "fi": old[k], "flags": f})
        words += len(str(en[k]).split())
        if words >= args.words:
            batches.append([])
            words = 0
    batches = [b for b in batches if b]
    for i, b in enumerate(batches, 1):
        (REVIEW / f"r{i:03d}.json").write_text(json.dumps(b, ensure_ascii=False, indent=1), encoding="utf-8")
        nf = sum(bool(x["flags"]) for x in b)
        print(f"r{i:03d}: {len(b):4} avainta, {nf:3} vihjettä  {b[0]['key'][:35]} … {b[-1]['key'][:35]}")
    print(f"Yhteensä {len(keys)} vanhaa käännöstä, {flagged} vihjeellä, {len(batches)} erää")


if __name__ == "__main__":
    main()
