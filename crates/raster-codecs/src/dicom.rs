// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! DICOM compatibility facade; implementation and detection live in lantern-image-codecs.
use crate::{CodecError, Image, Limits, bridge};
use lantern_image_codecs::Format;

pub fn is_dicom(bytes: &[u8]) -> bool {
    lantern_image_codecs::detect(bytes) == Some(Format::Dicom)
}
pub fn decode(bytes: &[u8], limits: &Limits) -> Result<Image, CodecError> {
    bridge::format(Format::Dicom, bytes, limits)
}
