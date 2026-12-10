// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
#![no_main]

use libfuzzer_sys::fuzz_target;

// The whole native reader (archive, object stream, model) and the preview, on arbitrary bytes.
fuzz_target!(|bytes: &[u8]| {
    let _ = lantern_affinity::container::header(bytes);
    let _ = lantern_affinity::preview(bytes);
    let _ = lantern_affinity::read(bytes, lantern_affinity::Limits { max_entry: 16 << 20, max_total: 64 << 20, max_pixel_bytes: 256 << 20 });
});
