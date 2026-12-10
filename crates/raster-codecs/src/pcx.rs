// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! PCX compatibility facade; implementation and header probing live in lantern-image-codecs.
use crate::{CodecError, Image, Limits, bridge};
use lantern_image_codecs::Format;

pub fn looks_like_pcx(bytes: &[u8]) -> bool {
    lantern_image_codecs::detect(bytes) == Some(Format::Pcx)
}
pub fn dimensions(bytes: &[u8]) -> Option<(u32, u32)> {
    lantern_image_codecs::pcx_dimensions(bytes)
}
pub fn decode(bytes: &[u8], limits: &Limits) -> Result<Image, CodecError> {
    bridge::format(Format::Pcx, bytes, limits)
}
