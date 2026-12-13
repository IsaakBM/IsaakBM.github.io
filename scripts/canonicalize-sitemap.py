import os
import re
from pathlib import Path


sitemap = Path(os.environ["QUARTO_PROJECT_OUTPUT_DIR"]) / "sitemap.xml"
homepage = b"<loc>https://isaakbm.github.io/</loc>"
index_page = b"<loc>https://isaakbm.github.io/index.html</loc>"

if sitemap.is_file():
    original = sitemap.read_bytes()
    if index_page in original:
        # An incremental render can add index.html alongside the previous root entry.
        previous_homepage = (
            rb"(?m)^[ \t]*<url>\s*" + re.escape(homepage)
            + rb"\s*<lastmod>[^<]*</lastmod>\s*</url>\r?\n"
        )
        updated = re.sub(previous_homepage, b"", original).replace(index_page, homepage)
        sitemap.write_bytes(updated)
