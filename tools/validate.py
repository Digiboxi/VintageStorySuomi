#!/usr/bin/env python3
"""Tarkistaa suomennokset englanninkielistä alkuperäistä vasten.

Virheet (estävät julkaisun):
  - tyhjä tai ei-merkkijono arvo
  - paikkamerkit {0}, {0:0.#}, {npcname} eroavat
  - monikkomuodon {p0:a|b|c} muotojen määrä eroaa
  - VTML-tagit (<a href>, <font>, <br>, <hk> …) tai <hk>-näppäinten sisältö eroaa
  - käsikirjan {{ … }}-fragmentit eroavat
Varoitukset:
  - avainta ei ole englanninkielisessä tiedostossa
  - arvo sama kuin englanniksi / monikkomuodot jätetty englanniksi
  - rivinvaihtojen määrä tai alun/lopun välilyönnit eroavat
  - välilyönti puuttuu linkin ympäriltä, tuplavälilyönti
  - yli 1,6 kertaa englanninkielisen pituinen

Käyttö:
  tools/validate.py                     # projektin modin kaikki fi.json-tiedostot
  tools/validate.py work/x.json --domain game
  tools/validate.py --base              # pelin oma fi.json (laatukatselmointi)
"""
from __future__ import annotations

import argparse
import collections
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vslang as vl  # noqa: E402

HANDBOOK_FRAG = re.compile(r"\{\{.*?\}\}", re.S)
PLACEHOLDER = re.compile(r"\{[^{}]*\}")
PLURAL = re.compile(r"\{p(\d+):(.*)\}", re.S)
TAG = re.compile(r"<\s*(/?)\s*([a-zA-Z]+)([^>]*)>")
HK = re.compile(r"<hk>(.*?)</hk>", re.S | re.I)
WORDCHAR = r"[^\W\d_]"


def split_frags(s: str) -> tuple[list[str], str]:
    return HANDBOOK_FRAG.findall(s), HANDBOOK_FRAG.sub("", s)


def placeholders(s: str) -> tuple[collections.Counter, dict[str, list[str]]]:
    norm: collections.Counter = collections.Counter()
    plurals: dict[str, list[str]] = {}
    for t in PLACEHOLDER.findall(s):
        m = PLURAL.fullmatch(t)
        if m:
            forms = m.group(2).split("|")
            norm[f"{{p{m.group(1)}:<{len(forms)} muotoa>}}"] += 1
            plurals[m.group(1)] = forms
        else:
            norm[t] += 1
    return norm, plurals


def tags(s: str) -> collections.Counter:
    out: collections.Counter = collections.Counter()
    for close, name, attrs in TAG.findall(s):
        name = name.lower()
        if name == "a":
            # handbooksearch:// hakee käsikirjasta pelin kielellä, joten hakusanan saa suomentaa
            attrs = re.sub(r'handbooksearch://[^"\']*', "handbooksearch://…", " ".join(attrs.split()))
        else:
            attrs = " ".join(attrs.replace("/", " ").split())
        if name == "br":
            out["<br>"] += 1
        else:
            out[f"<{close}{name}{(' ' + attrs) if attrs and not close else ''}>"] += 1
    return out


def diff(a: collections.Counter, b: collections.Counter) -> str:
    missing = a - b
    extra = b - a
    parts = []
    if missing:
        parts.append("puuttuu " + ", ".join(sorted(missing)))
    if extra:
        parts.append("ylimääräinen " + ", ".join(sorted(extra)))
    return "; ".join(parts)


