#!/usr/bin/env python3
"""Rebrand an upstream source tree under Lantern names.

    python lantern_rename.py TREE                     # a library tree (no app overlay)
    python lantern_rename.py TREE --app pdfcraft      # an app: also overlay, icons, CI

Safe to run again on a tree it has already processed. Standard library only
(--app also needs Pillow to draw the icons). See README.md next to this file.
"""
import argparse
import datetime
import importlib.util
import json
import re
import shutil
import sys
import time
import uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent
OWNER = "Bluetwinklez"

# stem -> (display suffix, one-word ident). `<stem>craft` becomes "Lantern <suffix>".
STEMS = {
    "pdf": "PDF", "word": "Word", "grid": "Grid", "deck": "Deck", "design": "Design",
    "film": "Film", "photo": "Photo", "vector": "Vector", "fig": "Fig",
    # other upstream apps that the shared libraries mention
    "light": "Light", "effect": "Effect", "sound": "Sound", "cad": "CAD",
}

HEADER_MARK = "Modified from upstream by " + OWNER

# Never rewritten: licences, notices, attributions.
KEEP_NAMES = re.compile(r"^(LICEN[SC]E|NOTICE|COPYING|COPYRIGHT|ATTRIBUTION|OFL|THIRD[-_]PARTY|AUTHORS)"
                        r"(?![A-Za-z])(?![^/]*\.(?:rs|py|js|ts|sh|ps1)$)", re.I)
KEEP_DIRS = {"licenses", "licences", "contributors", ".git", "target"}
# Lines that carry a copyright statement are left as they are.
COPYRIGHT_LINE = re.compile(r'copyright\b|\u00a9|\(c\)\s*\d{4}', re.I)
BINARY_SUFFIXES = {
    ".pdf", ".p12", ".pfx", ".pfb", ".ttf", ".otf", ".ttc", ".woff", ".woff2", ".icc", ".icm",
    ".icns", ".ico", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".tif", ".tiff", ".bmp", ".zip",
    ".gz", ".br", ".brotli", ".bin", ".dat", ".der", ".wasm", ".onnx", ".rten", ".docx", ".xlsx",
    ".pptx", ".psd", ".jp2", ".j2k", ".jpx", ".mp3", ".mp4", ".wav", ".ogg", ".flac",
}

# Strings that are part of saved files (or of test fixtures): renaming them would stop files
# saved earlier from being recognised. They stay exactly as upstream wrote them.
PROTECTED = [
    r"PdfCraftImageCrop",
    r"%PdfCraft(?![A-Za-z])",
    r"pdfcraft:keys",
    r"xmlns:pdfcraft",
    # markers the libraries write into DOCX, PPTX, PDF and AAF files
    r"urn:wordcraft:[A-Za-z0-9_.:-]+",
    r"urn:deckcraft:[A-Za-z0-9_.:-]+",
    r"(?<![\w/-])wordcraft:(?=[a-z?\"])(?!:)",
    r"deckcraft-(?:table-style|comment)",
    r"vectorcraft-editing[.]vectorcraft",
    r"FilmCraft Effect",
    r"https://github\.com/storytold/pdfcraft#xfdf",
    r"PrintCraft (?:Test|Tests)(?![A-Za-z])",
]


def app_forms(stem):
    suffix = STEMS[stem]
    word = suffix.capitalize()
    return {
        "display": f"Lantern {suffix}", "camel": f"Lantern{word}", "lcamel": f"lantern{word}",
        "snake": f"lantern_{stem}", "kebab": f"lantern-{stem}", "upper": f"LANTERN_{stem.upper()}",
    }


