// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! The embedding app sets its name once per process. Exercise the setter in a fresh copy of the test binary.

use std::io::Read;

#[test]
fn the_embedding_app_names_itself_in_app_xml() {
    const CHILD: &str = "LANTERN_DOCX_APP_NAME_CHILD";
    if std::env::var_os(CHILD).is_none() {
        let output = std::process::Command::new(std::env::current_exe().expect("DOCX test executable"))
            .args(["--exact", "application_name::the_embedding_app_names_itself_in_app_xml", "--nocapture"])
            .env(CHILD, "1")
            .output()
            .expect("run the application name test in a fresh process");
        let stdout = String::from_utf8_lossy(&output.stdout);
        let stderr = String::from_utf8_lossy(&output.stderr);
        assert!(output.status.success() && stdout.contains("application name verified"), "{stdout}\n{stderr}");
        return;
    }
    assert_eq!(lantern_docx::application_name(), "Lantern Word", "the default");
    lantern_docx::set_application_name("Example Writer");
    lantern_docx::set_application_name("Other");
    assert_eq!(lantern_docx::application_name(), "Example Writer", "only the first call counts");
    let mut d = lantern_wordmodel::Document::new();
    d.body = vec![lantern_wordmodel::para_block(lantern_wordmodel::Paragraph::with_text("Text", Default::default()))];
    let bytes = lantern_docx::write(&d).unwrap();
    let mut z = zip::ZipArchive::new(std::io::Cursor::new(&bytes)).unwrap();
    let mut app = String::new();
    z.by_name("docProps/app.xml").unwrap().read_to_string(&mut app).unwrap();
    assert!(app.contains("<Application>Example Writer</Application>"), "{app}");
    println!("application name verified");
}
