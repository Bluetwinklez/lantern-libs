// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! The lantern libraries in one dependency. Turn on one feature per crate and `ui` for their
//! egui side; import through `lantern::<crate>`.
#![warn(missing_docs)]

pub mod egui_fork;

#[cfg(all(feature = "ui-system_fonts", target_arch = "wasm32"))]
compile_error!("`ui-system_fonts` is desktop-only: the system font index needs fontique, which has no web build");
#[cfg(feature = "aaf")]
pub use lantern_aaf as aaf;
#[cfg(feature = "aep")]
pub use lantern_aep as aep;
#[cfg(feature = "affinity")]
pub use lantern_affinity as affinity;
#[cfg(feature = "ai")]
pub use lantern_ai as ai;
#[cfg(feature = "ai-core")]
pub use lantern_ai_core as ai_core;
#[cfg(feature = "android-res")]
pub use lantern_android_res as android_res;
#[cfg(feature = "anicraft-format")]
pub use lantern_anicraft_format as anicraft_format;
#[cfg(feature = "asr")]
pub use lantern_asr as asr;
#[cfg(feature = "assuan")]
pub use lantern_assuan as assuan;
#[cfg(feature = "atomic")]
pub use lantern_atomic as atomic;
#[cfg(feature = "audio")]
pub use lantern_audio as audio;
#[cfg(feature = "audio-dsp")]
pub use lantern_audio_dsp as audio_dsp;
#[cfg(feature = "automation")]
pub use lantern_automation as automation;
#[cfg(feature = "avid-media-composer")]
pub use lantern_avid_media_composer as avid_media_composer;
pub use lantern_behavior as behavior;
#[cfg(feature = "ber")]
pub use lantern_ber as ber;
#[cfg(feature = "browse")]
pub use lantern_browse as browse;
#[cfg(feature = "captions")]
pub use lantern_captions as captions;
#[cfg(feature = "cdr")]
pub use lantern_cdr as cdr;
#[cfg(feature = "cfb")]
pub use lantern_cfb as cfb;
#[cfg(feature = "cloud")]
pub use lantern_cloud as cloud;
#[cfg(feature = "cloud-local")]
pub use lantern_cloud_local as cloud_local;
#[cfg(feature = "cloud-ui")]
pub use lantern_cloud_ui as cloud_ui;
#[cfg(feature = "cms")]
pub use lantern_cms as cms;
#[cfg(feature = "codepage")]
pub use lantern_codepage as codepage;
#[cfg(feature = "color")]
pub use lantern_color as color;
#[cfg(feature = "color-transform")]
pub use lantern_color_transform as color_transform;
#[cfg(feature = "color-ui")]
pub use lantern_color_ui as color_ui;
#[cfg(feature = "control")]
pub use lantern_control as control;
#[cfg(feature = "control-protocol")]
pub use lantern_control_protocol as control_protocol;
#[cfg(feature = "crop-geom")]
pub use lantern_crop_geom as crop_geom;
#[cfg(feature = "crs")]
pub use lantern_crs as crs;
#[cfg(feature = "crw")]
pub use lantern_crw as crw;
#[cfg(feature = "csv")]
pub use lantern_csv as csv;
#[cfg(feature = "dav")]
pub use lantern_dav as dav;
#[cfg(feature = "dds")]
pub use lantern_dds as dds;
#[cfg(feature = "lantern-deck-format")]
pub use lantern_lantern_deck_format as lantern_deck_format;
#[cfg(feature = "lantern-design-format")]
pub use lantern_lantern_design_format as lantern_design_format;
#[cfg(feature = "develop")]
pub use lantern_develop as develop;
#[cfg(feature = "develop-model")]
pub use lantern_develop_model as develop_model;
#[cfg(feature = "dex")]
pub use lantern_dex as dex;
#[cfg(feature = "dialogs")]
pub use lantern_dialogs as dialogs;
#[cfg(feature = "doc")]
pub use lantern_doc as doc;
#[cfg(feature = "doc-binary")]
pub use lantern_doc_binary as doc_binary;
#[cfg(feature = "docpath")]
pub use lantern_docpath as docpath;
#[cfg(feature = "document-bundle")]
pub use lantern_document_bundle as document_bundle;
#[cfg(feature = "docx")]
pub use lantern_docx as docx;
#[cfg(feature = "dpx")]
pub use lantern_dpx as dpx;
#[cfg(feature = "draw")]
pub use lantern_draw as draw;
#[cfg(feature = "drawingml")]
pub use lantern_drawingml as drawingml;
#[cfg(feature = "dwg")]
pub use lantern_dwg as dwg;
#[cfg(feature = "dxf")]
pub use lantern_dxf as dxf;
#[cfg(feature = "ease")]
pub use lantern_ease as ease;
#[cfg(feature = "ecproj-format")]
pub use lantern_ecproj_format as ecproj_format;
#[cfg(feature = "elf")]
pub use lantern_elf as elf;
#[cfg(feature = "eps")]
pub use lantern_eps as eps;
#[cfg(feature = "epub")]
pub use lantern_epub as epub;
#[cfg(feature = "esign")]
pub use lantern_esign as esign;
#[cfg(feature = "evm")]
pub use lantern_evm as evm;
#[cfg(feature = "ews")]
pub use lantern_ews as ews;
#[cfg(feature = "exr")]
pub use lantern_exr as exr;
#[cfg(feature = "fcproj-format")]
pub use lantern_fcproj_format as fcproj_format;
#[cfg(feature = "fig")]
pub use lantern_figfile as fig;
#[cfg(feature = "lantern-fig-format")]
pub use lantern_lantern_fig_format as lantern_fig_format;
#[cfg(feature = "figma-rest")]
pub use lantern_figma_rest as figma_rest;
#[cfg(feature = "file-formats")]
pub use lantern_file_formats as file_formats;
#[cfg(feature = "file-import")]
pub use lantern_file_import as file_import;
#[cfg(feature = "flags")]
pub use lantern_flags as flags;
#[cfg(feature = "flow")]
pub use lantern_flow as flow;
#[cfg(feature = "font-catalog")]
pub use lantern_font_catalog as font_catalog;
#[cfg(feature = "font-manager")]
pub use lantern_font_manager as font_manager;
#[cfg(feature = "font-os-windows")]
pub use lantern_font_os_windows as font_os_windows;
#[cfg(feature = "font-store")]
pub use lantern_font_store as font_store;
#[cfg(feature = "font-subset")]
pub use lantern_font_subset as font_subset;
#[cfg(feature = "format")]
pub use lantern_format as format;
#[cfg(feature = "frame")]
pub use lantern_frame as frame;
#[cfg(feature = "gainmap")]
pub use lantern_gainmap as gainmap;
#[cfg(feature = "gcode")]
pub use lantern_gcode as gcode;
#[cfg(feature = "geom")]
pub use lantern_geom as geom;
#[cfg(feature = "gif")]
pub use lantern_gif as gif;
#[cfg(feature = "gpu")]
pub use lantern_gpu as gpu;
#[cfg(feature = "gpu-device")]
pub use lantern_gpu_device as gpu_device;
#[cfg(feature = "gpu-null")]
pub use lantern_gpu_null as gpu_null;
#[cfg(feature = "gpu-providers")]
pub use lantern_gpu_providers as gpu_providers;
#[cfg(feature = "gpu-wgpu")]
pub use lantern_gpu_wgpu as gpu_wgpu;
#[cfg(feature = "gpu-yuv")]
pub use lantern_gpu_yuv as gpu_yuv;
#[cfg(feature = "lantern-grid-format")]
pub use lantern_lantern_grid_format as lantern_grid_format;
#[cfg(feature = "gzip")]
pub use lantern_gzip as gzip;
#[cfg(feature = "har")]
pub use lantern_har as har;
#[cfg(feature = "hdr")]
pub use lantern_hdr as hdr;
#[cfg(feature = "heif")]
pub use lantern_heif as heif;
pub use lantern_host as host;
#[cfg(feature = "html")]
pub use lantern_html as html;
#[cfg(feature = "http-url")]
pub use lantern_http_url as http_url;
pub use lantern_i18n as i18n;
#[cfg(feature = "i18n-build")]
pub use lantern_i18n_build as i18n_build;
#[cfg(feature = "ical")]
pub use lantern_ical as ical;
#[cfg(feature = "idml")]
pub use lantern_idml as idml;
#[cfg(feature = "image-codecs")]
pub use lantern_image_codecs as image_codecs;
#[cfg(feature = "imaging")]
pub use lantern_imaging as imaging;
#[cfg(feature = "indd")]
pub use lantern_indd as indd;
#[cfg(feature = "ipc")]
pub use lantern_ipc as ipc;
#[cfg(feature = "ipp")]
pub use lantern_ipp as ipp;
#[cfg(feature = "java-class")]
pub use lantern_java_class as java_class;
#[cfg(feature = "jmap")]
pub use lantern_jmap as jmap;
#[cfg(feature = "jpeg")]
pub use lantern_jpeg as jpeg;
#[cfg(feature = "jsonc")]
pub use lantern_jsonc as jsonc;
#[cfg(feature = "jsonrpc")]
pub use lantern_jsonrpc as jsonrpc;
#[cfg(feature = "jxl")]
pub use lantern_jxl as jxl;
#[cfg(feature = "keymap")]
pub use lantern_keymap as keymap;
#[cfg(feature = "kiwi")]
pub use lantern_kiwi as kiwi;
#[cfg(feature = "kra")]
pub use lantern_kra as kra;
#[cfg(feature = "latex")]
pub use lantern_latex as latex;
#[cfg(feature = "layers")]
pub use lantern_layers as layers;
#[cfg(feature = "lottie")]
pub use lantern_lottie as lottie;
#[cfg(feature = "macho")]
pub use lantern_macho as macho;
#[cfg(feature = "markdown")]
pub use lantern_markdown as markdown;
#[cfg(feature = "material-graph")]
pub use lantern_material_graph as material_graph;
#[cfg(feature = "materialx")]
pub use lantern_materialx as materialx;
#[cfg(feature = "math")]
pub use lantern_math as math;
#[cfg(feature = "mcmat")]
pub use lantern_mcmat as mcmat;
#[cfg(feature = "mcp")]
pub use lantern_mcp as mcp;
#[cfg(feature = "mcp-server")]
pub use lantern_mcp_server as mcp_server;
#[cfg(feature = "media")]
pub use lantern_media as media;
#[cfg(feature = "media-catalog")]
pub use lantern_media_catalog as media_catalog;
#[cfg(feature = "media-source")]
pub use lantern_media_source as media_source;
#[cfg(feature = "menu")]
pub use lantern_menu as menu;
#[cfg(feature = "mesh")]
pub use lantern_mesh as mesh;
#[cfg(feature = "mesh-ops")]
pub use lantern_mesh_ops as mesh_ops;
#[cfg(feature = "metadata")]
pub use lantern_metadata as metadata;
#[cfg(feature = "metafile")]
pub use lantern_metafile as metafile;
#[cfg(feature = "midi")]
pub use lantern_midi as midi;
#[cfg(feature = "mime")]
pub use lantern_mime as mime;
#[cfg(feature = "naming")]
pub use lantern_naming as naming;
#[cfg(feature = "nest")]
pub use lantern_nest as nest;
#[cfg(feature = "nightly")]
pub use lantern_nightly as nightly;
#[cfg(feature = "odf")]
pub use lantern_odf as odf;
#[cfg(feature = "ods")]
pub use lantern_ods as ods;
#[cfg(feature = "offcrypto")]
pub use lantern_offcrypto as offcrypto;
#[cfg(feature = "opc")]
pub use lantern_opc as opc;
#[cfg(feature = "openpgp")]
pub use lantern_openpgp as openpgp;
#[cfg(feature = "ora")]
pub use lantern_ora as ora;
#[cfg(feature = "pages")]
pub use lantern_pages as pages;
#[cfg(feature = "palette")]
pub use lantern_palette as palette;
#[cfg(feature = "pathops")]
pub use lantern_pathops as pathops;
#[cfg(feature = "pbr")]
pub use lantern_pbr as pbr;
#[cfg(feature = "pcap")]
pub use lantern_pcap as pcap;
#[cfg(feature = "pcraft-bundle")]
pub use lantern_pcraft_bundle as pcraft_bundle;
#[cfg(feature = "pcraft-format")]
pub use lantern_pcraft_format as pcraft_format;
#[cfg(feature = "pdf")]
pub use lantern_pdfkit as pdf;
#[cfg(feature = "pdn")]
pub use lantern_pdn as pdn;
#[cfg(feature = "pe")]
pub use lantern_pe as pe;
#[cfg(feature = "penpot")]
pub use lantern_penpot as penpot;
#[cfg(feature = "pkcs7")]
pub use lantern_pkcs7 as pkcs7;
#[cfg(feature = "platform")]
pub use lantern_platform as platform;
#[cfg(feature = "plist")]
pub use lantern_plist as plist;
#[cfg(feature = "plotter")]
pub use lantern_plotter as plotter;
#[cfg(feature = "png")]
pub use lantern_png as png;
#[cfg(feature = "ppt-binary")]
pub use lantern_ppt_binary as ppt_binary;
#[cfg(feature = "pptx")]
pub use lantern_pptx as pptx;
#[cfg(feature = "prc")]
pub use lantern_prc as prc;
#[cfg(feature = "prepress")]
pub use lantern_prepress as prepress;
#[cfg(feature = "press-print")]
pub use lantern_press_print as press_print;
#[cfg(feature = "print")]
pub use lantern_print as print;
#[cfg(feature = "proof")]
pub use lantern_proof as proof;
#[cfg(feature = "proto")]
pub use lantern_proto as proto;
#[cfg(feature = "prproj")]
pub use lantern_prproj as prproj;
#[cfg(feature = "ps")]
pub use lantern_ps as ps;
#[cfg(feature = "psd")]
pub use lantern_psd as psd;
#[cfg(feature = "pst")]
pub use lantern_pst as pst;
#[cfg(feature = "quit")]
pub use lantern_quit as quit;
#[cfg(feature = "raster-codecs")]
pub use lantern_raster_codecs as raster_codecs;
#[cfg(feature = "raster3d")]
pub use lantern_raster3d as raster3d;
#[cfg(feature = "raw")]
pub use lantern_raw as raw;
#[cfg(feature = "review")]
pub use lantern_review as review;
#[cfg(feature = "rtf")]
pub use lantern_rtf as rtf;
#[cfg(feature = "sbs")]
pub use lantern_sbs as sbs;
#[cfg(feature = "scopes")]
pub use lantern_scopes as scopes;
#[cfg(feature = "score")]
pub use lantern_score as score;
#[cfg(feature = "scraft-format")]
pub use lantern_scraft_format as scraft_format;
#[cfg(feature = "settings")]
pub use lantern_settings as settings;
#[cfg(feature = "sf2")]
pub use lantern_sf2 as sf2;
#[cfg(feature = "shared-vec")]
pub use lantern_shared_vec as shared_vec;
#[cfg(feature = "sheet")]
pub use lantern_sheet as sheet;
#[cfg(feature = "shx")]
pub use lantern_shx as shx;
#[cfg(feature = "silhouette-studio")]
pub use lantern_silhouette_studio as silhouette_studio;
#[cfg(feature = "sketch")]
pub use lantern_sketch as sketch;
#[cfg(feature = "smime")]
pub use lantern_smime as smime;
#[cfg(feature = "snappy")]
pub use lantern_snappy as snappy;
#[cfg(feature = "sniff")]
pub use lantern_sniff as sniff;
#[cfg(feature = "sourcemap")]
pub use lantern_sourcemap as sourcemap;
#[cfg(feature = "sqlite")]
pub use lantern_sqlite as sqlite;
#[cfg(feature = "ssip")]
pub use lantern_ssip as ssip;
#[cfg(feature = "stencilcraft-document")]
pub use lantern_stencilcraft_document as stencilcraft_document;
#[cfg(feature = "stencilcraft-format")]
pub use lantern_stencilcraft_format as stencilcraft_format;
#[cfg(feature = "stream-codecs")]
pub use lantern_stream_codecs as stream_codecs;
#[cfg(feature = "suite-account")]
pub use lantern_suite_account as suite_account;
#[cfg(feature = "svg")]
pub use lantern_svg as svg;
#[cfg(feature = "table")]
pub use lantern_table as table;
#[cfg(feature = "tablet")]
pub use lantern_tablet as tablet;
#[cfg(feature = "tar")]
pub use lantern_tar as tar;
#[cfg(feature = "tcraft")]
pub use lantern_tcraft as tcraft;
#[cfg(feature = "text")]
pub use lantern_text as text;
#[cfg(feature = "texture")]
pub use lantern_texture as texture;
#[cfg(feature = "tga")]
pub use lantern_tga as tga;
pub use lantern_theme as theme;
#[cfg(feature = "theme-editor")]
pub use lantern_theme_editor as theme_editor;
#[cfg(feature = "theme-store")]
pub use lantern_theme_store as theme_store;
#[cfg(feature = "tiff")]
pub use lantern_tiff as tiff;
#[cfg(feature = "time")]
pub use lantern_time as time;
#[cfg(feature = "timeline")]
pub use lantern_timeline as timeline;
#[cfg(feature = "trace")]
pub use lantern_trace as trace;
#[cfg(feature = "tracked")]
pub use lantern_tracked as tracked;
#[cfg(feature = "ui")]
pub use lantern_ui as ui;
#[cfg(feature = "update")]
pub use lantern_update as update;
#[cfg(feature = "usd")]
pub use lantern_usd as usd;
#[cfg(feature = "vcard")]
pub use lantern_vcard as vcard;
#[cfg(feature = "lantern-vector-format")]
pub use lantern_lantern_vector_format as lantern_vector_format;
#[cfg(feature = "vectordrawable")]
pub use lantern_vectordrawable as vectordrawable;
#[cfg(feature = "video")]
pub use lantern_video as video;
#[cfg(feature = "wasm")]
pub use lantern_wasm as wasm;
#[cfg(feature = "wayland")]
pub use lantern_wayland as wayland;
#[cfg(feature = "web-api")]
pub use lantern_web_api as web_api;
#[cfg(feature = "web-host")]
pub use lantern_web_host as web_host;
#[cfg(feature = "webp")]
pub use lantern_webp as webp;
#[cfg(feature = "window")]
pub use lantern_window as window;
#[cfg(feature = "wordmodel")]
pub use lantern_wordmodel as wordmodel;
#[cfg(feature = "xcf")]
pub use lantern_xcf as xcf;
#[cfg(feature = "xfa")]
pub use lantern_xfa as xfa;
#[cfg(feature = "xfdf")]
pub use lantern_xfdf as xfdf;
#[cfg(feature = "xfl")]
pub use lantern_xfl as xfl;
#[cfg(feature = "xls")]
pub use lantern_xls as xls;
#[cfg(feature = "xlsx")]
pub use lantern_xlsx as xlsx;
#[cfg(feature = "xml")]
pub use lantern_xml as xml;
#[cfg(feature = "y4m")]
pub use lantern_y4m as y4m;
#[cfg(feature = "zip")]
pub use lantern_zip as zip;
#[cfg(feature = "ui")]
pub use egui;

/// The types an app imports first: the host handle, a dialog stack, the dialog outcome and the theme
/// tokens.
pub mod prelude {
    pub use lantern_host::{AppInfo, Host, Section};
    pub use lantern_theme::Tokens;
    #[cfg(feature = "ui")]
    pub use lantern_ui::{contract::Outcome, dialog::DialogStack};
}

#[cfg(test)]
extern crate self as lantern;

#[cfg(test)]
#[path = "../tests/main.rs"]
mod integration;
