"""Copy the VectorCraft crates the shared libraries depend on into the library tree, with their
workspace-inherited manifest entries written out. Usage: vendor_vector.py VECTORCRAFT LIBS"""
import json, re, shutil, sys, tomllib
from pathlib import Path

CRATES = ["geom", "pathops", "doc", "eps", "color", "effects", "brush", "text", "metafile", "pdf", "render", "three-d", "plugins"]
src, libs = Path(sys.argv[1]), Path(sys.argv[2])
ws = tomllib.loads((src / "Cargo.toml").read_text(encoding="utf-8"))["workspace"]


def toml_value(v):
    if isinstance(v, dict):
        return "{ " + ", ".join(f"{k} = {toml_value(x)}" for k, x in v.items()) + " }"
    return json.dumps(v)


def inline(name, spec):
    base = ws["dependencies"][name]
    base = {"version": base} if isinstance(base, str) else dict(base)
    extra = {k: v for k, v in spec.items() if k != "workspace"}
    features = base.get("features", []) + extra.pop("features", [])
    base.update(extra)
    if features:
        base["features"] = features
    if name.startswith("vectorcraft-"):
        base = {k: v for k, v in base.items() if k in ("optional", "features", "default-features")}
        base = {"path": "../" + name, **base}
    elif name.startswith("craft-"):
        crate = name.removeprefix("craft-")
        base = {k: v for k, v in base.items() if k in ("optional", "features", "default-features")}
        base = {"path": "../" + crate, **base}
    elif "path" in base:
        sys.exit(f"vendor_vector: unexpected path dependency {name}")
    return toml_value(base)


for crate in CRATES:
    out = libs / "crates" / f"vectorcraft-{crate}"
    shutil.copytree(src / "crates" / crate, out, ignore=shutil.ignore_patterns("tests", "examples", "example"))
    manifest = (out / "Cargo.toml").read_text(encoding="utf-8")
    manifest = manifest.replace("version.workspace = true", f'version = "{ws["package"]["version"]}"')
    lines, section, skip = [], "", False
    for line in manifest.splitlines():
        if line.startswith("["):
            section = line.strip()
            skip = "dev-dependencies" in section or section.startswith(("[[test", "[[example", "[[bench"))
        if skip:
            continue
        m = re.match(r"^([A-Za-z0-9_-]+)(\.workspace\s*=\s*true|\s*=\s*\{[^}]*workspace\s*=\s*true[^}]*\})\s*$", line)
        if m and "dependencies" in section:
            name = m.group(1)
            spec = {} if m.group(2).startswith(".") else tomllib.loads("x = " + m.group(2).split("=", 1)[1])["x"]
            line = f"{name} = {inline(name, spec)}"
        lines.append(line)
    (out / "Cargo.toml").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

shutil.copytree(src / "assets" / "fonts", libs / "assets" / "fonts", dirs_exist_ok=True)
for name in ("LICENSE-APACHE", "LICENSE-MIT", "NOTICE"):
    shutil.copy(src / name, libs / "licenses" / f"vector-crates-{name}")

root = (libs / "Cargo.toml").read_text(encoding="utf-8")
root, n = re.subn(r'(?m)^vectorcraft-([a-z-]+) = \{ git = "https://github\.com/storytold/vectorcraft\.git", rev = "[0-9a-f]+" \}$',
                  r'vectorcraft-\1 = { path = "crates/vectorcraft-\1" }', root)
print("workspace entries repointed:", n)
(libs / "Cargo.toml").write_text(root, encoding="utf-8", newline="\n")
