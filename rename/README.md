# Rebranding an upstream release for Lantern

| File | Purpose |
|---|---|
| `lantern_rename.py` | Renames a source tree (text, paths, git addresses, installer GUIDs), adds the NOTICE entry, runs the overlay |
| `mirror.py` | Publishes one upstream snapshot as a single orphan commit and records `old sha -> new sha` |
| `revs.json` | That record; the rename uses it to repoint `Cargo.toml`, `Cargo.lock` and `*.rev` |
| `vendor_vector.py` | Copies the vector crates the libraries depend on into the library tree |
| `icons.py` | Draws the Lantern icons (needs Pillow) |
| `apps/<app>/overlay.py` | What a rename can't express: links, community cards, branding, CI. `apps/libs` is the same for the libraries |

Python 3.11+. `--app` runs also need Pillow. `gh` must be signed in for publishing.

## Next app (or a new upstream release)

1. Check out the upstream release tag (shallow is enough):
   `git -c core.autocrlf=false clone --depth 1 -b vX.Y.Z https://github.com/storytold/<app> up`
2. Look at the git revisions in its `Cargo.toml`, `Cargo.lock` and `craft-i18n.rev`. Every one must
   be a key of `revs.json`. For a missing one, check that revision out and publish it first:
   - third-party fork (egui, winit, ...): `python mirror.py CHECKOUT lantern-<name> --upstream URL --branch rev-<sha8>`
   - translations: `python mirror.py CHECKOUT lantern-i18n --upstream URL --rename --branch rev-<sha8>`
   - shared libraries: copy the checkout (without `.git`, `.github`), run
     `python vendor_vector.py VECTORCRAFT COPY` and `python lantern_rename.py COPY --libs --upstream URL --commit SHA`,
     commit it on a branch `rev-<sha8>` of lantern-libs (keep this `rename/` folder on `main`), and add
     `"<old sha>": "<new sha>"` to `revs.json`.
3. Write `apps/<stem>/overlay.py` (`<stem>` is `word`, `grid`, ...), starting from `apps/pdf/overlay.py`.
   **First list the app's native file extensions and format markers** in `KEEP` (regular
   expressions that are never rewritten), so files people saved earlier still open. Only the
   `*-format` library crates are protected automatically.
4. `python lantern_rename.py up --app <app> --upstream URL --commit vX.Y.Z`
5. `python lantern_rename.py up --report` lists what still says "craft"; each line should be a
   file-format string, a copyright line or another project's name.
6. Publish: new repository `Bluetwinklez/lantern-<stem>`, one commit, push. The workflow builds,
   tests and releases. An overlay anchor that upstream moved stops the script with a message.

The script is safe to run again on a tree it already processed.

## What is deliberately not renamed

- `LICENSE*`, `NOTICE` (appended to), `ATTRIBUTION*`, `licenses/`, contributor credits and
  copyright lines: required by the MIT / Apache-2.0 licences.
- Markers inside saved files (see `PROTECTED` and each overlay's `KEEP`).
- Format crates and extensions of other upstream apps (`.pcraft`, `.scraft`, ...).
