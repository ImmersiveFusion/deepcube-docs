#!/usr/bin/env python3
"""Fails when a publicly served file carries an author-type metadata value that is not approved.

Reads PDF, Office (docx/pptx/xlsx), JPEG, PNG, WebP, GIF, TIFF and SVG files under the given folder and pulls the
author-type values: XMP dc:creator, dc:rights, pdf:Author, photoshop:Credit, xmpRights:Owner; the PDF Info /Author;
Office core.xml dc:creator and cp:lastModifiedBy; JPEG EXIF Artist and Copyright; IPTC By-line; PNG text Author,
Artist, Copyright. A value passes when it is empty, "Immersive Fusion LLC" or "Immersive Fusion", or when the
allow-list holds sha256("<path>|<field>|<value>") for it (a reviewed third-party credit, kept without writing the
value into the repo). On failure it prints the path, the field and that hash, never the value.
The same check, with the same hashes, runs on immersivefusion.com and deepcube.ai.

Usage: scripts/check-file-metadata.py <served folder> <allow-list file>
Stdlib only. Exit 1 on any unapproved value.
"""
import hashlib, io, os, re, struct, sys, zipfile, zlib

APPROVED = {'', 'immersive fusion llc', 'immersive fusion'}
EXTS = ('.pdf', '.docx', '.pptx', '.xlsx', '.jpg', '.jpeg', '.png', '.webp', '.gif', '.tif', '.tiff', '.svg')
XMP_FIELDS = ['dc:creator', 'dc:rights', 'pdf:Author', 'photoshop:Credit', 'xmpRights:Owner']


def xmp_values(b):
    out = []
    for field in XMP_FIELDS:
        ns = re.escape(field.encode())
        for m in re.finditer(rb'<' + ns + rb'\b[^>]*>(.*?)</' + ns + rb'>', b, re.S):
            inner = m.group(1)
            items = re.findall(rb'<rdf:li\b[^>]*>(.*?)</rdf:li>', inner, re.S)
            for v in (items or [inner]):
                out.append((field, v))
        for m in re.finditer(rb'\s' + ns + rb'="([^"]*)"', b):
            out.append((field, m.group(1)))
    return out


def pdf_values(b):
    out = []
    for m in re.finditer(rb'/Author\s*\(((?:\\.|[^\\)])*)\)', b):
        out.append(('pdf:/Author', m.group(1)))
    for m in re.finditer(rb'/Author\s*<([0-9A-Fa-f\s]*)>', b):
        h = re.sub(rb'\s', b'', m.group(1))
        try:
            raw = bytes.fromhex(h.decode())
            out.append(('pdf:/Author', raw.decode('utf-16') .encode() if raw[:2] in (b'\xfe\xff', b'\xff\xfe') else raw))
        except ValueError:
            out.append(('pdf:/Author', h))
    # XMP and /Author inside compressed streams
    for m in re.finditer(rb'stream\r?\n', b):
        start = m.end()
        end = b.find(b'endstream', start)
        if end < 0:
            continue
        try:
            data = zlib.decompress(b[start:end])
        except zlib.error:
            continue
        if b'/Author' in data:
            out += pdf_values_plain(data)
        if b'<x:xmpmeta' in data or b'<rdf:RDF' in data:
            out += xmp_values(data)
    return out


def pdf_values_plain(data):
    return [('pdf:/Author', m.group(1)) for m in re.finditer(rb'/Author\s*\(((?:\\.|[^\\)])*)\)', data)]


def office_values(b):
    out = []
    try:
        z = zipfile.ZipFile(io.BytesIO(b))
        core = z.read('docProps/core.xml') if 'docProps/core.xml' in z.namelist() else b''
    except zipfile.BadZipFile:
        return out
    for tag in ('dc:creator', 'cp:lastModifiedBy'):
        for m in re.finditer(rb'<' + tag.encode() + rb'>(.*?)</' + tag.encode() + rb'>', core, re.S):
            out.append(('office:' + tag, m.group(1)))
    return out


