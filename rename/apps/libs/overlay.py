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
