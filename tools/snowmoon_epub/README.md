# Build the Snowmoon EPUB

The EPUB is built from the chapter HTML in `site/snowmoon/html` and the declarations on the Snowmoon index. The converter keeps the static SVGs as vectors and packages the Chapter 4 animation as a GIF.

From the root of this repository, with Python 3.10 or later, install the dependencies and build the book.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install html5lib Pillow playwright
python -m playwright install chromium
python tools/snowmoon_epub/build_epub.py --output /tmp/Snowmoon.epub
```

The converter reads the committed files at `HEAD` by default. The first edition used revision `2ecdc17466859a76cb58bd7690f21d6178087134` and edition date `2026-12-11`. Use `--revision` and `--edition-date` to set those values explicitly.

Validate the result with [EPUBCheck](https://github.com/w3c/epubcheck) before replacing `site/snowmoon/Snowmoon.epub`. The converter and stylesheet are available under the GNU General Public License, version 3. See [COPYING](COPYING).
