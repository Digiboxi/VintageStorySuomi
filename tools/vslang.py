"""Yhteiset apufunktiot Vintage Storyn lang-tiedostojen käsittelyyn."""
from __future__ import annotations

import json
import os
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MOD_DIR = ROOT / "mod"
REPORTS = ROOT / "work" / "reports"

FLATPAK_GAME = Path("/var/lib/flatpak/app/at.vintagestory.VintageStory/x86_64/stable/active/files/extra/vintagestory")
FLATPAK_DATA = Path.home() / ".var/app/at.vintagestory.VintageStory/config/VintagestoryData"

GAME_DIR = Path(os.environ.get("VS_GAME_DIR", FLATPAK_GAME))
DATA_DIR = Path(os.environ.get("VS_DATA_DIR", FLATPAK_DATA))
MODS_DIR = DATA_DIR / "Mods"


def game_version() -> str:
    for p in [*GAME_DIR.glob("version-*.txt"), *GAME_DIR.glob("assets/version-*.txt")]:
        return p.stem.removeprefix("version-")
    return "?"


def _strip_json5(text: str) -> str:
    """Poistaa kommentit ja perävät pilkut (modeissa esiintyy JSON5-tyylisiä tiedostoja)."""
    out, i, n, in_str = [], 0, len(text), False
    while i < n:
        c = text[i]
        if in_str:
            out.append(c)
            if c == "\\" and i + 1 < n:
                out.append(text[i + 1]); i += 2; continue
            if c == '"':
                in_str = False
            i += 1; continue
        if c == '"':
            in_str = True; out.append(c); i += 1; continue
        if text.startswith("//", i):
            while i < n and text[i] != "\n":
                i += 1
            continue
        if text.startswith("/*", i):
            j = text.find("*/", i + 2)
            i = n if j < 0 else j + 2
            continue
        out.append(c); i += 1
    s = "".join(out)
    return re.sub(r",(\s*[}\]])", r"\1", s)


def parse_lang(text: str) -> dict[str, str]:
    text = text.lstrip("\ufeff")
    try:
        data = json.loads(text, strict=False)  # peli sallii ohjausmerkit merkkijonoissa
    except json.JSONDecodeError:
        data = json.loads(_strip_json5(text), strict=False)
    if not isinstance(data, dict):
        raise ValueError("lang-tiedoston juuren pitää olla objekti")
    return data


def load_lang(path: Path) -> dict[str, str]:
    if not path.exists():
        return {}
    return parse_lang(path.read_text(encoding="utf-8"))


def save_lang(path: Path, data: dict[str, str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent="\t") + "\n", encoding="utf-8")


def game_lang(code: str) -> dict[str, str]:
    return load_lang(GAME_DIR / "assets" / "game" / "lang" / f"{code}.json")


def our_lang(domain: str) -> dict[str, str]:
    return load_lang(MOD_DIR / "assets" / domain / "lang" / "fi.json")


LANG_RE = re.compile(r"^assets/([^/]+)/lang/([^/]+)\.json$")


def mod_zips() -> list[Path]:
    return sorted(p for p in MODS_DIR.glob("*.zip") if p.is_file())


def read_zip_langs(zpath: Path, quiet: bool = False) -> dict[str, dict[str, dict[str, str]]]:
    """Palauttaa {domain: {kielikoodi: {avain: arvo}}} modin zipistä."""
    result: dict[str, dict[str, dict[str, str]]] = {}
    with zipfile.ZipFile(zpath) as z:
        for name in z.namelist():
            m = LANG_RE.match(name.replace("\\", "/"))
            if not m:
                continue
            domain, code = m.group(1).lower(), m.group(2).lower()
            try:
                result.setdefault(domain, {})[code] = parse_lang(z.read(name).decode("utf-8-sig"))
            except Exception as e:  # rikkinäinen tiedosto modissa
                if not quiet:
                    print(f"  varoitus: {zpath.name}:{name} ei jäsenny ({e})")
    return result


def prefix_of(key: str) -> str:
    if ":" in key:
        key = key.split(":", 1)[1]
    return re.split(r"[-.]", key, maxsplit=1)[0] or key


OWN_MODID = "suomikaannos"


def _version_key(v: str) -> tuple:
    return tuple(int(x) for x in re.findall(r"\d+", v or "0"))


def installed_mods() -> list[tuple[str, str, Path]]:
    """Asennetut modit (modid, versio, zip), kustakin modid:stä vain uusin versio, ilman tätä modia."""
    best: dict[str, tuple[str, Path]] = {}
    for z in mod_zips():
        try:
            with zipfile.ZipFile(z) as zz:
                names = [n for n in zz.namelist() if n.lower() == "modinfo.json"]
                info = parse_lang(zz.read(names[0]).decode("utf-8-sig")) if names else {}
        except Exception:
            info = {}
        info = {k.lower(): v for k, v in info.items()}
        modid = str(info.get("modid") or z.stem).lower()
        version = str(info.get("version") or "0")
        if modid == OWN_MODID:
            continue
        if modid not in best or _version_key(version) > _version_key(best[modid][0]):
            best[modid] = (version, z)
    return sorted((m, v, z) for m, (v, z) in best.items())


_MOD_LANG_CACHE: dict | None = None


def mods_lang(code: str) -> dict[str, dict[str, str]]:
    """{domain: {avain: arvo}} kaikista asennetuista modeista (uusimmat versiot) annetulla kielellä."""
    global _MOD_LANG_CACHE
    if _MOD_LANG_CACHE is None:
        _MOD_LANG_CACHE = {}
        for _, _, z in installed_mods():
            try:
                for domain, codes in read_zip_langs(z, quiet=True).items():
                    for c, data in codes.items():
                        _MOD_LANG_CACHE.setdefault(c, {}).setdefault(domain, {}).update(data)
            except Exception:
                pass
    return _MOD_LANG_CACHE.get(code, {})


def domain_en(domain: str) -> dict[str, str]:
    """Englanninkielinen vertailu domainille: pelin en.json (game) + modien en.json-tiedostot."""
    mod_en = mods_lang("en").get(domain, {})
    if domain != "game":
        return dict(mod_en)
    en = game_lang("en")  # pelin järjestys ensin, sitten modien lisäämät game-avaimet
    for k, v in mod_en.items():
        en.setdefault(k, v)
    return en
