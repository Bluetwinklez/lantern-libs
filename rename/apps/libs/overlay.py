"""Changes to the shared libraries that a rename can't express."""


def apply(t, _forms):
    suite = "crates/update/src/suite.rs"
    # Lantern PDF never shipped under an earlier name; don't offer to migrate one.
    t.replace(suite, 'former_ids: &["lanternpdfold"],', "former_ids: &[],")
    t.replace(suite, 'former_names: &["LanternPdfOld"],', "former_names: &[],")
    t.replace(suite, "/// Lantern PDF, the PDF reader and organizer (formerly LanternPdfOld).", "/// Lantern PDF, the PDF reader and organizer.")
    # The Lantern launcher has no "AI agents" switch, so don't send people looking for one.
    words = "crates/automation/src/ui/agents/words.rs"
    t.replace(words, "while Lantern › Settings › AI agents › Let AI agents use Lantern apps is on.",
              "when this window was started with the --control option.")
    t.replace(words, '"Off: turn on AI agents in Lantern › Settings › AI agents.";',
              '"Off: start the app with --control to let AI agents connect.";')

    # Test data the rename can't keep meaningful: variants that collapsed into one string, and
    # names that were only a case collision while display and file name were the same word.
    t.replace("crates/update/src/detect/tests.rs", 'v("LanternPdf.AppImage")', 'v("Lantern-PDF.AppImage")')
    t.replace("crates/update/src/portable/tests.rs", '("Lantern Photo.exe", b"one"', '("Lantern-Photo.exe", b"one"')
    packages = "crates/update/src/packages.rs"
    text = t.read(packages)
    head, sep, tail = text.partition("        for url in [\n")
    if sep:
        _, sep2, rest = tail.partition("        ] {\n")
        assert sep2, "remote url test moved"
        t.write(packages, head + sep + '''            "oci+https://github.com/Bluetwinklez/lantern-pdf",
            "oci+https://github.com/Bluetwinklez/lantern.evil",
            "oci+https://github.com.evil/Bluetwinklez/lantern",
            "https://github.com/Bluetwinklez/lantern",
            "https://example.com/other",
''' + sep2 + rest)
