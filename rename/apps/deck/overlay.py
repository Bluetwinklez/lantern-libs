"""Lantern Deck: saved-file compatibility and application overlay."""
from app_overlay import apply_common

# Native formats and embedded round-trip markers must retain their upstream spelling.
# Word uses DOCX/DOCM/DOTX/DOTM, DOC/DOT, ODT, RTF, TXT, MD and HTML;
# Grid uses XLSX/XLSM/XLTX/XLTM, XLS/XLSB, ODS, CSV/TSV and native JSON;
# Deck uses .deckcraft, PPTX/PPTM/POTX/POTM/PPSX/PPSM, ODP and outline text.
KEEP = [r'\.slidecraft\b', r'application/x-slidecraft', '\\.deckcraft\\b', 'application/(?:x-|vnd\\.)deckcraft[A-Za-z0-9.+-]*', 'format: "deckcraft"', '"format":\\s*"deckcraft"', '\\\\"format\\\\":\\s*\\\\"deckcraft\\\\"', '(?<=\\[)"deckcraft"(?=\\])']

def apply(t, f):
    apply_common(t, f, 'deck')
