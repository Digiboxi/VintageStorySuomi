#!/usr/bin/env python3
"""Jakaa puuttuvat käännökset eriin kääntäjille.

Erät tehdään en.json:n järjestyksessä, jotta toisiinsa liittyvät tekstit ovat samassa erässä.
Jokaiseen avaimeen liitetään enintään 3 samankaltaista jo käännettyä avainta (examples),
jotta sanavalinnat pysyvät yhtenäisinä.

Tulos:
  work/batches/bNNN.json   [{"key", "en", "examples": [[avain, en, fi], ...]}, ...]
  work/termbase.tsv        lyhyiden tekstien en → fi (yleisin käännös)
Käännökset kirjoitetaan tiedostoon work/out/bNNN.json ({avain: suomennos}).

Käyttö: tools/chunk.py [--words 2500] [--max-keys 250]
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

BATCHES = vl.ROOT / "work" / "batches"
OUT = vl.ROOT / "work" / "out"


def tokens(key: str) -> list[str]:
    key = key.split(":", 1)[-1]
    return [t for t in re.split(r"[-_.*]+", key.lower()) if t]


def done_keys() -> set[str]:
    keys: set[str] = set()
    for p in OUT.glob("*.json"):
        try:
            keys |= set(vl.load_lang(p))
        except Exception:
            pass
    return keys


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--words", type=int, default=2500)
    ap.add_argument("--max-keys", type=int, default=250)
    args = ap.parse_args()

    en = vl.game_lang("en")
    fi = {**vl.game_lang("fi"), **vl.our_lang("game")}
    translated = {k: v for k, v in fi.items() if k in en and isinstance(v, str) and v.strip() and v != en[k]}
    skip = done_keys()
    missing = [k for k in en if str(en[k]).strip() and k not in translated and k not in skip and not str(fi.get(k, "")).strip()]

    # samankaltaisten avainten indeksi
    index: dict[str, list[str]] = collections.defaultdict(list)
    for k in translated:
        for t in set(tokens(k)):
            index[t].append(k)

    def examples(key: str) -> list[list[str]]:
        toks = tokens(key)
        if len(toks) < 2:
            return []
        score: collections.Counter = collections.Counter()
        for t in set(toks):
            cands = index.get(t, [])
            if len(cands) > 3000:
                continue
            w = 1.0 / (1 + len(cands) ** 0.5)
            for c in cands:
                score[c] += w + (2 if tokens(c)[:1] == toks[:1] else 0) * w
        return [[c, en[c], translated[c]] for c, _ in score.most_common(3)]

    # termipankki
    tb: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for k, v in translated.items():
        e = en[k]
        if isinstance(e, str) and len(e.split()) <= 4 and "{" not in e and "<" not in e:
            tb[e.strip()][v.strip()] += 1
    (vl.ROOT / "work").mkdir(exist_ok=True)
    with open(vl.ROOT / "work" / "termbase.tsv", "w", encoding="utf-8") as f:
        for e in sorted(tb, key=str.lower):
            f.write(f"{e}\t{tb[e].most_common(1)[0][0]}\n")

    BATCHES.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    existing = sorted(BATCHES.glob("b*.json"))
    n = int(existing[-1].stem[1:]) if existing else 0

    batch: list[dict] = []
    words = 0
    made = []

    def flush() -> None:
        nonlocal batch, words, n
        if not batch:
            return
        n += 1
        p = BATCHES / f"b{n:03d}.json"
        p.write_text(json.dumps(batch, ensure_ascii=False, indent=1), encoding="utf-8")
        made.append((p.name, len(batch), words, batch[0]["key"], batch[-1]["key"]))
        batch, words = [], 0

    for k in missing:
        v = en[k]
        batch.append({"key": k, "en": v, "examples": examples(k)})
        words += len(str(v).split())
        if words >= args.words or len(batch) >= args.max_keys:
            flush()
    flush()

    print(f"Puuttuu {len(missing)} avainta (jo työn alla/valmiina work/out: {len(skip)}). Uusia eriä {len(made)}:")
    for name, cnt, w, first, last in made:
        print(f"  {name}: {cnt:4} avainta, {w:5} sanaa  {first} … {last}")
    print(f"Termipankki: work/termbase.tsv ({len(tb)} termiä)")


if __name__ == "__main__":
    main()
