// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! The Lantern app suite as releases know it: each app's id, name and repository.
//!
//! An app that updates itself takes its own entry (`suite::LANTERN_PHOTO`); the launcher takes all
//! of them. Installers use the list to tell a Lantern App's package from anyone else's.

use crate::app::App;

pub const LANTERN_PHOTO: App = App::new("lantern-photo", "Lantern Photo", "Image editing", "Bluetwinklez/lantern-photo");
pub const LANTERN_VECTOR: App = App::new("lantern-vector", "Lantern Vector", "Vector illustration", "Bluetwinklez/lantern-vector");
pub const LANTERN_FILM: App = App::new("lantern-film", "Lantern Film", "Video editing, color and sound", "Bluetwinklez/lantern-film");
pub const LANTERN_LIGHT: App = App::new("lantern-light", "Lantern Light", "Photo library and raw development", "Bluetwinklez/lantern-light");
pub const LANTERN_PDF: App = App {
    former_ids: &[],
    former_names: &[],
    ..App::new("lantern-pdf", "Lantern PDF", "Reading, organizing and protecting PDFs", "Bluetwinklez/lantern-pdf")
};
pub const LANTERN_EFFECT: App = App::new("lantern-effect", "Lantern Effect", "Motion graphics and visual effects", "Bluetwinklez/lantern-effect");
pub const LANTERN_DESIGN: App = App::new("lantern-design", "Lantern Design", "Page layout and publishing", "Bluetwinklez/lantern-design");
pub const LANTERN_FIG: App = App::new("lantern-fig", "Lantern Fig", "Interface design and prototyping", "Bluetwinklez/lantern-fig");
pub const LANTERN_WORD: App = App::new("lantern-word", "Lantern Word", "Writing and document design", "Bluetwinklez/lantern-word");
pub const LANTERN_SOUND: App = App::new("lantern-sound", "Lantern Sound", "Recording, editing and mixing audio", "Bluetwinklez/lantern-sound");
pub const LANTERN_DECK: App = App::new("lantern-deck", "Lantern Deck", "Presentations and slide shows", "Bluetwinklez/lantern-deck");
pub const LANTERN_CAD: App = App::new("lantern-cad", "Lantern CAD", "Computer-aided design and drafting", "Bluetwinklez/lantern-cad");
pub const LANTERN_GRID: App = App::new("lantern-grid", "Lantern Grid", "Spreadsheets and data", "Bluetwinklez/lantern-grid");

/// Lantern, described like a Lantern App so it updates itself with the same machinery
/// (asset names `lantern-<ver>-…`, bundle id `io.github.bluetwinklez.lantern`,
/// `Lantern.app`). Not part of [`SUITE`].
pub const LAUNCHER: App = App::new("lantern", "Lantern", "Installs and updates the Lantern app suite", "Bluetwinklez/lantern");

/// The Lantern app suite, in github.com/Bluetwinklez/lantern's display order.
pub const SUITE: [App; 13] = [
    LANTERN_PHOTO,
    LANTERN_VECTOR,
    LANTERN_FILM,
    LANTERN_LIGHT,
    LANTERN_PDF,
    LANTERN_EFFECT,
    LANTERN_DESIGN,
    LANTERN_FIG,
    LANTERN_WORD,
    LANTERN_SOUND,
    LANTERN_DECK,
    LANTERN_CAD,
    LANTERN_GRID,
];

/// The suite's app with this id.
pub fn by_id(id: &str) -> Option<&'static App> {
    SUITE.iter().find(|a| a.id == id)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn thirteen_apps_with_unique_ids_in_their_own_repos() {
        let mut ids: Vec<_> = SUITE.iter().map(|a| a.id).collect();
        ids.sort_unstable();
        ids.dedup();
        assert_eq!(ids.len(), SUITE.len());
        for a in &SUITE {
            assert_eq!(a.repo, format!("Bluetwinklez/{}", a.id));
            assert_eq!(a.name.to_lowercase(), a.id);
        }
        assert!(by_id(LAUNCHER.id).is_none());
        assert_eq!(by_id("lantern-pdf").map(|a| a.former_ids), Some(&["lanternpdfold"][..]));
    }
}