def url_rules():
    repo = "github.com/" + OWNER
    rules = [
        (r"https?://(?:www\.)?getartcraft\.com/artcraft-oci\.flatpakrepo", f"https://{repo}/lantern"),
        (r"(?:https?://)?(?:www\.)?getartcraft\.com/apps/(?=[{a-z])", f"https://{repo}/"),
        (r"https?://(?:www\.)?getartcraft\.com[A-Za-z0-9_./-]*", f"https://{repo}/lantern"),
        (r"(?:www\.)?getartcraft\.com", f"{repo}/lantern"),
        (r"https?://discord\.gg/artcraft", f"https://{repo}/lantern/issues"),
        # links to upstream discussions: keep the number, drop the address
        (r"https://github\.com/storytold/[A-Za-z0-9_.-]+/(?:issues|pull)/(\d+)", r"upstream issue \1"),
        (r"https://github\.com/storytold/[A-Za-z0-9_.-]+/(?:blob|tree)/", "upstream file "),
        (r"storytold/craft-ai-integrations", f"{OWNER}/lantern-ai-integrations"),
        (r"storytold/craft-libs", f"{OWNER}/lantern-libs"),
        (r"storytold/craft-fonts", f"{OWNER}/lantern-fonts"),
        (r"storytold/craft-i18n", f"{OWNER}/lantern-i18n"),
        (r"storytold/egui", f"{OWNER}/lantern-egui"),
        (r"storytold/winit", f"{OWNER}/lantern-winit"),
        (r"storytold/winprint\.rs", f"{OWNER}/lantern-winprint"),
        (r"storytold/harfbuzz", f"{OWNER}/lantern-harfbuzz"),
        (r"storytold/acadrust", f"{OWNER}/lantern-acadrust"),
        (r"storytold/indd-utils", f"{OWNER}/lantern-indd-utils"),
        (r"storytold/craft-launcher", f"{OWNER}/lantern"),
        (r"storytold/artcraft(?![A-Za-z-])", f"{OWNER}/lantern"),
        (r"storytold/printcraft", f"{OWNER}/lantern-pdf"),
    ]
    rules += [(rf"storytold/{s}craft", f"{OWNER}/lantern-{s}") for s in STEMS]
    rules += [
        (r"storytold", OWNER),
        (r"ai\.storyteller\.", f"io.github.{OWNER.lower()}."),
        (r"ai\.artcraft\.", f"io.github.{OWNER.lower()}."),
        (r"[Ss]toryteller\.ai", f"{repo}/lantern"),
        (r"Learning Machines LLC", OWNER),
        (r"[Ss]toryteller", OWNER),
    ]
    return rules


def brand_rules():
    return [
        (r"ArtCraft Launcher", "Lantern"),
        (r"ArtCraftLauncher", "Lantern"),
        (r"Crafting Apps", "Lantern apps"),
        (r"artcraft-launcher", "lantern"),
        (r"artcraft_launcher", "lantern"),
        (r"ARTCRAFT", "LANTERN"),
        (r"ArtCraft", "Lantern"),
        (r"Artcraft", "Lantern"),
        (r"artCraft", "lantern"),
        (r"artcraft", "lantern"),
        (r"Craft App Suite", "Lantern app suite"),
    ]


URLS = [(re.compile(p), r) for p, r in url_rules()]
BRAND = [(re.compile(p), r) for p, r in brand_rules()]
APP_RE = re.compile("(" + "|".join(sorted(STEMS, key=len, reverse=True)) + ")(craft)", re.I)
PRINTCRAFT = re.compile("printcraft", re.I)
ALNUM = re.compile(r"[A-Za-z0-9_]")


def ident(c):
    return bool(c) and bool(ALNUM.match(c))


def rename_apps(text, code):
    def sub(m):
        stem = m.group(1).lower()
        f = app_forms(stem)
        token = m.group(0)
        s, e = m.start(), m.end()
        before = text[s - 1] if s else ""
        after = text[e] if e < len(text) else ""
        nxt = text[e + 1] if e + 1 < len(text) else ""
        if token.isupper():
            return f["upper"]
        if token.islower():
            if text.endswith("CARGO_BIN_EXE_", 0, s):
                return f["kebab"]  # cargo names these after the binary, hyphens and all
            if code or before == "_" or after == "_" or text.startswith("::", e):
                return f["snake"]
            return f["kebab"]
        if text.endswith("-Namespace ", 0, s):
            return f["camel"]  # a .NET namespace in a PowerShell script
        if token[0].islower():
            return f["lcamel"]
        # Capitalised: an identifier, a file association id, or the name people read.
        if code or ident(before) or ident(after) or (after == "." and nxt.isupper()):
            return f["camel"]
        return f["display"]

    return APP_RE.sub(sub, text)


