#!/usr/bin/env python3
"""Vertaa englanninkielisiä tekstejä suomennoksiin ja kirjoittaa työjonot.

Suomennokseksi lasketaan pelin oma fi.json + tämän projektin modin fi.json
(modin arvo voittaa). Tulokset: work/reports/*.json ja yhteenveto ruudulle.

Käyttö: tools/extract.py [--no-mods]
"""
from __future__ import annotations

import argparse
import collections
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vslang as vl  # noqa: E402


def game_report() -> dict:
    en = vl.game_lang("en")
    base_fi = vl.game_lang("fi")
    ours = vl.our_lang("game")
    fi = {**base_fi, **ours}

    missing = {k: v for k, v in en.items() if str(v).strip() and not str(fi.get(k, "")).strip()}
    same = {k: v for k, v in en.items() if k in fi and fi[k] == v and k not in ours}
    obsolete_base = sorted(set(base_fi) - set(en))
    unknown_ours = sorted(set(ours) - set(vl.domain_en("game")))  # modien game-avaimet sallitaan

    report = {
        "version": vl.game_version(),
        "counts": {
            "en": len(en), "base_fi": len(base_fi), "ours": len(ours),
            "translated": len(en) - len(missing), "missing": len(missing),
            "same_as_en": len(same), "obsolete_base": len(obsolete_base),
            "unknown_ours": len(unknown_ours),
            "missing_words": sum(len(v.split()) for v in missing.values()),
        },
        "missing_by_prefix": collections.Counter(vl.prefix_of(k) for k in missing).most_common(),
        "obsolete_base": obsolete_base,
        "unknown_ours": unknown_ours,
    }
    vl.save_lang(vl.REPORTS / "game-missing.json", missing)
    vl.save_lang(vl.REPORTS / "game-same-as-en.json", same)
    return report


def mods_report() -> list[dict]:
    base_fi = vl.game_lang("fi")
    rows = []
    for z in vl.mod_zips():
        try:
            langs = vl.read_zip_langs(z)
        except Exception as e:
            rows.append({"mod": z.name, "error": str(e)})
            continue
        for domain, codes in sorted(langs.items()):
            en = codes.get("en")
            if not en:
                continue
            fi = {**codes.get("fi", {}), **vl.our_lang(domain)}
            if domain == "game":
                fi = {**base_fi, **fi}
            missing = {k: v for k, v in en.items() if not str(fi.get(k, "")).strip()}
            rows.append({
                "mod": z.name, "domain": domain, "en": len(en),
                "has_fi_in_zip": "fi" in codes, "missing": len(missing),
                "missing_words": sum(len(str(v).split()) for v in missing.values()),
            })
            if missing:
                vl.save_lang(vl.REPORTS / "mods" / f"{z.stem}__{domain}-missing.json", missing)
    return rows


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--no-mods", action="store_true", help="älä käy läpi asennettuja modeja")
    args = ap.parse_args()

    g = game_report()
    c = g["counts"]
    print(f"Peli {g['version']}: {c['translated']}/{c['en']} käännetty "
          f"({100 * c['translated'] / c['en']:.1f} %), puuttuu {c['missing']} "
          f"(~{c['missing_words']} sanaa), samoja kuin en {c['same_as_en']}, "
          f"omassa modissa {c['ours']} avainta")
    if c["unknown_ours"]:
        print(f"  VAROITUS: omassa modissa {c['unknown_ours']} avainta, joita ei ole en.json:ssa: "
              + ", ".join(g["unknown_ours"][:10]))
    print("  Puuttuvat prefikseittäin:", ", ".join(f"{p} {n}" for p, n in g["missing_by_prefix"][:15]))

    rows = [] if args.no_mods else mods_report()
    if rows:
        print(f"\nModit ({vl.MODS_DIR}):")
        for r in rows:
            if "error" in r:
                print(f"  {r['mod']}: VIRHE {r['error']}")
            elif r["missing"]:
                print(f"  {r['mod']} [{r['domain']}]: puuttuu {r['missing']}/{r['en']} (~{r['missing_words']} sanaa)"
                      + ("" if r["has_fi_in_zip"] else ", ei fi.json:ia"))
        done = [r for r in rows if "error" not in r and not r["missing"]]
        if done:
            print("  Valmiit:", ", ".join(f"{r['mod']} [{r['domain']}]" for r in done))

    vl.REPORTS.mkdir(parents=True, exist_ok=True)
    (vl.REPORTS / "summary.json").write_text(
        json.dumps({"game": g, "mods": rows}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nRaportit: {vl.REPORTS.relative_to(vl.ROOT)}/")


if __name__ == "__main__":
    main()
