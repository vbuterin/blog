from argparse import ArgumentParser
from datetime import date
from pathlib import Path
import re
from subprocess import check_output
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile

import html5lib

from render_animation import render_animation

TOOLS = Path(__file__).resolve().parent
REPO = TOOLS.parents[1]
WEBSITE = "https://vitalik.eth.limo/snowmoon/"
HTML = "http://www.w3.org/1999/xhtml"
SVG = "http://www.w3.org/2000/svg"
EPUB = "http://www.idpf.org/2007/ops"
OPF = "http://www.idpf.org/2007/opf"
DC = "http://purl.org/dc/elements/1.1/"
CONTAINER = "urn:oasis:names:tc:opendocument:xmlns:container"
XML = "http://www.w3.org/XML/1998/namespace"
XMLNS = "http://www.w3.org/2000/xmlns/"

ET.register_namespace("epub", EPUB)
ET.register_namespace("svg", SVG)
ET.register_namespace("dc", DC)


def tag(namespace, name):
    return f"{{{namespace}}}{name}"


def add(parent, element, text=None, **attributes):
    namespace = parent.tag[1:].split("}")[0]
    node = ET.SubElement(parent, tag(namespace, element), attributes)
    node.text = text
    return node


def git(*args):
    return check_output(["git", "-C", str(REPO), *args], encoding="utf-8")


def source_html(revision, path):
    return git("show", f"{revision}:site/snowmoon/{path}")


def serialize(root, namespace, html=False):
    ET.register_namespace("", namespace)
    markup = ET.tostring(root, encoding="unicode")
    if html and "xmlns:svg=" in markup:
        # Use the same inline SVG namespace syntax as ordinary HTML readers.
        markup = markup.replace(f' xmlns:svg="{SVG}"', "", 1)
        markup = markup.replace("<svg:svg", f'<svg xmlns="{SVG}"')
        markup = markup.replace("<svg:", "<").replace("</svg:", "</")
    doctype = "<!DOCTYPE html>\n" if html else ""
    return ('<?xml version="1.0" encoding="utf-8"?>\n' + doctype + markup + "\n").encode()


def page(title, page_class=None):
    root = ET.Element(tag(HTML, "html"), {"lang": "en", tag(XML, "lang"): "en"})
    head = add(root, "head")
    add(head, "title", title)
    add(head, "meta", name="viewport", content="width=device-width, initial-scale=1")
    add(head, "link", rel="stylesheet", href="reading.css", type="text/css")
    body = add(root, "body")
    if page_class:
        body.set("class", page_class)
    return root, body


def append_class(node, class_name):
    node.set("class", " ".join(filter(None, [node.get("class"), class_name])))


def restyle(node):
    style = node.get("style")
    if not style:
        return
    declarations = []
    for declaration in style.split(";"):
        key, sep, value = declaration.partition(":")
        key = key.strip()
        value = value.strip()
        if not sep or key in {"animation", "white-space", "-webkit-box-decoration-break"}:
            continue
        if key == "font-size" and value == "17px":
            value = "1.0625em"
        declarations.append(f"{key}: {value}")
    if declarations:
        node.set("style", "; ".join(declarations))
    else:
        del node.attrib["style"]


def prepare_svg(node, prefix):
    ids = {part.get("id"): prefix + part.get("id") for part in node.iter() if part.get("id")}
    for part in node.iter():
        for key, value in list(part.attrib.items()):
            if key.startswith(f"{{{XMLNS}}}"):
                del part.attrib[key]
                continue
            if key == "id":
                value = ids[value]
            elif key in {"aria-labelledby", "aria-describedby"}:
                value = " ".join(ids.get(piece, piece) for piece in value.split())
            elif key.endswith("href") and value.startswith("#"):
                value = "#" + ids.get(value[1:], value[1:])
            else:
                value = re.sub(r"url\(#([^)]*)\)", lambda m: f"url(#{ids.get(m[1], m[1])})", value)
            part.set(key, value)


