// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! Which app an installer or an update works on.

/// A Lantern App, as its releases and installers know it.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct App {
    /// Machine name: repo, binary, package and asset stem (`lantern-photo`).
    pub id: &'static str,
    /// Display name (`Lantern Photo`).
    pub name: &'static str,
    /// What it's for, in a few words (English). Written into the menu entries installers add.
    pub tagline: &'static str,
    /// GitHub `owner/repo`. Releases are only ever downloaded from this repository.
    pub repo: &'static str,
    /// Older names its release assets may carry (Lantern PDF shipped as LanternPdfOld until 0.2.1).
    pub former_ids: &'static [&'static str],
    /// Older display names its installers registered (Lantern PDF's MSI said LanternPdfOld until 0.2.1).
    pub former_names: &'static [&'static str],
    /// Its 128 px PNG icon, for the menu entry written beside an AppImage. `None`: no icon.
    pub icon_png: Option<&'static [u8]>,
    /// Its accent colour (sRGB), for the update prompt's buttons and highlights: the app's brand
    /// colour, as Lantern shows it. `None`: the default blue.
    pub accent: Option<[u8; 3]>,
    /// Who makes it, shown as "by <developer>" in the update prompt. [`DEVELOPER`] unless the app
    /// says otherwise.
    pub developer: &'static str,
    /// Existing package identity when it differs from the suite's `io.github.bluetwinklez.<id>` convention.
    pub bundle_id_override: Option<&'static str>,
}

/// The developer of every app in the Bluetwinklez organisation.
pub const DEVELOPER: &str = "Lantern";

impl App {
    /// An app with no former names and no icon.
    pub const fn new(id: &'static str, name: &'static str, tagline: &'static str, repo: &'static str) -> Self {
        Self {
            id,
            name,
            tagline,
            repo,
            former_ids: &[],
            former_names: &[],
            icon_png: None,
            accent: None,
            developer: DEVELOPER,
            bundle_id_override: None,
        }
    }

    /// macOS bundle id, Flatpak id and Linux desktop-file id; defaults to `io.github.bluetwinklez.<id>`.
    pub fn bundle_id(&self) -> String {
        self.bundle_id_override.map_or_else(|| format!("io.github.bluetwinklez.{}", self.id), str::to_owned)
    }

    pub fn releases_url(&self) -> String {
        format!("https://github.com/{}/releases", self.repo)
    }

    pub fn repo_url(&self) -> String {
        format!("https://github.com/{}", self.repo)
    }

    /// The app's page on github.com/Bluetwinklez/lantern.
    pub fn website(&self) -> String {
        format!("https://github.com/Bluetwinklez/{}", self.id)
    }

    /// Asset stems this app's releases may use, current first.
    pub fn stems(&self) -> impl Iterator<Item = &'static str> + '_ {
        std::iter::once(self.id).chain(self.former_ids.iter().copied())
    }

    /// Display names this app's installers may have registered, current first.
    pub fn names(&self) -> impl Iterator<Item = &'static str> + '_ {
        std::iter::once(self.name).chain(self.former_names.iter().copied())
    }

    /// Looks up an app in the Lantern app suite catalog by its id.
    pub fn by_id(id: &str) -> Option<&'static App> {
        crate::suite::by_id(id)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn an_existing_package_identity_does_not_change_its_release_stem() {
        let app = App { bundle_id_override: Some("io.github.bluetwinklez.app"), ..App::new("lantern", "Lantern", "Create", "Bluetwinklez/lantern") };
        assert_eq!(app.bundle_id(), "io.github.bluetwinklez.app");
        assert_eq!(app.stems().collect::<Vec<_>>(), ["lantern"]);
        assert_eq!(App::new("lantern-photo", "Lantern Photo", "Photos", "Bluetwinklez/lantern-photo").bundle_id(), "io.github.bluetwinklez.lantern-photo");
    }

    #[test]
    fn former_names_follow_the_current_one() {
        let pdf =
            App { former_ids: &["lanternpdfold"], former_names: &["LanternPdfOld"], ..App::new("lantern-pdf", "Lantern PDF", "PDFs", "Bluetwinklez/lantern-pdf") };
        assert_eq!(pdf.stems().collect::<Vec<_>>(), ["lantern-pdf", "lanternpdfold"]);
        assert_eq!(pdf.names().collect::<Vec<_>>(), ["Lantern PDF", "LanternPdfOld"]);
        assert_eq!(pdf.bundle_id(), "io.github.bluetwinklez.lantern-pdf");
        assert_eq!(pdf.releases_url(), "https://github.com/Bluetwinklez/lantern-pdf/releases");
    }
}
