"""Lantern Word: saved-file compatibility and application overlay."""
from app_overlay import apply_common

# Native formats and embedded round-trip markers must retain their upstream spelling.
# Word uses DOCX/DOCM/DOTX/DOTM, DOC/DOT, ODT, RTF, TXT, MD and HTML;
# Grid uses XLSX/XLSM/XLTX/XLTM, XLS/XLSB, ODS, CSV/TSV and native JSON;
# Deck uses .deckcraft, PPTX/PPTM/POTX/POTM/PPSX/PPSM, ODP and outline text.
KEEP = [r'\bwcraft\.json\b', r'wordcraft:(?![:/])(?:theme\.fonts|vbaProject\.related|customXml\.roots|embedded\.parts|settings\.orig|odf-object)', 'urn:wordcraft:[A-Za-z0-9_.:-]+', '<(?:/)?wordcraft:[A-Za-z0-9_.:-]+']

def apply(t, f):
    apply_common(t, f, 'word')