def make_chapter(number, revision):
    root, body = page(f"Chapter {number}", "chapter")
    article = add(body, "main", **{tag(EPUB, "type"): "chapter"})
    source = html5lib.parse(source_html(revision, f"html/chapter-{number}.html"))
    wrapper = source.find(f".//{tag(HTML, 'div')}[@class='document-page']")
    svg_count = 0

    def copy_content(parent, new_parent):
        nonlocal svg_count
        new_parent.text = parent.text
        for child in parent:
            if child.tag in {ET.Comment, tag(HTML, "nav")}:
                if len(new_parent):
                    last = new_parent[-1]
                    last.tail = (last.tail or "") + (child.tail or "")
                else:
                    new_parent.text = (new_parent.text or "") + (child.tail or "")
                continue
            if child.tag == tag(SVG, "svg"):
                if child.find(f".//{tag(SVG, 'animate')}") is not None:
                    assert number == 4
                    assert not list(child.iter(tag(SVG, "text")))
                    image = add(
                        new_parent, "img", src="chapter-4-animation.gif",
                        alt="Pixel-art animation of a wall in the game", width="384", height="256",
                    )
                    image.tail = child.tail
                else:
                    svg_count += 1
                    prepare_svg(child, f"ch{number}-svg{svg_count}-")
                    new_parent.append(child)
                continue
            assert not child.tag.endswith("}script")
            new = ET.SubElement(new_parent, child.tag, child.attrib)
            new.tail = child.tail
            if child.tag == tag(HTML, "center"):
                new.tag = tag(HTML, "div")
                append_class(new, "centered")
            elif child.tag == tag(HTML, "button"):
                new.tag = tag(HTML, "span")
                append_class(new, "device-button")
            elif child.tag == tag(HTML, "input"):
                assert child.get("type") == "range"
                new.tag = tag(HTML, "span")
                new.attrib.clear()
                new.set("class", "device-slider")
                new.set("aria-hidden", "true")
            elif child.tag == tag(HTML, "table"):
                headings = ["".join(heading.itertext()).strip() for heading in child.iter(tag(HTML, "th"))]
                if headings == ["Tier", "Criteria", "Tax rate"]:
                    append_class(new, "rubric")
                elif headings == ["From", "", "Message", "Time"]:
                    append_class(new, "messages")
            restyle(new)
            copy_content(child, new)

    copy_content(wrapper, article)
    return serialize(root, HTML, html=True), svg_count


def make_title():
    root, body = page("Snowmoon", "title-page")
    main = add(body, "main", **{tag(EPUB, "type"): "titlepage"})
    add(main, "h1", "Snowmoon")
    add(main, "hr")
    add(main, "p", "Vitalik Buterin", **{"class": "author"})
    return serialize(root, HTML, html=True)


def make_toc(chapters):
    root, body = page("Contents", "toc")
    nav = add(body, "nav", **{tag(EPUB, "type"): "toc", "id": "toc"})
    add(nav, "h1", "Contents")
    listing = add(nav, "ol")
    for number in chapters:
        add(add(listing, "li"), "a", f"Chapter {number}", href=f"chapter-{number}.xhtml")
    add(add(listing, "li"), "a", "Source and license", href="notes.xhtml")
    landmarks = add(body, "nav", **{tag(EPUB, "type"): "landmarks", "hidden": "hidden"})
    links = add(landmarks, "ol")
    for label, target, role in [
        ("Title page", "title.xhtml", "titlepage"),
        ("Contents", "nav.xhtml", "toc"),
        ("Start of story", "chapter-1.xhtml", "bodymatter"),
    ]:
        add(add(links, "li"), "a", label, href=target, **{tag(EPUB, "type"): role})
    return serialize(root, HTML, html=True)


def make_notes(revision, edition_date):
    root, body = page("Source and license", "notes")
    main = add(body, "main", **{tag(EPUB, "type"): "backmatter"})
    add(main, "h1", "Source and license")
    readable_date = f"{edition_date:%B} {edition_date.day}, {edition_date.year}"
    add(main, "p", f"Snowmoon by Vitalik Buterin. EPUB adaptation dated {readable_date}.")
    links = add(main, "ul")
    for name, url in [
        ("Published story", WEBSITE),
        ("Source files on GitHub", f"https://github.com/vbuterin/blog/tree/{revision}/site/snowmoon"),
        ("Original Chapter 4 animation", WEBSITE + "html/chapter-4.html"),
        ("GNU General Public License, version 3", "license.xhtml"),
    ]:
        add(add(links, "li"), "a", name, href=url)
    add(main, "h2", "Author’s declarations")
    index = html5lib.parse(source_html(revision, "index.html"))
    declarations = index.find(f".//{tag(HTML, 'div')}[@class='declarations']")
    for declaration in declarations:
        label, *paragraphs = declaration
        add(main, "h3", label.text)
        for paragraph in paragraphs:
            main.append(paragraph)
    return serialize(root, HTML, html=True)