def rename_craft(text, code):
    """The shared `craft-*` crates and `Craft*` identifiers."""
    # shared crates whose name would collide with an app (`lantern-pdf`, `lantern-fig`)
    for old, new in (("pdf", "pdfkit"), ("fig", "figfile")):
        text = re.sub(rf"(?<![A-Za-z])craft([-_]){old}(?![a-z0-9])", rf"lantern\g<1>{new}", text)
    text = re.sub(r"(?<![A-Za-z])CRAFT(?![A-Za-z])", "LANTERN", text)
    text = re.sub(r"(?<![A-Z])CRAFT(?=_)", "LANTERN", text)
    text = re.sub(r"(?<![A-Za-z])Craft(?![a-z])", "Lantern", text)
    text = re.sub(r"(?<=[a-z0-9])Craft(?![a-z])", "Lantern", text)
    # craft, craft-x, craft_x, craft::; never crafted, aircraft, handcraft, Minecraft
    text = re.sub(r"(?<![A-Za-z])craft(?![a-z])", "lantern", text)
    text = re.sub(r"(?<![A-Za-z])craft(?=s?\b)", "lantern", text)
    return text


def rewrite(text, code=False):
    for rx, rep in URLS:
        text = rx.sub(rep, text)
    for rx, rep in BRAND:
        text = rx.sub(rep, text)
    text = PRINTCRAFT.sub(lambda m: "LanternPdfOld" if m.group(0)[0].isupper() else "lanternpdfold", text)
    text = rename_apps(text, code)
    text = text.replace("Lantern PDF PDF", "Lantern PDF")  # "PdfCraft PDF workbench"
    return rename_craft(text, code)


# Rust: strings and comments take the "text people read" forms, code takes identifier forms.
RUST_TOKEN = re.compile(
    r"(?P<comment>//[^\n]*|/\*.*?\*/)"
    r"|(?P<raw>(?<![A-Za-z0-9_])[bc]?r(?P<h>#*)\".*?\"(?P=h))"
    r"|(?P<str>[bc]?\"(?:\\.|[^\"\\])*\")"
    r"|(?P<char>b?'(?:\\[^']+|[^\\'\n])')",
    re.S,
)


def rewrite_rust(text, keep_literals):
    out, pos = [], 0
    for m in RUST_TOKEN.finditer(text):
        out.append(rewrite(text[pos:m.start()], code=True))
        token = m.group(0)
        literal = m.lastgroup in ("raw", "str")
        # file-format crates: magic values and extensions inside literals stay readable
        if literal and keep_literals and re.search(r"\.?[a-z]+craft", token) and "storytold" not in token:
            out.append(token)
        else:
            out.append(rewrite(token))
        pos = m.end()
    out.append(rewrite(text[pos:], code=True))
    return "".join(out)


APPS = "|".join(STEMS)
FILE_EXT = r"(?:exe|lnk|log|tsv|png|ico|icns|desktop|json|svg|wxs|wxi|msi|ron|toml|md|txt|zip|dmg|app|pdf|dev|com|org|xml|yml|ps1|dll|pdb|portable|tmp|lock|bak|sock|pid|scratch)\b"
# Where code needs an identifier, not a file name: dotted keys ("lantern_pdf.page_split", a
# framework rule), log filters and targets, which name Rust module paths.
IDENT_STRINGS = [
    re.compile(rf'(?<=[{{])lantern-({APPS})(?=[}}:])'),  # a format-string argument
    re.compile(rf'(?<=io[.]github[.]bluetwinklez[.])lantern-({APPS})(?=[.]nightly)'),
    re.compile(rf'(?<=")lantern-({APPS})(?=\.(?!{FILE_EXT})[a-z_])'),
    re.compile(rf'(?<![-.\w])lantern-({APPS})(?=\*|\s*=(?!=))'),
    re.compile(rf'(?:(?<=level_for\(")|(?<=target: ")|(?<=target\("))lantern-({APPS})(?![\w-])'),
]


def identifier_strings(text):
    for rx in IDENT_STRINGS:
        text = rx.sub(lambda m: f"lantern_{m.group(1)}", text)
    return text