def check(key: str, en: str | None, fi) -> tuple[list[str], list[str]]:
    errs: list[str] = []
    warns: list[str] = []
    if not isinstance(fi, str):
        return [f"arvo ei ole merkkijono ({type(fi).__name__})"], []
    if not fi.strip():
        if isinstance(en, str) and not en.strip():
            return [], []  # englanniksikin tyhjä
        return ["tyhjä arvo"], []
    if en is None:
        return [], ["avainta ei ole en.json:ssa"]
    if not isinstance(en, str):
        return [], []

    en_frags, en_rest = split_frags(en)
    fi_frags, fi_rest = split_frags(fi)
    if collections.Counter(en_frags) != collections.Counter(fi_frags):
        errs.append("{{…}}-fragmentit: " + diff(collections.Counter(en_frags), collections.Counter(fi_frags)))

    en_ph, en_pl = placeholders(en_rest)
    fi_ph, fi_pl = placeholders(fi_rest)
    if en_ph != fi_ph:
        errs.append("paikkamerkit: " + diff(en_ph, fi_ph))
    for idx, forms in fi_pl.items():
        if en_pl.get(idx) == forms and any(re.search(WORDCHAR, f) for f in forms):
            warns.append(f"monikkomuoto englanniksi: {{p{idx}:…}}")

    if tags(en_rest) != tags(fi_rest):
        errs.append("tagit: " + diff(tags(en_rest), tags(fi_rest)))
    en_hk, fi_hk = collections.Counter(HK.findall(en)), collections.Counter(HK.findall(fi))
    if en_hk != fi_hk:
        errs.append("<hk>-näppäimet: " + diff(en_hk, fi_hk))

    if fi == en and re.search(WORDCHAR + "{3}", en):
        warns.append("sama kuin englanniksi")
    if en.count("\n") != fi.count("\n"):
        warns.append(f"rivinvaihdot eroavat: {fi.count(chr(10))}, englanniksi {en.count(chr(10))}")
    if (en[:1].isspace(), en[-1:].isspace()) != (fi[:1].isspace(), fi[-1:].isspace()):
        warns.append("alun/lopun välilyönnit eroavat")
    if re.search(WORDCHAR + r"<a\b", fi) and not re.search(WORDCHAR + r"<a\b", en):
        warns.append("välilyönti puuttuu ennen linkkiä")
    if re.search(r"</a>" + WORDCHAR, fi) and not re.search(r"</a>" + WORDCHAR, en):
        warns.append("välilyönti puuttuu linkin jälkeen")
    if "  " in fi and "  " not in en:
        warns.append("tuplavälilyönti")
    plain_en = TAG.sub("", en_rest)
    plain_fi = TAG.sub("", fi_rest)
    if len(plain_en) >= 30 and len(plain_fi) > 1.6 * len(plain_en):
        warns.append(f"pitkä: {len(plain_fi)} merkkiä, englanniksi {len(plain_en)}")
    return errs, warns


def reference_en(domain: str) -> dict[str, str]:
    en = vl.game_lang("en") if domain == "game" else {}
    for z in vl.mod_zips():
        try:
            en = {**vl.read_zip_langs(z, quiet=True).get(domain, {}).get("en", {}), **en}
        except Exception:
            pass
    return en


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="*", type=Path)
    ap.add_argument("--domain", help="tiedostojen domain, jos ei pääteltävissä polusta")
    ap.add_argument("--base", action="store_true", help="tarkista pelin oma fi.json")
    ap.add_argument("--max", type=int, default=40, help="näytettävien rivien enimmäismäärä tiedostoa kohden")
    ap.add_argument("--errors-only", action="store_true")
    args = ap.parse_args()

    targets: list[tuple[Path, str]] = []
    if args.base:
        targets.append((vl.GAME_DIR / "assets/game/lang/fi.json", "game"))
    for f in args.files:
        m = re.search(r"assets/([^/]+)/lang/", f.as_posix())
        dom = args.domain or (m.group(1) if m else None)
        if not dom:
            ap.error(f"{f}: anna --domain")
        targets.append((f, dom))
    if not targets:
        targets = [(p, p.parent.parent.name) for p in sorted(vl.MOD_DIR.glob("assets/*/lang/fi.json"))]

    total_err = 0
    refs: dict[str, dict[str, str]] = {}
    for path, domain in targets:
        en = refs.setdefault(domain, reference_en(domain))
        data = vl.load_lang(path)
        rows = []
        stats = collections.Counter()
        for k, v in data.items():
            errs, warns = check(k, en.get(k), v)
            stats["virhe"] += len(errs)
            for w in warns:
                stats[w.split(":")[0]] += 1
            rows += [(0, "VIRHE", k, e) for e in errs]
            if not args.errors_only:
                rows += [(1, "varoitus", k, w) for w in warns]
        rows.sort(key=lambda r: r[0])
        total_err += stats["virhe"]
        try:
            shown = path.resolve().relative_to(vl.ROOT)
        except ValueError:
            shown = path
        print(f"{shown} [{domain}]: {len(data)} avainta, {stats['virhe']} virhettä")
        for _, lvl, k, msg in rows[: args.max]:
            print(f"  {lvl:8} {k}: {msg}")
        if len(rows) > args.max:
            print(f"  … ja {len(rows) - args.max} riviä lisää")
        warn_stats = {k: n for k, n in stats.items() if k != "virhe" and n}
        if warn_stats:
            print("  Varoitukset:", ", ".join(f"{k} {n}" for k, n in sorted(warn_stats.items(), key=lambda x: -x[1])))
    return 1 if total_err else 0


if __name__ == "__main__":
    sys.exit(main())
