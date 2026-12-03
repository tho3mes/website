import base64,hashlib,html,importlib.util,json,re,unittest,xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,unquote
ROOT=Path(__file__).resolve().parents[1]; PAGES=sorted(ROOT.rglob('*.html'))
class L(HTMLParser):
 def __init__(self):super().__init__();self.urls=[];self.ids=set()
 def handle_starttag(self,t,a):
  a=dict(a)
  if 'id' in a:self.ids.add(a['id'])
  for k in ('href','src'):
   if k in a:self.urls.append(a[k])
  if 'srcset' in a:self.urls += [x.strip().split()[0] for x in a['srcset'].split(',')]
 handle_startendtag=handle_starttag
class T(unittest.TestCase):
 def test_scope(self):
  self.assertFalse((ROOT/'wortmeldung').exists())
  for p in PAGES:
   s=p.read_text()
   for x in ('Wortmeldung','Wortwechsel','Zeichenatelier','Coming soon'):self.assertNotIn(x,s,p)
 def test_links(self):
  ps={}
  for p in PAGES:l=L();l.feed(p.read_text());ps[p.resolve()]=l
  for p in PAGES:
   for u in ps[p.resolve()].urls:
    z=urlsplit(u)
    if z.scheme or z.netloc or u.startswith('//'):continue
    raw=unquote(z.path);t=(ROOT/raw.lstrip('/')) if raw.startswith('/') else p.parent/raw
    if not raw:t=p
    if raw.endswith('/') or t.is_dir():t=t/'index.html'
    t=t.resolve();self.assertTrue(t.is_file(),f'{p} -> {u}')
    if z.fragment and t.suffix=='.html':self.assertIn(z.fragment,ps[t].ids,f'{p} -> {u}')
 def test_sitemap(self):
  n={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'};es=ET.parse(ROOT/'sitemap.xml').getroot().findall('s:url',n);self.assertEqual(7,len(es))
  for e in es:
   u=e.find('s:loc',n).text;self.assertNotIn('wortmeldung',u);p=urlsplit(u).path.lstrip('/');t=ROOT/p/'index.html' if (not p or p.endswith('/')) else ROOT/p;self.assertTrue(t.is_file(),u)
  for slug,dt in {'windows-spracheingabe-alternative':'2026-10-20','outlook-teams-diktieren':'2026-10-19','eigener-api-schluessel':'2026-10-20'}.items():
   e=next(x for x in es if slug in x.find('s:loc',n).text);self.assertEqual(dt,e.find('s:lastmod',n).text)
   self.assertEqual(dt,re.search(r'"dateModified"\s*:\s*"([^"]+)"',(ROOT/'wortlaut'/slug/'index.html').read_text()).group(1))
 def test_csp(self):
  for p in PAGES:
   s=p.read_text();m=re.search(r'<meta\s+http-equiv="Content-Security-Policy"\s+content="([^"]+)"',s,re.I);self.assertIsNotNone(m,p);c=html.unescape(m.group(1));self.assertIn("object-src 'none'",c);self.assertNotIn('unsafe-inline',c);self.assertNotRegex(s,r'\sstyle\s*=')
   for b in re.findall(r'<script\b[^>]*type="application/ld\+json"[^>]*>(.*?)</script>',s,re.S|re.I):
    json.loads(b);h="'sha256-"+base64.b64encode(hashlib.sha256(b.encode()).digest()).decode()+"'";self.assertIn(h,c,p)
 def test_fixes(self):
  for f in ('index.html','wortlaut/index.html'):self.assertNotRegex((ROOT/f).read_text(),r'<noscript>\s*<p')
  c=(ROOT/'assets/site.css').read_text();self.assertNotIn('display:none}.abschnitt',c);self.assertIn('nav{flex-wrap:wrap',c);self.assertIn('html{scroll-behavior:auto}',c)
  self.assertIn('noindex',(ROOT/'404.html').read_text());self.assertIn('id="kontakt"',(ROOT/'wortlaut/index.html').read_text())
 def test_wortlaut_and_release_hash(self):
  s=(ROOT/'wortlaut/index.html').read_text();self.assertNotIn('ruht die Weiterentwicklung',s);self.assertNotIn('Modell je einzelnem Modus',s)
  for x in ('Wortlaut.zip','Wortlaut-Ordner.zip','Wortlaut.exe','SECURITY.md','<!-- neu:liste:start -->'):self.assertIn(x,s)
  q=importlib.util.spec_from_file_location('neu',ROOT/'tools/neuigkeiten.py');m=importlib.util.module_from_spec(q);q.loader.exec_module(m)
  a="""<meta http-equiv="Content-Security-Policy" content="script-src 'self'"><script type="application/ld+json">{"softwareVersion":"2.5.2"}</script>""";a=m.csp_aktualisieren(a);h=m.jsonld_hashes(a)[0];b=m.csp_aktualisieren(a.replace('2.5.2','2.5.3'));self.assertNotIn(h,b);self.assertEqual(b,m.csp_aktualisieren(b))
 def test_docs_ci(self):
  for f in ('CHANGELOG.md','docs/specs/WEB-CLEANUP-01.md','docs/betrieb/oesterle-cloud.md'):self.assertTrue((ROOT/f).is_file())
if __name__=='__main__':unittest.main()
