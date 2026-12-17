"""Reject direct phone contacts before an approved CV enters the website."""

import re
import sys
import unicodedata
from urllib.parse import unquote

from pypdf import PdfReader


HYPHENS = str.maketrans(dict.fromkeys("‐‑‒–—−", "-"))
INTERNATIONAL = re.compile(r"(?<![\w\d])(?:\+|00)[1-9]\d{0,2}(?:[ .()\-]*\d){7,12}(?!\d)")
FORMATTED = re.compile(
    r"(?<![\w./-])(?:\d{1,3}[ .-])?(?:\(\d{2,4}\)[ .-]*|\d{2,4}[ .-]+)\d{3,4}[ .-]+\d{3,4}(?![\w./-])"
)
LABELLED = re.compile(
    r"(?im)\b(?:phone|mobile|telephone|tel|cell|whatsapp)\s*[:.]?\s*"
    r"(?:\+?[\d(](?:[ ()\t.\-]*\d){6,14})(?!\d)"
)
STANDALONE = re.compile(r"(?m)^[ \t]*\d{8,15}[ \t]*$")
PHONE_URI = re.compile(r"(?i)\b(?:tel|sms|callto|whatsapp):\s*\+?[\d(]")
PHONE_WEB_LINK = re.compile(r"(?i)(?:https?://)?(?:www\.)?wa\.me/\+?\d{7,15}\b")


def contains_contact(value):
    text = unicodedata.normalize("NFKC", unquote(str(value))).translate(HYPHENS)
    return any(
        pattern.search(text)
        for pattern in (INTERNATIONAL, FORMATTED, LABELLED, STANDALONE, PHONE_URI, PHONE_WEB_LINK)
    )


def document_values(reader):
    for page in reader.pages:
        text = page.extract_text()
        if not text or not text.strip():
            raise ValueError("Public CV has a page without searchable text")
        yield text
        for reference in page.get("/Annots", []):
            annotation = reference.get_object()
            yield annotation.get("/Contents", "")
            action = annotation.get("/A")
            if action:
                yield action.get_object().get("/URI", "")

    if reader.metadata:
        yield from reader.metadata.values()
    if reader.xmp_metadata:
        yield reader.xmp_metadata.stream.get_data().decode("utf-8", errors="replace")


def main():
    try:
        reader = PdfReader(sys.argv[1], strict=True)
        if reader.is_encrypted or not len(reader.pages):
            raise ValueError("Public CV is encrypted or empty")
        found_contact = any(contains_contact(value) for value in document_values(reader))
    except Exception:
        # PDF parser errors can expose document content.
        sys.exit("CV sync stopped: PDF phone check could not be completed")

    if found_contact:
        sys.exit("CV sync stopped: a direct phone number or phone link was detected")


if __name__ == "__main__":
    main()
