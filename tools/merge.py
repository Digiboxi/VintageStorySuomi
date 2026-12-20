#!/usr/bin/env python3
"""Yhdistää käännöserät modin lang-tiedostoihin.

- work/out/*.json (pelin erät ja korjaukset)  → mod/assets/game/lang/fi.json
- work/out/mods/<domain>-NNN.json (modien erät) → mod/assets/<domain>/lang/fi.json.
  Modierässä avain on tekstin ensimmäinen avain (id). Käännös levitetään kaikkiin
  avaimiin, joilla sama englanninkielinen teksti esiintyy (work/batches/mods/<sama nimi>.json).

Jokainen avain tarkistetaan validate.check-funktiolla. Virheelliset ja tuntemattomat
avaimet hylätään ja listataan. Avaimet tallennetaan englanninkielisen tiedoston järjestyksessä.

Käyttö: tools/merge.py [--check] [tiedosto ...]   (oletus: kaikki erät)
  --check  vain tarkistus, ei kirjoita mitään (rinnakkaisille kääntäjille)
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vslang as vl  # noqa: E402
from validate import check  # noqa: E402

OUT = vl.ROOT / "work" / "out"
MOD_BATCHES = vl.ROOT / "work" / "batches" / "mods"


def expand(f: Path, data: dict[str, str]) -> dict[str, str]:
    """Modierän id → kaikki saman tekstin avaimet."""
    batch = MOD_BATCHES / f.name
    if not batch.exists():
        return data
    import json
    keys = {it["id"]: it["keys"] for it in json.loads(batch.read_text(encoding="utf-8"))}
    out: dict[str, str] = {}
    for k, v in data.items():
        for kk in keys.get(k, [k]):
            out[kk] = v
    return out


def main() -> int:
    argv = sys.argv[1:]
    check_only = "--check" in argv
    argv = [a for a in argv if a != "--check"]
    files = [Path(a) for a in argv] or sorted(OUT.glob("*.json")) + sorted((OUT / "mods").glob("*.json"))
    targets: dict[str, dict[str, str]] = {}
    refs: dict[str, dict[str, str]] = {}
    stats = {"added": 0, "changed": 0, "rejected": 0}
    for f in files:
        is_mod = f.parent.name == "mods"
        domain = f.stem.rsplit("-", 1)[0] if is_mod else "game"
        en = refs.setdefault(domain, vl.domain_en(domain) if is_mod or domain != "game" else vl.game_lang("en"))
        if is_mod and domain == "game":
            en = refs["game"] = {**vl.domain_en("game")}
        ours = targets.setdefault(domain, vl.our_lang(domain))
        try:
            data = vl.load_lang(f)
        except Exception as e:
            print(f"{f.name}: EI JÄSENNY ({e})")
            stats["rejected"] += 1
            continue
        if is_mod:
            data = expand(f, data)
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
                stats["changed"] += ours[k] != v
            else:
                stats["added"] += 1
            ours[k] = v
        stats["rejected"] += len(bad)
        print(f"{f.name}: {len(data)} avainta, hylätty {len(bad)}")
        for k, msg in bad[:10]:
            print(f"    {k}: {msg}")
    for domain, ours in ([] if check_only else targets.items()):
        en = vl.domain_en(domain)
        order = {k: i for i, k in enumerate(en)}
        path = vl.MOD_DIR / "assets" / domain / "lang" / "fi.json"
        vl.save_lang(path, dict(sorted(ours.items(), key=lambda kv: order.get(kv[0], 1 << 30))))
        print(f"  {path.relative_to(vl.ROOT)}: {len(ours)} avainta")
    print(f"Yhteensä: lisätty {stats['added']}, muutettu {stats['changed']}, hylätty {stats['rejected']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
