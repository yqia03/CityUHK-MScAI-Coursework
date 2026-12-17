"""Check a local mirror of the six published directories. No network or dependencies."""
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote, unquote, urljoin, urlsplit
import argparse
import json
import re

CONFIG=json.loads((Path(__file__).parent/'catalog.json').read_text(encoding='utf-8'))
SLUGS={'hub':CONFIG['hub'],**{k:c['slug'] for k,c in CONFIG['courses'].items()}}
HOST=CONFIG['owner']+'.github.io'
ORIGIN='https://'+HOST


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=Counter()
        self.urls=[]
        self.home=[]
        self.platform=False
        self.lang='zh'

    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if tag=='html':
            self.platform='data-platform' in attrs
            self.lang=attrs.get('lang','zh')
        if 'id' in attrs:
            self.ids[attrs['id']]+=1
        if tag=='a' and 'name' in attrs:
            self.ids.setdefault(attrs['name'],1)
        if 'data-overview' in attrs:
            self.home.append(attrs.get('href',''))
        for name in ('src','href','poster'):
            url=attrs.get(name)
            if url and not url.lower().startswith(('data:','mailto:','blob:','javascript:')):
                self.urls.append(url)


def check(root):
    result=defaultdict(Counter)
    pages={}
    files=set()
    refs=[]
    errors=[]
    for key,slug in SLUGS.items():
        folder=root/slug
        if not (folder/'index.html').is_file():
            errors.append(f'{key} missing published entry')
            continue
        for f in sorted(folder.rglob('*')):
            if not f.is_file():
                continue
            path='/'+f.relative_to(root).as_posix()
            files.add(path)
            result[key]['files']+=1
            if f.suffix.lower()=='.css':
                for url in re.findall(r'url\(\s*["\']?([^)"\']+)',f.read_text(encoding='utf-8')):
                    if not url.startswith(('data:','#')):
                        refs.append((path,url.strip()))
                        result[key]['css']+=1
            if f.suffix.lower() not in ('.html','.htm'):
                continue
            doc=Page()
            doc.feed(f.read_text(encoding='utf-8'))
            pages[path]=doc
            result[key]['html']+=1
            if doc.platform:
                result[key]['platform']+=1
                for ident,count in doc.ids.items():
                    if count>1:
                        errors.append(path+' duplicate #'+ident)
                if key!='hub':
                    expected=ORIGIN+'/'+SLUGS['hub']+('/' if doc.lang=='en' else '/zh.html')
                    if not doc.home or any(url!=expected for url in doc.home):
                        errors.append(path+' overview URL')
            refs.extend((path,url) for url in doc.urls)
            result[key]['references']+=len(doc.urls)
        for index in ['directory','search']:
            if index=='search' and key=='hub':
                continue
            data=(folder/('assets/'+index+'.js')).read_text(encoding='utf-8')
            records=json.loads(data.split('=',1)[1].strip().removesuffix(';'))
            if index=='search' and (folder/'search-index.json').exists():
                if records!=json.loads((folder/'search-index.json').read_text(encoding='utf-8')):
                    errors.append(key+' worker and fallback indexes differ')
            result[key][index]=len(records)
            for record in records:
                refs.append(('/'+slug+'/',record.get('href') or record['url']))
    for path,url in refs:
        dest=urlsplit(urljoin(ORIGIN+quote(path),url))
        if dest.hostname!=HOST:
            continue
        place=unquote(dest.path)
        if place.split('/')[1] not in SLUGS.values():
            if place.startswith('/CityUHK-'):
                errors.append(path+' unknown overview '+url)
            continue
        if place.endswith('/'):
            place+='index.html'
        elif place not in files and place+'/index.html' in files:
            place+='/index.html'
        if place not in files:
            errors.append(path+' missing '+url)
            continue
        if place not in pages or not dest.fragment or dest.fragment.startswith(':~:'):
            continue
        ids=pages[place].ids
        if unquote(dest.fragment) not in ids and dest.fragment not in ids:
            errors.append(path+' missing anchor '+url)
    return {'sites':result,'checks':len(refs),'errors':list(dict.fromkeys(errors))}


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('site',type=Path,help='Parent of the staged project slugs')
    report=check(parser.parse_args().site)
    print(json.dumps(report,ensure_ascii=False,indent=2))
    raise SystemExit(bool(report['errors']))