def protect(text, patterns):
    saved = []

    def stash(m):
        saved.append(m.group(0))
        return f"\x00{len(saved) - 1}\x00"

    for rx in patterns:
        text = rx.sub(stash, text)
    return text, saved


def restore(text, saved):
    return re.sub("\x00(\\d+)\x00", lambda m: saved[int(m.group(1))], text)


PROTECT_RX = [re.compile(p) for p in PROTECTED]


TOUCH = re.compile(r"craft|storyt|Learning Machines", re.I)


def transform(text, rel):
    if not TOUCH.search(text):
        return text
    copyright_lines = re.compile(r"^.*(?:" + COPYRIGHT_LINE.pattern + r").*$", re.I | re.M)
    text, saved = protect(text, PROTECT_RX + [copyright_lines])
    if rel.suffix == ".rs":
        keep = any(p.endswith("-format") for p in rel.parts)
        text = identifier_strings(rewrite_rust(text, keep))
    else:
        text = rewrite(text)
    return restore(text, saved)


def new_name(name):
    if KEEP_NAMES.match(name):
        return name
    code = name.endswith(".rs")
    native = re.search(rf"[.](?:{APPS})craft$", name, re.I)
    if native:  # a document in the app's own format keeps its extension
        return new_name(name[: native.start()]) + native.group(0) if name[: native.start()] else name
    return rewrite(name, code=code).replace(" ", "-")


def walk(tree):
    for path in sorted(tree.rglob("*")):
        rel = path.relative_to(tree)
        if any(part in KEEP_DIRS for part in rel.parts):
            continue
        yield path, rel


def header_for(rel, text):
    line = {".rs": "// {}", ".toml": "# {}", ".ps1": "# {}", ".yml": "# {}", ".sh": "# {}",
            ".wxs": "<!-- {} -->", ".wxi": "<!-- {} -->"}.get(rel.suffix)
    if not line or HEADER_MARK in text[:600] or rel.name == "Cargo.lock":
        return text
    head = line.format(f"{HEADER_MARK} (renamed for Lantern); see NOTICE.") + "\n"
    if text.startswith("#!") and not text.startswith("#!["):
        first, _, rest = text.partition("\n")
        return first + "\n" + head + rest
    if text.startswith("<?xml") or text.startswith("\ufeff<?xml"):
        first, _, rest = text.partition("\n")
        return first + "\n" + head + rest
    bom = "\ufeff" if text.startswith("\ufeff") else ""
    return bom + head + text[len(bom):]


def read(path):
    try:
        data = path.read_bytes()
        if b"\x00" in data[:8192]:
            return None
        return data.decode("utf-8")
    except (UnicodeDecodeError, OSError):
        return None


def write(path, text):
    path.write_bytes(text.encode("utf-8"))


def rewrite_contents(tree):
    changed = 0
    for path, rel in walk(tree):
        if not path.is_file() or path.is_symlink():
            continue
        if KEEP_NAMES.match(path.name) or path.suffix.lower() in BINARY_SUFFIXES:
            continue
        if rel.parts[0] == "rename":
            continue
        text = read(path)
        if text is None:
            continue
        new = transform(text, rel)
        if new != text:
            write(path, header_for(rel, new))
            changed += 1
    return changed


def rename_paths(tree):
    # deepest first, so parents are still where we found them
    paths = sorted((p for p, rel in walk(tree) if rel.parts[0] != "rename"), key=lambda p: len(p.parts), reverse=True)
    count = 0
    for path in paths:
        name = new_name(path.name)
        if path.is_dir() and "src" in path.relative_to(tree).parts[:-1] and (path / "mod.rs").exists():
            name = new_name(path.name + ".rs")[:-3]  # a module folder is named like its module
        if name != path.name:
            target = path.with_name(name)
            if target.exists():
                sys.exit(f"rename collision: {path} -> {target}")
            for attempt in range(20):
                try:
                    path.rename(target)
                    break
                except PermissionError:
                    if attempt == 19:
                        raise
                    time.sleep(1)  # a scanner or indexer still holds the folder
            count += 1
    return count


GUID = re.compile(r"\b[0-9A-Fa-f]{8}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{12}\b")


