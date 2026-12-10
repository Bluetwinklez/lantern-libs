// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! The tables `lantern-fonts-build-consumer`'s build.rs generated from the fixture compile and hold
//! the selected faces' bytes.

use lantern_fonts_build_consumer::LANTERN_FONTS;

#[test]
fn generated_table_embeds_the_selected_faces() {
    let names: Vec<String> = LANTERN_FONTS.iter().map(|f| f.name()).collect();
    assert_eq!(names, ["Sans JP Regular", "Sans CJK TC Regular", "Sans CJK HK Regular"]);
    assert_eq!(LANTERN_FONTS[0].bytes, include_bytes!("fixture/lantern-fonts/fonts/sans-jp/SansJP-Regular.ttf"));
    assert_eq!(LANTERN_FONTS[0].scripts, ["Jpan", "Latn"]);
    let indices: Vec<u32> = LANTERN_FONTS.iter().map(|f| f.index).collect();
    assert_eq!(indices, [0, 2, 3]);
    assert_eq!(LANTERN_FONTS[2].bytes, include_bytes!("fixture/lantern-fonts/fonts/sans-cjk/SansCJK.ttc"));
    assert!(LANTERN_FONTS[2].has_script("Hant"));
}

#[test]
fn served_table_names_urls_instead_of_bytes() {
    use lantern_fonts_build_consumer::LANTERN_FONTS_SERVED;
    let faces: Vec<(String, &str, u64)> = LANTERN_FONTS_SERVED.iter().map(|f| (f.name(), f.url, f.size)).collect();
    assert_eq!(
        faces,
        [
            ("Sans JP Regular".to_owned(), "fonts/sans-jp/SansJP-Regular.ttf", 24),
            ("Sans CJK TC Regular".to_owned(), "fonts/sans-cjk/SansCJK.ttc", 28),
            ("Sans CJK HK Regular".to_owned(), "fonts/sans-cjk/SansCJK.ttc", 28),
        ]
    );
    assert_eq!(LANTERN_FONTS_SERVED[2].index, 3);
    assert!(LANTERN_FONTS_SERVED[2].has_script("Hant") && LANTERN_FONTS_SERVED[2].is_cjk());
    assert!(LANTERN_FONTS_SERVED[0].integrity.starts_with("sha256-"));
}