def tiff_values(t, base_field):
    out = []
    if len(t) < 8:
        return out
    end = '<' if t[:2] == b'II' else '>'
    try:
        off = struct.unpack(end + 'I', t[4:8])[0]
        n = struct.unpack(end + 'H', t[off:off + 2])[0]
        for i in range(n):
            e = t[off + 2 + 12 * i: off + 14 + 12 * i]
            tag, typ, cnt = struct.unpack(end + 'HHI', e[:8])
            if tag in (0x013B, 0x8298) and typ == 2:
                val = e[8:12] if cnt <= 4 else t[struct.unpack(end + 'I', e[8:12])[0]:][:cnt]
                out.append((base_field + ('Artist' if tag == 0x013B else 'Copyright'), val[:cnt].rstrip(b'\0')))
    except (struct.error, IndexError):
        pass
    return out


def jpeg_values(b):
    out = []
    i = 2
    while i + 4 <= len(b) and b[i] == 0xFF:
        marker = b[i + 1]
        if marker in (0xD9, 0xDA):
            break
        size = struct.unpack('>H', b[i + 2:i + 4])[0]
        seg = b[i + 4:i + 2 + size]
        if marker == 0xE1 and seg.startswith(b'Exif\0\0'):
            out += tiff_values(seg[6:], 'exif:')
        if marker == 0xED:
            for m in re.finditer(rb'\x1c\x02\x50(..)', seg, re.S):
                ln = struct.unpack('>H', m.group(1))[0]
                out.append(('iptc:By-line', seg[m.end():m.end() + ln]))
        i += 2 + size
    return out


def png_values(b):
    out = []
    i = 8
    while i + 8 <= len(b):
        ln, typ = struct.unpack('>I4s', b[i:i + 8])
        data = b[i + 8:i + 8 + ln]
        if typ in (b'tEXt', b'iTXt', b'zTXt'):
            key, _, rest = data.partition(b'\0')
            if typ == b'zTXt':
                try:
                    rest = zlib.decompress(rest[1:])
                except zlib.error:
                    rest = b''
            elif typ == b'iTXt':
                flag = rest[:1]
                rest = rest[2:]
                rest = rest.split(b'\0', 2)[-1]
                if flag == b'\x01':
                    try:
                        rest = zlib.decompress(rest)
                    except zlib.error:
                        rest = b''
            if key in (b'Author', b'Artist', b'Copyright'):
                out.append(('png:' + key.decode(), rest))
            if key == b'XML:com.adobe.xmp':
                out += xmp_values(rest)
        if typ == b'eXIf':
            out += tiff_values(data, 'exif:')
        i += 12 + ln
    return out


def values(path, b):
    low = path.lower()
    if low.endswith('.pdf'):
        return pdf_values(b) + xmp_values(b)
    if low.endswith(('.docx', '.pptx', '.xlsx')):
        return office_values(b)
    if low.endswith(('.jpg', '.jpeg')):
        return jpeg_values(b) + xmp_values(b)
    if low.endswith('.png'):
        return png_values(b) + xmp_values(b)
    if low.endswith(('.tif', '.tiff')):
        return tiff_values(b, 'exif:') + xmp_values(b)
    return xmp_values(b)  # svg, webp, gif


def clean(v):
    s = v.decode('utf-8', 'replace') if isinstance(v, bytes) else v
    s = re.sub(r'<[^>]+>', '', s)
    s = s.replace('&amp;', '&').replace('&#xA;', ' ').replace('&#10;', ' ')
    return ' '.join(s.split())


def key(rel, field, value):
    return hashlib.sha256(f'{rel}|{field}|{value}'.encode('utf-8')).hexdigest()


def main():
    root, allow_file = sys.argv[1], sys.argv[2]
    allowed = set()
    if os.path.exists(allow_file):
        for line in open(allow_file, encoding='utf-8'):
            line = line.split('#', 1)[0].strip()
            if line:
                allowed.add(line.split()[-1])
    bad = 0
    files = 0
    for dirpath, _, names in os.walk(root):
        for n in sorted(names):
            if not n.lower().endswith(EXTS):
                continue
            full = os.path.join(dirpath, n)
            rel = os.path.relpath(full, root).replace(os.sep, '/')
            files += 1
            seen = set()
            for field, v in values(rel, open(full, 'rb').read()):
                value = clean(v)
                if value.lower() in APPROVED or (field, value) in seen:
                    continue
                seen.add((field, value))
                k = key(rel, field, value)
                if k not in allowed:
                    bad += 1
                    print(f'NOT APPROVED\t{rel}\t{field}\t{k}')
    print(f'checked {files} files, {bad} unapproved metadata value(s)')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