def make_license():
    root, body = page("GNU General Public License", "license")
    main = add(body, "main", **{tag(EPUB, "type"): "backmatter"})
    title, version, *license_lines = (TOOLS / "COPYING").read_text().splitlines()
    add(main, "h1", title.strip())
    add(main, "p", version.strip())
    block = "\n".join(license_lines).strip()
    for paragraph in re.split(r"\n[ \t]*\n", block):
        add(main, "p", " ".join(line.strip() for line in paragraph.splitlines()))
    return serialize(root, HTML, html=True)


def make_package(chapters, counts, revision, edition_date):
    opf = ET.Element(tag(OPF, "package"), {"version": "3.0", "unique-identifier": "book-id"})
    meta = add(opf, "metadata")
    for name, value, attrs in [
        ("identifier", f"urn:git:vbuterin/blog:{revision}:snowmoon", {"id": "book-id"}),
        ("title", "Snowmoon", {}),
        ("creator", "Vitalik Buterin", {}),
        ("language", "en", {}),
        ("source", WEBSITE, {}),
        ("rights", "GNU General Public License, version 3", {}),
    ]:
        ET.SubElement(meta, tag(DC, name), attrs).text = value
    add(meta, "meta", f"{edition_date}T00:00:00Z", property="dcterms:modified")
    manifest = add(opf, "manifest")
    spine = add(opf, "spine")
    order = [
        ("title", "title.xhtml", {}),
        ("nav", "nav.xhtml", {"properties": "nav"}),
        *[
            (f"chapter-{n}", f"chapter-{n}.xhtml", {"properties": "svg"} if counts[n] else {})
            for n in chapters
        ],
        ("notes", "notes.xhtml", {}),
        ("license", "license.xhtml", {}),
    ]
    for id_, href, attrs in order:
        add(manifest, "item", id=id_, href=href, **{"media-type": "application/xhtml+xml", **attrs})
        add(spine, "itemref", idref=id_)
    add(manifest, "item", id="style", href="reading.css", **{"media-type": "text/css"})
    add(manifest, "item", id="animation", href="chapter-4-animation.gif", **{"media-type": "image/gif"})
    return serialize(opf, OPF)


def build(output, animation, revision, edition_date):
    container = ET.Element(tag(CONTAINER, "container"), {"version": "1.0"})
    add(
        add(container, "rootfiles"), "rootfile",
        **{"full-path": "EPUB/content.opf", "media-type": "application/oebps-package+xml"},
    )
    chapters = range(1, 33)
    counts = {}
    with ZipFile(output, "w", compression=ZIP_DEFLATED) as epub:
        epub.writestr("mimetype", "application/epub+zip", compress_type=ZIP_STORED)
        epub.writestr("META-INF/container.xml", serialize(container, CONTAINER))
        epub.write(TOOLS / "reading.css", "EPUB/reading.css")
        epub.write(animation, "EPUB/chapter-4-animation.gif")
        epub.writestr("EPUB/title.xhtml", make_title())
        epub.writestr("EPUB/nav.xhtml", make_toc(chapters))
        for number in chapters:
            markup, counts[number] = make_chapter(number, revision)
            epub.writestr(f"EPUB/chapter-{number}.xhtml", markup)
        epub.writestr("EPUB/notes.xhtml", make_notes(revision, edition_date))
        epub.writestr("EPUB/license.xhtml", make_license())
        epub.writestr("EPUB/content.opf", make_package(chapters, counts, revision, edition_date))
    print(f"Packed {len(chapters)} chapters, {sum(counts.values())} static illustrations, and 1 animation")


if __name__ == "__main__":
    parser = ArgumentParser(description="Build Snowmoon as a reflowable EPUB.")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--revision", default="HEAD", help="Git revision containing the source HTML")
    parser.add_argument("--edition-date", type=date.fromisoformat, default=date.today())
    parser.add_argument("--chrome-executable", help="Use an installed Chrome instead of Playwright's Chromium")
    args = parser.parse_args()
    revision = git("rev-parse", "--verify", "--end-of-options", args.revision + "^{commit}").strip()
    with TemporaryDirectory(prefix="snowmoon-epub-") as temporary:
        animation = Path(temporary) / "chapter-4-animation.gif"
        render_animation(source_html(revision, "html/chapter-4.html"), animation, args.chrome_executable)
        build(args.output, animation, revision, args.edition_date)
