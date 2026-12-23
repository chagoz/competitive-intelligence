#!/usr/bin/env python3
"""Assemble self-contained Claude pages from the page kit (templates/page-kit/).

  python3 scripts/page-kit.py page BODY.html OUT.html [--title T]
      Wraps a page body in one self-contained file: embedded font, kit styles,
      icons and behaviour. Nothing is fetched from elsewhere.
  python3 scripts/page-kit.py gallery OUT.html
      Every snippet in templates/page-kit/snippets.html, labelled by component id,
      on one page: the quick visual check after any change to kit.css.
  python3 scripts/page-kit.py sheet BODY.html OUT.html [--title T]
      Like page, plus the component sheet layout (sheet.css), for review sheets.
"""
import argparse, html, os, re, sys

KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'templates', 'page-kit')


def read(name):
    with open(os.path.join(KIT, name), encoding='utf-8') as f:
        return f.read()


def kit_version():
    """The page kit's version (templates/page-kit/VERSION). Raised with every change to the kit's code."""
    return int(read('VERSION').strip())


def assemble(body, title, sheet=False):
    css = read('fonts.css') + '\n' + read('kit.css')
    if sheet:
        css += '\n' + read('sheet.css')
    return ('<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<meta name="ci-page-kit" content="%d">'
            '<title>%s</title><style>\n%s</style></head><body>\n%s\n%s\n<script>\n%s</script></body></html>\n'
            % (kit_version(), html.escape(title), css, read('icons.html'), body, read('kit.js')))


def gallery():
    snippets = re.findall(r'<!-- (\S+) ([^:]+):[^>]*-->\s*<section data-component="[^"]+">(.*?)</section>',
                          read('snippets.html'), re.S)
    if not snippets:
        sys.exit('No snippets found in snippets.html')
    parts = ['<div class="wrap"><p class="eyebrow">Page kit</p><h1 class="pt">Every component, with placeholders</h1>']
    for cid, name, inner in snippets:
        parts.append('<section class="cs cq"><div class="cl"><span class="no">%s</span><h3>%s</h3></div>'
                     '<div class="demo cq">%s</div></section>' % (cid, html.escape(name), inner))
    parts.append('</div>')
    return assemble('\n'.join(parts), 'Page kit gallery', sheet=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('mode', choices=['page', 'gallery', 'sheet'])
    ap.add_argument('paths', nargs='+')
    ap.add_argument('--title', default='Competitive Intelligence')
    a = ap.parse_args()
    if a.mode == 'gallery':
        out, text = a.paths[0], gallery()
    else:
        if len(a.paths) != 2:
            sys.exit('page and sheet need BODY.html and OUT.html')
        with open(a.paths[0], encoding='utf-8') as f:
            body = f.read()
        out, text = a.paths[1], assemble(body, a.title, sheet=(a.mode == 'sheet'))
    with open(out, 'w', encoding='utf-8') as f:
        f.write(text)
    print('Wrote %s (%d bytes)' % (out, len(text.encode('utf-8'))))


if __name__ == '__main__':
    main()
