"""Changes to the shared libraries that a rename can't express. Library revisions differ, so
each edit applies only where its text exists."""


def apply(t, _forms):
    def opt(rel, old, new):
        text = t.read(rel)
        if text and old in text and text.count(old) == 1:
            t.replace(rel, old, new)

    suite = "crates/update/src/suite.rs"
    # Lantern PDF never shipped under an earlier name; don't offer to migrate one.
    opt(suite, 'former_ids: &["lanternpdfold"],', "former_ids: &[],")
    opt(suite, 'former_names: &["LanternPdfOld"],', "former_names: &[],")
    opt(suite, "/// Lantern PDF, the PDF reader and organizer (formerly LanternPdfOld).", "/// Lantern PDF, the PDF reader and organizer.")
    # The Lantern launcher has no "AI agents" switch, so don't send people looking for one.
    words = "crates/automation/src/ui/agents/words.rs"
    opt(words, "while Lantern › Settings › AI agents › Let AI agents use Lantern apps is on.",
        "when this window was started with the --control option.")
    opt(words, '"Off: turn on AI agents in Lantern › Settings › AI agents.";',
        '"Off: start the app with --control to let AI agents connect.";')

    # Test data the rename can't keep meaningful: variants that collapsed into one string, and
    # names that were only a case collision while display and file name were the same word.
    opt("crates/update/src/detect/tests.rs", 'v("LanternPdf.AppImage")', 'v("Lantern-PDF.AppImage")')
    opt("crates/update/src/portable/tests.rs", '("Lantern Photo.exe", b"one"', '("Lantern-Photo.exe", b"one"')
    packages = "crates/update/src/packages.rs"
    text = t.read(packages)
    if text:
        head, sep, tail = text.partition("        for url in [\n")
        _, sep2, rest = tail.partition("        ] {\n")
        if sep and sep2 and "lantern.evil" not in text:
            t.write(packages, head + sep + '''            "oci+https://github.com/Bluetwinklez/lantern-pdf",
            "oci+https://github.com/Bluetwinklez/lantern.evil",
            "oci+https://github.com.evil/Bluetwinklez/lantern",
            "https://github.com/Bluetwinklez/lantern",
            "https://example.com/other",
''' + sep2 + rest)
