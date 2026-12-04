from pathlib import Path
import csv
root = Path(__file__).resolve().parents[1]
def rows(p):
    with (root/p).open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))
src=rows('01_SOURCES/SOURCE_INDEX.csv')
queue=rows('01_SOURCES/SOURCE_QUEUE.csv')
ids={r['source_id'] for r in src} | {r['queue_id'] for r in queue}
assert len(ids)==len(src)+len(queue)
assert len(src)>=14
assert all(len(r['commit'])==40 and r['commit'] in r['url'] for r in src)
for p,keys in [('03_THEOREMS/REGISTER.csv',['source_id']),('04_ACCESS/MECHANISMS.csv',['source_id']),('05_CORRESPONDENCE/MAP.csv',['source_a','source_b']),('06_LIMITS/LIMITS.csv',['source_id']),('02_ATLAS/OBJECTS.csv',['source_id'])]:
    for r in rows(p):
        assert all(r[k] in ids for k in keys),(p,r)
docs=rows('01_SOURCES/DOCUMENT_INDEX.csv')
assert len({r['document_id'] for r in docs})==len(docs)>0
for r in docs:
    assert r['source_id'] in ids and r['commit']==src[0]['commit'] and r['commit'] in r['locator'],r
cat=rows('02_ATLAS/CATEGORIES.csv')
assert len(cat)==13
assert all((root/'02_ATLAS'/r['folder']/'README.md').is_file() for r in cat)
assert all((root/'10_MONOGRAPH'/f'PART_{i:02}.md').is_file() for i in range(1,11))
assert (root/'01_SOURCES/Roadmap.pdf').is_file()
print('PASS:',len(docs),'indexed documents, source references, 13 atlas categories and 10 monograph parts. Structural check only; no proof or remote verification.')
