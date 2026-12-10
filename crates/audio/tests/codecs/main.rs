// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! Tests of the codecs ported from Lantern Film and Lantern Effect, built as one test binary: each file
//! is a module, as in their original crates.
// Index loops follow the specifications, as in Lantern Film (which allows this lint workspace-wide).
#![allow(clippy::needless_range_loop)]

use lantern_media_testkit as common;
#[macro_use]
mod testkit;

mod aac;
mod ac3_encoder_oracle;
mod ac3_oracle;
mod alac;
mod concealment;
mod file_formats;
mod mp3_decoder_oracle;
mod mp3_encoder_oracle;
mod mpa_oracle;
mod opus;
mod opusenc;
mod packet_encoder;
mod routing_oracle;
mod track_decoder;
#[cfg(feature = "vorbis-encode")]
mod vorbis_encoder_oracle;
