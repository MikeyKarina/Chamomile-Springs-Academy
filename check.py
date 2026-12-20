"""Check the static export without a network connection."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import re
root = Path(__file__).parent / 'dist'
files = list(root.glob('*.html'))
assert len(files) == 6
class Check(HTMLParser):
    def __init__(self,doc):
        super().__init__()
        self.doc = doc
        self.ids = set()
        self.links = []
        self.tags = []
        self.feed(doc.read_text())
        for tag in ['title','h1','main','footer','header']:
            assert self.tags.count(tag)==1, (doc,tag)
    def handle_starttag(self,tag,attrs):
        fields=dict(attrs)
        self.tags.append(tag)
        if 'id' in fields:
            assert fields['id'] not in self.ids
            self.ids.add(fields['id'])
        if tag=='img':
            assert 'alt' in fields
        for key in ['href','src']:
            if key in fields:
                assert fields[key]
                self.links.append(fields[key])
        for key in ['for','aria-controls','aria-labelledby']:
            if key in fields: self.links.append('#'+fields[key])
docs = {path: Check(path) for path in files}
count = 0
for path,doc in docs.items():
    for link in doc.links:
        url = urlsplit(link)
        if url.scheme: continue
        dest = root / url.path if url.path else path
        assert dest.is_file(),(path,dest)
        if url.fragment: assert url.fragment in docs[dest].ids,(path,link)
        count+=1
for asset in re.findall(r'url\((assets/[^)]+)\)', (root/'style.css').read_text()):
    assert (root/asset).is_file()
print(len(docs),'pages and',count,'internal references passed')
