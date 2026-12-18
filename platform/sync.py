"""Synchronize local checkouts. Does not clone, fetch, install, commit or deploy."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
SHARED=HERE/'shared'
sys.path.insert(0,str(SHARED))
from ui import Page, CATALOG,COURSES,GIT,ORIGIN,VERSION,adapter,favicon
from portfolio import hub, notes, CASES, BASE
from visual import visual
from static_pages import compile_static, public_search
from exam import compile_review
from validate import validate_catalog

LIBRARY=['ui.py','render.py','figures.py','visual.py','resources.py']


def directory(*, include_projects=False):
    result=[]
    for key,c in COURSES.items():
        context=key.upper()+' · '+c['short']
        base=ORIGIN+c['slug']+'/'
        def add(title,path,text):
            href=path if path.startswith('https://') else GIT+c['slug']+path[1:] if path.startswith('@') else base+path
            result.append(dict(context=context,title=title,text=text,href=href))
        add(c['zh']+' · '+c['en'],'',c['zhTopics']+' / '+c['enTopics'])
        if c.get('feature'):
            target='visual/index.html' if c.get('story') else c['target']
            add(c['feature']+' · '+c['featureEn'],target,c['kind']+' · '+c['zhCaption'])
        for l in c['lessons']:
            add(l['no']+' · '+l['title']+' / '+l['en'],l['url'],l['summary'])
            for child in l.get('parts',[]):
                add(child['title'],child['url'],l['title'])
        for group in c.get('groups',{}).values():
            for name,path,description in group:
                add(name,path,description)
    if include_projects:
        for name, case in CASES.items():
            result.append(dict(context='Portfolio · 作品集 · '+case['course'].upper(),
                               title=' · '.join(case['label']),
                               text=' · '.join([case['tools'], *case['short'], *case['title']]),
                               href=BASE+'#'+name))
    return 'window.STUDY_DIRECTORY = ' +json.dumps(result,ensure_ascii=False,separators=(',',':'))+';\n'


def catalog_for(key):
    # Cross-course navigation is metadata only. Never copy another course's teaching files.
    other={k:{i:c[i] for i in ('slug','short','shortEn')} for k,c in COURSES.items()}
    other[key]=COURSES[key]
    return json.dumps({**CATALOG,'courses':other},ensure_ascii=False,indent=2)+'\n'


def outputs(root,key):
    kind=adapter(key)
    static=kind=='static'
    web=root/({'node':'web','python':'docs/assets'}.get(kind,'assets'))
    files={web/'theme.js':(SHARED/'theme.js').read_text(),
           web/('cityu-unified.css' if static else 'study.css'):(SHARED/'study.css').read_text(),
           web/('cityu-unified.js' if static else 'app.js'):(SHARED/'study.js').read_text(),
           web/'directory.js':directory(include_projects=(key=='hub'))}
    if static or key=='hub':
        files[web/'favicon.svg']=favicon()
    if key=='hub':
        files[root/'index.html']=hub('en')
        files[root/'zh.html']=hub('zh')
        for relative, content in notes():
            files[root/relative] = content
    else:
        library=root/'scripts/study'
        for file in LIBRARY+(['static_pages.py'] if static else []):
            files[library/file]=(SHARED/file).read_text()
        files[library/'catalog.json']=catalog_for(key)
        if key=='cs5486':
            # The single-file book has its own stylesheet and can be rebuilt without the hub.
            link=Page(key).support_link()
            files[library/'support.mjs']='export const supportLink = '+json.dumps(link,ensure_ascii=False)+';\n'
        if COURSES[key].get('story'):
            files[web/'visual.js']=(SHARED/'visual.js').read_text()
            if static:
                files[root/'visual/index.html']=visual(key)
        if COURSES[key].get('indexPages'):
            files[web/'search.js']=public_search(root,key,COURSES[key]['indexPages'])
    if key=='cs6480':
        exam=root/'final-review/index.html'
        files[exam]=compile_review(exam)
    return files


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=HERE.parents[1])
    parser.add_argument('--only',nargs='+',choices=['hub',*COURSES])
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    args.root=args.root.resolve()
    validate_catalog(CATALOG)
    stale=[]
    for key in args.only or ['hub',*COURSES]:
        root=(args.root/key).resolve()
        if not (root/'.git').exists():
            raise SystemExit('Expected local checkout: '+str(root))
        for path,value in outputs(root,key).items():
            if not path.exists() or path.read_text(encoding='utf-8')!=value:
                if args.check:
                    stale.append(str(path.relative_to(args.root)))
                else:
                    path.parent.mkdir(exist_ok=True,parents=True)
                    path.write_text(value,encoding='utf-8')
        if adapter(key)=='static':
            changed=compile_static(root,key,check=args.check)
            if args.check:
                stale.extend(key+'/'+route for route in changed)
        if key=='cs5495':
            archive=root/'Assignment/Answers'
            manifest=archive/'SHA256SUMS.txt'
            checksum=hashlib.sha256((archive/'index.html').read_bytes()).hexdigest()
            rows=manifest.read_text().splitlines(keepends=True)
            updated=''.join(checksum+line[64:] if line[64:].strip()=='index.html' else line for line in rows)
            if updated!=manifest.read_text():
                if args.check:
                    stale.append('CS5495 archive digest')
                else:
                    manifest.write_text(updated)
        print(key,VERSION,'checked' if args.check else 'synchronized')
    if stale:
        raise SystemExit('Stale files:\n'+'\n'.join(stale))


if __name__=='__main__':
    main()
