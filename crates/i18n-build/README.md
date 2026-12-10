# lantern-i18n-build

Embeds the optional [lantern-i18n](https://github.com/Bluetwinklez/lantern-i18n) translation catalogs
from an app's `build.rs`, as the `LANTERN_I18N` table that
[`lantern-i18n`](../i18n/README.md)'s `I18n::new` takes. No dependencies.

Apps never list the lantern-i18n catalog repository in `Cargo.toml`: Cargo would fetch it for every
build. The build reads a local checkout named by `LANTERN_I18N_DIR` instead, following lantern-i18n's
[`docs/integration.md`](upstream file main/docs/integration.md).

| Environment | Result |
|---|---|
| `LANTERN_I18N_DIR` unset or empty | Only the app's own catalogs (`app_dir`), without shared rows; none without them. |
| `LANTERN_I18N_DIR` = a lantern-i18n checkout | Every locale with the app's catalog, with its `common.tsv`, and the locale each regional one falls back to. |
| `LANTERN_I18N_DIR` relative, without `locales/`, or with a catalog that can't be read | `cargo::warning`; the checkout is not used. |
| `LANTERN_I18N_REQUIRED=1` (exactly `1`; other values are ignored) | Error instead when the checkout is unset or can't be used. |

Give `LANTERN_I18N_DIR` as an absolute path: Cargo runs build scripts in the package's directory,
and `include_str!` resolves a relative path against the generated file.

## Using it

`Cargo.toml` (same `rev` as the app's other lantern-libs crates):

```toml
[dependencies]
lantern-i18n = { git = "https://github.com/Bluetwinklez/lantern-libs", rev = "…" }
log = "0.4"

[build-dependencies]
lantern-fonts-build = { git = "https://github.com/Bluetwinklez/lantern-libs", rev = "…", features = ["subset"] }
lantern-i18n-build = { git = "https://github.com/Bluetwinklez/lantern-libs", rev = "…" }
```

`build.rs`, with the interface faces cut to the embedded catalogs by
[`lantern-fonts-build`](../fonts-build/README.md):

```rust
fn main() {
    println!("cargo::rerun-if-changed=build.rs");
    let locales = match lantern_i18n_build::Catalogs::new("lantern-word").write("lantern_i18n.rs") {
        Ok(locales) => locales,
        Err(e) => {
            println!("cargo::error={e}");
            Vec::new()
        }
    };
    let catalogs: Vec<std::path::PathBuf> = locales.iter().flat_map(|l| l.files()).map(Into::into).collect();
    if let Err(e) = lantern_fonts_build::Embed::new().subset_to(catalogs).write("lantern_fonts.rs") {
        println!("cargo::error={e}");
    }
}
```

The crate:

```rust
include!(concat!(env!("OUT_DIR"), "/lantern_i18n.rs"));

pub static I18N: std::sync::LazyLock<lantern_i18n::I18n> = std::sync::LazyLock::new(|| {
    let (i18n, problems) = lantern_i18n::I18n::new(LANTERN_I18N, LANTERN_I18N_OFFERED);
    problems.iter().for_each(|p| log::warn!("translation catalog: {p}"));
    i18n
});
```

The generated file defines two statics:

- `LANTERN_I18N: &[(&str, &str, &str)]`, the same type as `lantern_i18n::Embedded`: (locale, shared
  catalog, the app's catalog) for each embedded locale, `""` for a missing catalog, each embedded
  with `include_str!`.
- `LANTERN_I18N_OFFERED: &[&str]`: the locales with the app's own catalog. An app that keeps its
  own language list passes that to `I18n::new` instead.

`Catalogs::new(app)` reads `locales/<locale>/<app>.tsv` and `common.tsv`; `app` is the catalog
name, lowercase letters, digits and `-`. The builder takes:

- `app_dir(path)`: the app's own catalogs, `<path>/<locale>/<app>.tsv`, for an app that keeps
  some in its repository. Their locales are offered even when the checkout lacks them. When the
  checkout has the same locale's app catalog, the two are merged into one file under `OUT_DIR`:
  the rows here, then the checkout's rows whose context and source text are not defined here by
  a row that lantern-i18n accepts. A row here that lantern-i18n skips (a trailing `…` or placeholders
  that differ from the source text, an `@plural` row with another number of forms than the
  checkout's) leaves the checkout's row in place. Comments and blank lines are left out of the
  merged file, so a problem `check_all` reports in it gives that file's line numbers. A relative
  path is under the package directory. A catalog here that can't be read is always an error.
- `dir(path)` and `required(bool)` override the two environment variables.

`write` returns the embedded `Locale`s (`code`, `shared`, `app`, `offered()`, `files()`).

## Rules

- Locale folders are matched in lowercase. `en` (the English source rows), `pseudo` and names
  starting with `.` are never embedded. Two folders that differ only in case are an error, and so
  is an entry of `locales/` whose type can't be read.
- A locale with only `common.tsv` is embedded only as the parent of a regional locale that has
  the app's catalog: `pt` for `pt-br`, `zh-hant` for `zh-hant-hk`. Only a last subtag of two
  letters or three digits is a region, so `sr-latn` never brings in Cyrillic `sr`. Without the
  parent, `pt-br` would show English where only `pt` has a row.
- Each catalog must be a regular file of UTF-8 text of at most `MAX_CATALOG_BYTES` (8 MiB), with
  a UTF-8 path. Anything else under a catalog's name (a folder, a device, a FIFO) counts as a
  catalog that can't be read, and is never opened.
- Paths are used as given and never canonicalized: on Windows that gives `\\?\C:\…`, which
  `include_str!` can't read.
- `cargo::rerun-if-changed` names the checkout's `locales/` folder and the app's catalog folder,
  which Cargo scans for changes, and `cargo::rerun-if-env-changed` both variables. A path with a
  line break is an error. A checkout without `locales/` is not watched: after adding the folder,
  change `build.rs` or run `cargo clean -p <package>` to rebuild.
- The table is written on every run, empty on an error. Files whose bytes did not change are not
  rewritten, so Cargo does not rebuild the crate that includes them.