def new_guids(tree, slug):
    """Installer identities of our own: a fixed function of (app, upstream GUID)."""
    done = tree / "packaging" / "windows" / ".lantern-guids.json"
    if done.exists() or not (tree / "packaging" / "windows").is_dir():
        return {}
    table = {}
    for path in (tree / "packaging" / "windows").rglob("*"):
        if path.suffix in (".wxs", ".wxi", ".json"):
            for g in GUID.findall(read(path) or ""):
                table[g.upper()] = str(uuid.uuid5(uuid.NAMESPACE_URL, f"https://github.com/{OWNER}/{slug}#{g.upper()}")).upper()
    if not table:
        return {}
    for path, rel in walk(tree):
        if not path.is_file() or path.suffix.lower() in BINARY_SUFFIXES or KEEP_NAMES.match(path.name):
            continue
        text = read(path)
        if text is None:
            continue
        new = GUID.sub(lambda m: table.get(m.group(0).upper(), m.group(0)), text)
        if new != text:
            write(path, new)
    write(done, json.dumps(table, indent=2) + "\n")
    return table


def map_revs(tree, revs):
    """Point git dependencies at the Lantern mirrors' commits. `revs` maps old sha -> new sha."""
    count = 0
    for path, rel in walk(tree):
        if not path.is_file() or rel.parts[0] == "rename" or not (path.name in ("Cargo.toml", "Cargo.lock") or path.suffix in (".rs", ".rev", ".yml")):
            continue
        text = read(path)
        if text is None:
            continue
        new = text
        for old, sha in revs.items():
            new = new.replace(old, sha)
        if new != text:
            write(path, new)
            count += 1
    return count


def notice(tree, upstream, commit):
    path = tree / "NOTICE"
    text = read(path) if path.exists() else ""
    mark = "---- Lantern modifications ----"
    if mark in text:
        return
    today = datetime.date.today().isoformat()
    text = text.rstrip() + f"""

{mark}
This is a modified version of an upstream project distributed under the MIT OR
Apache-2.0 licences (see the LICENSE files, which are unchanged).
Upstream: {upstream} at {commit}
Modified by {OWNER} on {today}: products, crates, identifiers, user-visible text,
icons, installer identity, update address and build workflows were renamed or
replaced for Lantern. Files changed this way say so in their first lines where the
format allows comments; the git history of this repository starts from the changed
tree. All upstream copyright and third-party attribution notices are retained.
Lantern is not affiliated with or endorsed by the upstream project.
"""
    write(path, text.lstrip("\n") + "")


def leftovers(tree):
    found = {}
    rx = re.compile(r"(?<![A-Za-z])craft(?![a-z])|[a-z]craft(?![a-z])|Craft|CRAFT|storytold|storyteller", re.M)
    for path, rel in walk(tree):
        if not path.is_file() or rel.parts[0] == "rename" or path.suffix.lower() in BINARY_SUFFIXES:
            continue
        if KEEP_NAMES.match(path.name):
            continue
        text = read(path)
        if text is None:
            continue
        for m in rx.finditer(text):
            start = text.rfind("\n", 0, m.start()) + 1
            end = text.find("\n", m.end())
            line = text[start:end if end >= 0 else len(text)].strip()
            if re.search(r"(?i)(minecraft|starcraft|aircraft|handcraft|spacecraft|witchcraft|statecraft|tradecraft|warcraft)", m.string[max(0, m.start() - 12):m.end()]):
                continue
            found.setdefault(rel.as_posix(), []).append(line[:160])
    return found


