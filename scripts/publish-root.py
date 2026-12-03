from pathlib import Path
from urllib.parse import quote
import shutil
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
dist = root / 'dist'
base = 'https://' + (dist / 'CNAME').read_text().strip() + '/'
namespace = 'http://www.sitemaps.org/schemas/sitemap/0.9'
ET.register_namespace('', namespace)
sitemap = ET.Element(f'{{{namespace}}}urlset')
for index in sorted(dist.rglob('index.html')):
    path = index.parent.relative_to(dist).as_posix()
    url = ET.SubElement(sitemap, f'{{{namespace}}}url')
    ET.SubElement(url, f'{{{namespace}}}loc').text = base + (
        '' if path == '.' else quote(path) + '/'
    )
ET.indent(sitemap)
(dist / 'sitemap.xml').write_bytes(
    ET.tostring(sitemap, encoding='UTF-8', xml_declaration=True) + b'\n'
)
(dist / 'robots.txt').write_text(
    f'User-agent: *\nAllow: /\nSitemap: {base}sitemap.xml\n',
    encoding='utf-8',
)

for source in dist.rglob('*'):
    if source.is_file():
        target = root / source.relative_to(dist)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
print('Static site copied to the repository root for main / (root) publishing.')
