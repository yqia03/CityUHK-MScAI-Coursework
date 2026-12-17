"""Fail before rendering for unsafe paths, duplicate routes and incomplete feature definitions."""
from urllib.parse import urlsplit, unquote
import re
from ui import canonical, public_routes
from figures import figure
from visual import STORIES, EXPERIMENTS


def require(ok,message):
    if not ok:
        raise ValueError(message)


def check_url(path):
    require(isinstance(path,str) and path and not re.search(r'''[\\<>"'\x00-\x1f]''',path),f'Invalid URL: {path}')
    dest=urlsplit(path)
    require(not dest.scheme or (path.startswith('https://') and dest.hostname),f'Expected HTTPS: {path}')
    require(not path.startswith('/') and '..' not in unquote(dest.path).split('/'),f'Expected a local route or full URL: {path}')
    require(not path.startswith('@') or path.startswith('@/'),f'Invalid repository link: {path}')


def validate_catalog(config):
    slugs=set()
    courses=config['courses']
    for slug in [config['hub'],*(c['slug'] for c in courses.values())]:
        require(re.fullmatch(r'[A-Za-z0-9_-][A-Za-z0-9_.-]*',slug) and slug.lower() not in slugs,
                'Missing or duplicate Pages project: '+slug)
        slugs.add(slug.lower())
    for key,c in courses.items():
        kind=c.get('adapter','static')
        require(re.fullmatch(r'cs\d{4,5}',key) and kind in ('node','python','static'),'Invalid course or build type: '+key)
        require(c.get('lessons') and c.get('unit') in ('周','讲'),key+' needs a real reading order')
        for field in ('zh','en','short','shortEn','zhTopics','enTopics','intro','refs'):
            require(c.get(field),f'{key} missing {field}')
        if c.get('story'):
            require(c.get('feature') and key in STORIES and key in EXPERIMENTS and figure(key,c),
                    key+' missing artwork or walkthrough. Omit story until the example is ready.')
        if c.get('feature'):
            for field in ('featureEn','target','kind','kindEn','zhCaption','enCaption'):
                require(c.get(field),f'{key} incomplete featured work: {field}')
        for field in ('refs','work','materials','review','target','original'):
            if c.get(field):
                check_url(c[field])
        for field in ('library','workTabs'):
            for label,path in c.get(field,[]):
                require(label,f'{key} missing shortcut label')
                check_url(path)
        seen=set()
        for route in public_routes(c):
            check_url(route)
            require(re.fullmatch(r'[\w./-]+',route) and (route.endswith('.html') or (kind!='static' and route.endswith('/'))),
                    f'{key} invalid source page: {route}')
            name=canonical(route)
            require(name not in seen,f'{key} duplicate page: {route}')
            seen.add(name)
        ids=set()
        for lesson in c['lessons']:
            number=lesson['no']
            require(re.fullmatch(r'\d+(?:-\d+)?',number) and number not in ids,f'{key} duplicate or invalid lesson {number}')
            ids.add(number)
            for field in ('title','en','summary'):
                require(lesson.get(field),f'{key} lesson {number} needs {field}')
            if lesson.get('material'):
                check_url(lesson['material'])
        for group,links in c.get('groups',{}).items():
            require(group in ('work','materials','review'),f'{key} unknown group {group}')
            for label,url,details in links:
                require(label and details,f'{key} incomplete group link')
                check_url(url)
        for route in c.get('indexPages',[]):
            require(route in public_routes(c) and route!='index.html' and 'answers' not in route.lower().split('/'),
                    f'{key} supplementary search route is outside its release list: {route}')
        for route,guide in c.get('guides',{}).items():
            require(route in seen,f'{key} missing guide page: {route}')
            for row in guide:
                check_url(row['target'])