def load_overlay(stem):
    path = HERE / "apps" / stem / "overlay.py"
    spec = importlib.util.spec_from_file_location(f"overlay_{stem}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Tree:
    """Edits an overlay makes to the already renamed tree. A missing anchor is an error, so that
    an upstream update that moves code is noticed and not silently skipped."""

    def __init__(self, root):
        self.root = root

    def replace(self, rel, old, new, count=1):
        path = self.root / rel
        text = read(path)
        if new and new in text and old not in text.replace(new, ""):
            return
        found = text.count(old)
        if found == 0 and not new:
            return
        if found != count:
            sys.exit(f"overlay: expected {count} of {old!r} in {rel}, found {found}")
        write(path, header_for(Path(rel), text.replace(old, new)))

    def cut(self, rel, start, end):
        """Remove from the line holding `start` up to (not including) the line holding `end`."""
        path = self.root / rel
        text = read(path)
        a = text.find(start)
        if a < 0:
            return
        b = text.find(end, a)
        if b < 0:
            sys.exit(f"overlay: {end!r} not found after {start!r} in {rel}")
        a = text.rfind("\n", 0, a) + 1
        b = text.rfind("\n", 0, b) + 1
        write(path, header_for(Path(rel), text[:a] + text[b:]))

    def write(self, rel, content):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        write(path, content)

    def read(self, rel):
        return read(self.root / rel)

    def delete(self, *rels):
        for rel in rels:
            for path in self.root.glob(rel):
                if path.is_dir():
                    shutil.rmtree(path)
                else:
                    path.unlink()


def drop_i18n_steps(tree):
    """Apps that carry their translations in-tree have no catalog pin to check out."""
    ci = tree / ".github" / "workflows" / "lantern.yml"
    if (tree / "lantern-i18n.rev").exists() or not ci.exists():
        return
    out, skipping = [], False
    for line in read(ci).split(chr(10)):
        if line.startswith(("      - &pins", "      - &i18n")):
            skipping = True
            continue
        if skipping and line.startswith("        "):
            continue
        skipping = False
        if line in ("      - *pins", "      - *i18n") or line.startswith("  LANTERN_I18N_"):
            continue
        out.append(line)
    write(ci, chr(10).join(out))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tree", type=Path)
    ap.add_argument("--app", help="upstream app name, e.g. pdfcraft")
    ap.add_argument("--libs", action="store_true", help="the tree is the shared library workspace")
    ap.add_argument("--revs", type=Path, default=HERE / "revs.json")
    ap.add_argument("--upstream", help="upstream URL, for NOTICE")
    ap.add_argument("--commit", help="upstream tag or commit, for NOTICE")
    ap.add_argument("--report", action="store_true", help="list remaining upstream names")
    args = ap.parse_args()
    tree = args.tree.resolve()
    if not (tree / "Cargo.toml").exists() and not args.report:
        sys.exit(f"{tree} is not a source tree (no Cargo.toml)")

    if args.report:
        found = leftovers(tree)
        for rel, lines in sorted(found.items()):
            print(f"{rel} ({len(lines)}): {lines[0]}")
        print(f"{sum(map(len, found.values()))} lines in {len(found)} files (licence/notice files not counted)")
        return

    # upstream automation needs upstream's secrets and runners; agent notes are not part of the app
    for rel in [".github", "CLAUDE.md", "AGENTS.md", "sonar-project.properties", "docs/brand", "docs/images"]:
        path = tree / rel
        if rel == ".github" and (path / "workflows" / "lantern.yml").exists():
            continue
        if path.is_dir():
            shutil.rmtree(path)
        elif path.exists():
            path.unlink()

    stem = None
    if args.app:
        stem = args.app.lower().removesuffix("craft")
        if stem not in STEMS:
            sys.exit(f"unknown app {args.app}")
        guids = new_guids(tree, f"lantern-{stem}")
        print(f"installer GUIDs replaced: {len(guids)}")

    if stem:
        PROTECT_RX.extend(re.compile(p) for p in getattr(load_overlay(stem), "KEEP", []))
    revs = json.loads(args.revs.read_text(encoding="utf-8")) if args.revs.exists() else {}
    print(f"files rewritten: {rewrite_contents(tree)}")
    print(f"paths renamed: {rename_paths(tree)}")
    print(f"git revisions repointed in {map_revs(tree, revs)} files")
    if args.upstream:
        notice(tree, args.upstream, args.commit or "unknown commit")

    if args.libs:
        load_overlay("libs").apply(Tree(tree), None)
        print("library overlay applied")
    if stem:
        overlay = load_overlay(stem)
        overlay.apply(Tree(tree), app_forms(stem))
        import icons
        print(f"icons drawn: {icons.draw_app(tree, stem)}")
        print("overlay applied")
        drop_i18n_steps(tree)


if __name__ == "__main__":
    sys.path.insert(0, str(HERE))
    main()
