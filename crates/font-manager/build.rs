// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
fn main() {
    println!("cargo::rerun-if-changed=build.rs");
    // The Arabic sample story's face from the lantern fonts set: only for the stories, and never required, so an app
    // build with `LANTERN_FONTS_REQUIRED=1` doesn't fail over it.
    let stories = std::env::var_os("CARGO_FEATURE_SUITE").is_some();
    let written = lantern_fonts_build::Embed::documents(&["Noto Sans Arabic"]).filter(move |_| stories).required(false).write("story_fonts.rs");
    if let Err(e) = written {
        println!("cargo::error={e}");
    }
}
