#!/usr/bin/env python3
"""Jakaa asennettujen modien puuttuvat käännökset eriin (vaihe 5).

Kustakin modista käytetään vain uusinta asennettua versiota. Saman domainin sama
englanninkielinen teksti käännetään vain kerran: erän kohde sisältää kaikki avaimet,
joilla teksti esiintyy, ja merge.py levittää käännöksen niihin kaikkiin.

Tulos:  work/batches/mods/<domain>-NNN.json
        [{"id": ensimmäinen avain, "en", "keys": [...], "examples": [[avain, en, fi], ...]}, ...]
Kääntäjä kirjoittaa: work/out/mods/<domain>-NNN.json  {id: suomennos}

Käyttö: tools/mod_chunk.py [--words 2500] [--max-items 300]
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

BATCHES = vl.ROOT / "work" / "batches" / "mods"
OUT = vl.ROOT / "work" / "out" / "mods"


def tokens(key: str) -> list[str]:
    key = key.split(":")[-1]
    return [t for t in re.split(r"[-_.*]+", key.lower()) if t]


def done_ids() -> set[str]:
    ids: set[str] = set()
    for p in OUT.glob("*.json"):
        try:
            ids |= set(vl.load_lang(p))
        except Exception:
            pass
    return ids


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--words", type=int, default=2500)
    ap.add_argument("--max-items", type=int, default=300)
    args = ap.parse_args()

    game_en = vl.game_lang("en")
    game_fi = {**vl.game_lang("fi"), **vl.our_lang("game")}
    ref = {k: v for k, v in game_fi.items() if k in game_en and isinstance(v, str) and v.strip()}
    index: dict[str, list[str]] = collections.defaultdict(list)
    for k in ref:
        for t in set(tokens(k)):
            index[t].append(k)

    def examples(key: str) -> list[list[str]]:
        toks = tokens(key)
        score: collections.Counter = collections.Counter()
        for t in set(toks):
            cands = index.get(t, [])
            if not cands or len(cands) > 3000:
                continue
            w = 1.0 / (1 + len(cands) ** 0.5)
            for c in cands:
                score[c] += w + (2 * w if tokens(c)[:1] == toks[:1] else 0)
        return [[c, game_en[c], ref[c]] for c, _ in score.most_common(3)]

    en_all = vl.mods_lang("en")
    fi_all = vl.mods_lang("fi")
    skip = done_ids()
    BATCHES.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    total_items = total_keys = 0
    for domain in sorted(en_all):
        en = en_all[domain]
        have = {**fi_all.get(domain, {}), **vl.our_lang(domain)}
        if domain == "game":
            have = {**game_fi, **have}
            en = {k: v for k, v in en.items() if k not in game_en}
        groups: dict[str, list[str]] = {}
        for k, v in en.items():
            if not isinstance(v, str) or not v.strip() or str(have.get(k, "")).strip():
                continue
            groups.setdefault(v, []).append(k)
        items = [{"id": ks[0], "en": v, "keys": ks, "examples": examples(ks[0])}
                 for v, ks in groups.items() if ks[0] not in skip]
        if not items:
            continue
        existing = sorted(BATCHES.glob(f"{domain}-[0-8][0-9][0-9].json"))  # 9NN = katselmointierät
        n = int(existing[-1].stem.rsplit("-", 1)[1]) if existing else 0
        batch: list[dict] = []
        words = 0
        made = []

        def flush() -> None:
            nonlocal batch, words, n
            if batch:
                n += 1
                p = BATCHES / f"{domain}-{n:03d}.json"
                p.write_text(json.dumps(batch, ensure_ascii=False, indent=1), encoding="utf-8")
                made.append(f"{p.stem} ({len(batch)} tekstiä, {words} sanaa)")
                batch, words = [], 0

        for it in items:
            batch.append(it)
            words += len(it["en"].split())
            if words >= args.words or len(batch) >= args.max_items:
                flush()
        flush()
        nkeys = sum(len(i["keys"]) for i in items)
        total_items += len(items)
        total_keys += nkeys
        print(f"{domain}: {nkeys} avainta, {len(items)} eri tekstiä → " + ", ".join(made))
    print(f"Yhteensä {total_keys} avainta, {total_items} eri tekstiä")


if __name__ == "__main__":
    main()
