"""Check local README targets, SVG markup, and accessibility before publishing."""
import re
from xml.etree import ElementTree
from art import ROOT

readme = (ROOT / 'README.md').read_text(encoding='utf-8-sig')
refs = set(re.findall(r'(?:src(?:set)?="|\]\()([^\s")]+)', readme))
for ref in refs:
    if ref.startswith('#'):
        assert ref[1:] in {h.lower().replace(' ', '-') for h in re.findall(r'^#+ (.+)$', readme, re.M)}, ref
    elif not ref.startswith(('https://','mailto:')):
        assert (ROOT / ref).is_file(), ref
for path in ROOT.glob('*/*.svg'):
    assert path.relative_to(ROOT).as_posix() in refs, path
    svg = ElementTree.parse(path).getroot()
    assert svg.findtext('{http://www.w3.org/2000/svg}title'), path
    assert 'prefers-reduced-motion' in path.read_text(encoding='utf8'), path
print('Checked README targets and SVGs')
