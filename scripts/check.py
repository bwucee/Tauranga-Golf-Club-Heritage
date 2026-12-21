from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
R=Path(__file__).resolve().parents[1]
class Scan(HTMLParser):
 def __init__(self): super().__init__();self.links=[];self.ids=set();self.imgs=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.add(a['id'])
  if tag=='a' and 'href' in a:self.links.append(a['href'])
  if tag in ('img','link','script'):
   url=a.get('href') if tag=='link' else a.get('src')
   if url:self.links.append(url)
  if tag=='img':assert 'alt' in a,'Missing image alt'
scans={}
for p in R.glob('*.html'):
 s=Scan();s.feed(p.read_text());scans[p]=s
for p,s in scans.items():
 for link in s.links:
  u=urlsplit(link)
  if u.scheme or u.netloc:continue
  t=p.parent/unquote(u.path) if u.path else p
  assert t.exists(),f'{p.name}: missing {link}'
  if u.fragment and t in scans:assert u.fragment in scans[t].ids,f'{p.name}: missing fragment {link}'
# Only the explicitly approved complete source documents in the manifest are published.
import json,hashlib,re
source_documents=json.loads((R/'content/documents.json').read_text())
allowed={R/doc['path'] for doc in source_documents}
assert set(R.rglob('*.pdf'))==allowed
for doc in source_documents:
 path=R/doc['path']
 assert path.read_bytes().startswith(b'%PDF-')
 assert hashlib.sha256(path.read_bytes()).hexdigest()==doc['sha256']
 assert path.stat().st_size==doc['bytes']
for path,scan in scans.items():
 for link in scan.links:
  u=urlsplit(link)
  if not u.scheme and u.path.endswith('.pdf'):
   target=path.parent/unquote(u.path)
   assert target in allowed
   if u.fragment:
    match=re.fullmatch(r'page=(\d+)',u.fragment)
    assert match, f'Unexpected PDF fragment: {link}'
    source=next(doc for doc in source_documents if R/doc['path']==target)
    assert 1<=int(match[1])<=source['pages']

assert not (R/'.github/workflows').exists(),'No automatic publication before review'
print(f'PASS: {len(scans)} pages; local links, PDF page destinations, images and approved source documents checked.')

# Every source page belongs to exactly one chapter and is available to the reader.
import json
book=json.loads((R/'content/book.json').read_text())
assert [p['number'] for p in book['pages']]==list(range(1,306))
assert [c['number'] for c in book['chapters'] if 1<=c['number']<=25]==list(range(1,26))
for p in book['pages']:
 assert (R/f"book-page-{p['number']:03}.html").exists()
 assert all((R/img).exists() for img in p['images'])
 assert len([c for c in book['chapters'] if c['start']<=p['number']<=c['end']])==1
 if 286<=p['number']<=304:assert p['facsimile'] and (R/p['facsimile']).exists()
 if 280<=p['number']<=284:assert 'imagined future' in (R/f"book-page-{p['number']:03}.html").read_text()
collection=json.loads((R/'content/collection.json').read_text())
index=json.loads((R/'assets/search-index.json').read_text())
catalogue=json.loads((R/'content/catalogue.json').read_text())
records=json.loads((R/'content/club-records.json').read_text())
assert sum(item['url'] == 'racecourse-reserve.html' for item in index) == 1
veterans=json.loads((R/'content/veteran-records.json').read_text())
assert [r['year'] for r in veterans['men_early']]==list(range(1953,1974))
assert [r['year'] for r in veterans['men_committees']]==list(range(1974,2001))
assert [r['year'] for r in veterans['ladies_committees']]==list(range(1987,2001))
veteran_count=1+sum(len(veterans[k]) for k in ('men_early','men_committees','ladies_committees'))
assert sum(item['url'].startswith('veteran-records.html') for item in index)==veteran_count
assert len(index)==veteran_count+306+len(collection['articles'])+len(catalogue['topics'])+len(catalogue['people'])+len(catalogue['source_records'])+1+sum(len(records[key]) for key in records)+3+sum(len(s['entries']) for s in catalogue.get('volunteer_sections',[]))+1
for item in index:
 target=urlsplit(item['url'])
 assert (R/target.path).exists()
 if target.fragment and R/target.path in scans:assert target.fragment in scans[R/target.path].ids
print('PASS: complete 305-page coverage, 25 chapters, images, reference layouts, speculation labels and search targets.')

class SourceText(HTMLParser):
 def __init__(self):super().__init__();self.inside=False;self.parts=[]
 def handle_starttag(self,tag,attrs):
  if tag=='article' and dict(attrs).get('aria-label')=='Original book text':self.inside=True
 def handle_endtag(self,tag):
  if self.inside and tag in ('p','h2','pre'):self.parts.append(' ')
  if tag=='article':self.inside=False
 def handle_data(self,data):
  if self.inside:self.parts.append(data)
for p in book['pages']:
 reader=SourceText();reader.feed((R/f"book-page-{p['number']:03}.html").read_text())
 expected=' '.join(p['text'].split())
 actual=' '.join(''.join(reader.parts).split())
 if expected:assert actual==expected,f"Source text changed while rendering page {p['number']}"
seen=set();todo=[R/'index.html']
while todo:
 current=todo.pop()
 if current in seen:continue
 seen.add(current)
 for link in scans[current].links:
  url=urlsplit(link)
  if url.scheme or url.netloc or not url.path.endswith('.html'):continue
  target=current.parent/unquote(url.path)
  if target in scans:todo.append(target)
