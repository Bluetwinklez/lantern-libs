// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! FITS compatibility facade; implementation lives in lantern-image-codecs.
use crate::{CodecError, Image, Limits, bridge};
use lantern_image_codecs::Format;

pub fn looks_like_fits(bytes: &[u8]) -> bool {
    lantern_image_codecs::detect(bytes) == Some(Format::Fits)
}
pub fn has_additional_images(bytes: &[u8]) -> Result<bool, CodecError> {
    lantern_image_codecs::has_unretained_source_data(bytes).map_err(bridge::from_shared_error)
}
pub fn decode(bytes: &[u8], limits: &Limits) -> Result<Image, CodecError> {
    bridge::format(Format::Fits, bytes, limits)
}
pub fn encode(image: &Image) -> Result<Vec<u8>, CodecError> {
    if !matches!(image.layout(), crate::ChannelLayout::Gray | crate::ChannelLayout::Rgb) {
        return Err(CodecError::encode("FITS", format!("FITS cannot store {:?}", image.layout())));
    }
    bridge::encode(image, Format::Fits, &Default::default())
}