assert seen==set(scans),f"Unreachable pages: {set(scans)-seen}"
print(f'PASS: source words preserved in all readers; all {len(seen)} pages reachable from home.')

# Cross-subject membership and contributor-supplied additions must survive each build.
topics={t['id'] for t in catalogue['topics']}
for article in collection['articles']:
 assert article['topics'] and set(article['topics'])<=topics
for record in catalogue['source_records']:
 assert set(record['topics'])<=topics
 assert all(1<=n<=48 for n in record['printed_pages'])
expected={'Jack Carter':2019,'Alison Holdem':2019,'Adrienne Coad':2022,'Jackie Reynish':2023,'Chris McAlpine':2024}
assert expected.items() <= {m['name']:int(m['year']) for m in records['life_members'] if m['year'].isdecimal()}.items()
for member in records['life_members']:
 assert member['source'] and member['year']
 assert member.get('person_id', '') in {p['id'] for p in catalogue['people']} | {''}
 assert member['name'] in (R/'life-members.html').read_text()
for entries in (records['roles'], records['championships'], records['developments']):
 assert all(entry['source'] for entry in entries)
for trophy in records['trophies']:
 assert all((trophy | row)['source'] for row in trophy['winners'])
assert '2026-11' in (R/'club-records.html').read_text()
assert 'Maurice Code' not in ' '.join(json.loads((R/'content/heritage-additions.json').read_text())['jack_carter']['paragraphs'])
assert (R/'jack-carter.html').read_text().count('Maurice Coad')>=2
assert len({p['id'] for p in catalogue['people']})==len(catalogue['people'])
assert all(not (280<=n<=284) for p in catalogue['people'] for n in p['book_pages'])
print('PASS: subject cross-links, programme references, continuing club registers and sourced life memberships.')

for section in catalogue.get('volunteer_sections',[]):
 for entry in section['entries']:
  assert all(1<=n<=305 and not 280<=n<=284 for n in entry['book_pages'])
assert 'volunteers-benefactors' in topics
print('PASS: volunteer subject entries retain valid source pages and exclude the imagined future.')

programme=json.loads((R/'content/catalogue.json').read_text())
for record in programme['source_records']:
 expected=f'pdf-viewer/web/viewer.html?file=../../documents/spalding-masters-1968-searchable.pdf#page={record["printed_pages"][0]+2}'
 for topic in record['topics']:assert expected in (R/f'topic-{topic}.html').read_text()
assert 'pdf-viewer/web/viewer.html?file=../../documents/pars-from-the-past.pdf#page=186' in (R/'book-page-186.html').read_text()
assert all('pdf-viewer/web/viewer.html?file=../../'+doc['path']+'#page=1' in (R/'archive.html').read_text() for doc in source_documents)
print('PASS: archive contains complete PDFs; programme references map printed pages to PDF pages.')

from urllib.parse import parse_qs
for path,scan in scans.items():
 for link in scan.links:
  u=urlsplit(link)
  if u.path=='pdf-viewer/web/viewer.html':
   file=parse_qs(u.query).get('file',[''])[0]
   source=(R/'pdf-viewer/web'/file).resolve()
   assert source in {p.resolve() for p in allowed}
   doc=next(doc for doc in source_documents if (R/doc['path']).resolve()==source)
   assert re.fullmatch(r'page=\d+',u.fragment)
   assert 1<=int(u.fragment.split('=')[1])<=doc['pages']
assert '2000–Future' in (R/'timeline.html').read_text()
assert 'Looking ahead' in (R/'chapter-modern.html').read_text()
assert 'person-jackie-reynish.html' in (R/'timeline.html').read_text()
assert 'looking-ahead.html' not in {t[3]+'.html' for t in collection['timeline']}
assert all(s in (R/'index.html').read_text() for s in ['collection-shortcuts','people-index.html','archive.html','editorial-updates.html'])
print('PASS: reader links target valid original PDF pages; 2000–Future distinguishes milestones and future discussion.')

# Name links preserve punctuation, disambiguate full names and connect back to people.
from person_links import PersonLinks
names = PersonLinks(catalogue['people'])
probe = "Phyl Sandlant’s help; Michael Sandlant, Dave Mowat and Joyce Paris. Joyce and Parisian remain plain."
linked = names.render(probe)
assert 'person-phyll-sandlant.html' in linked and 'person-mike-sandland.html' in linked
assert linked.count('class="person-link"') == 4
assert 'person-david-mowat.html' in linked and 'person-joyce-paris.html' in linked
assert names.ids('Joyce and Parisian') == set()
assert names.ids('NotJoyce Paris') == set()
assert names.ids('Joyce\nParis') == {'joyce-paris'}
assert 'person-joyce-paris.html' in (R/'book-page-142.html').read_text()
assert 'person-phyll-sandlant.html' in (R/'book-page-106.html').read_text()
assert 'class="linked-book-text" href="book-page-142.html"' in (R/'person-joyce-paris.html').read_text()
assert 'women-in-leadership.html' in (R/'person-joyce-paris.html').read_text()
assert 'heritage-hazel-casey-joyce-paris.jpg' in (R/'person-joyce-paris.html').read_text()
assert 'Names &amp; connections' in (R/'pdf-viewer/web/viewer.html').read_text()
print('PASS: full names and verified aliases link to connected person records without changing source text.')
