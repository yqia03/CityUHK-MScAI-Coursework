"""Template and configuration tests. Fixtures exist only in memory or temporary directories."""
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main
from unittest.mock import patch
import json
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from sync import CATALOG, COURSES, directory, outputs
from render import render
from portfolio import hub, notes, CASES
from static_pages import compile_static
from ui import Page, canonical
from validate import validate_catalog


def fixture(code):
    return {
        'slug':'test-'+code,'unit':'讲','zh':code,'en':code,
        'short':code,'shortEn':code,'intro':'Test only',
        'zhTopics':'A、B','enTopics':'A, B','refs':'@/tree/main',
        'lessons':[{'no':'01','url':'Lecture/01/index.html','title':'One',
                    'en':'One','summary':'Example','parts':[{'title':'Section','url':'Lecture/01/section.html'}]}],
        'indexPages':['Lecture/01/index.html','Lecture/01/section.html']
    }


class PlatformTests(TestCase):
    def test_footer_supports_the_current_repository(self):
        for key in ['hub', *COURSES]:
            for lang in ['zh', 'en']:
                page=Page(key, 'nested/index.html', lang)
                footer=page.footer()
                slug=CATALOG['hub'] if key=='hub' else COURSES[key]['slug']
                self.assertEqual(footer.count('class="repo-support"'),1)
                self.assertIn(f'class="repo-support" href="https://github.com/{CATALOG["owner"]}/{slug}"',footer)
                self.assertIn('star the repository' if lang=='en' else 'Star 支持作者',footer)

    def test_catalog(self):
        validate_catalog(CATALOG)

    def test_adding_courses_without_placeholders(self):
        with patch.dict(COURSES,{'cs0001':fixture('cs0001'),'cs0002':fixture('cs0002')}):
            validate_catalog(CATALOG)
            summary=hub('zh')
            self.assertIn('many-courses',summary)
            for key in ['cs0001','cs0002']:
                self.assertIn('data-open="'+key+'"',summary)
                self.assertNotIn('/test-'+key+'/visual/',summary)
                output=render(key,'index.html',key)
                self.assertIn('cityu-unified.css',output)
                for element in ['class="study-feature"','id="work"','id="course-materials"','id="final-cheatsheet"','href="#work"']:
                    self.assertNotIn(element,output)
                self.assertIn('/test-'+key+'/Lecture/01/section.html',directory())

    def test_static_metadata_only_sync_preserves_unlisted_files(self):
        key='cs0001'
        with patch.dict(COURSES,{key:fixture(key)}), TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/'Lecture/01').mkdir(parents=True)
            body='<h1 id="a">Example</h1><h2 id="b">Second</h2><p>Two</p>'
            for page in ['index.html','Lecture/01/index.html','Lecture/01/section.html']:
                (root/page).write_text('<title>'+page+'</title><!--study:content-->'+body+'<!--/study:content-->',encoding='utf-8')
            archive=root/'Lecture/01/original.html'
            archive.write_bytes(b'not a template')
            for target,content in outputs(root,key).items():
                target.parent.mkdir(parents=True,exist_ok=True)
                target.write_text(content,encoding='utf-8')
            self.assertFalse((root/'visual/index.html').exists())
            self.assertEqual(len(compile_static(root,key)),3)
            self.assertEqual(compile_static(root,key,check=True),[])
            self.assertEqual(archive.read_bytes(),b'not a template')
            data=(root/'assets/search.js').read_text(encoding='utf-8')
            self.assertEqual(len(json.loads(data.split('=',1)[1].strip().removesuffix(';'))),4)
            self.assertNotIn('not a template',data)
            self.assertIn('href="../../Lecture/01/section.html"',(root/'Lecture/01/index.html').read_text(encoding='utf-8'))
            self.assertIn('href="../../index.html#curriculum"',(root/'Lecture/01/section.html').read_text(encoding='utf-8'))

    def test_duplicate_or_unsafe_sources_are_rejected(self):
        for field,value in [('pages',['Lecture/01/index.html']),('pages',['../elsewhere.html']),
                            ('pages',['%2e%2e/elsewhere.html']),('indexPages',['Assignment/Answers/index.html']),
                            ('refs','javascript:void(0)'),('story',True)]:
            config=deepcopy(CATALOG)
            config['courses']['cs0001']={**fixture('cs0001'),field:value}
            with self.subTest(field=field,value=value), self.assertRaises(ValueError):
                validate_catalog(config)

    def test_directory_is_metadata(self):
        items=json.loads(directory().split('=',1)[1].strip().removesuffix(';'))
        self.assertTrue(all(set(row)=={'title','text','context','href'} for row in items))
        self.assertTrue(all(row['href'].startswith('https://') for row in items))

    def test_project_index_and_aggregate_evidence(self):
        records=json.loads(directory(include_projects=True).split('=',1)[1].strip().removesuffix(';'))
        targets={row['href'].split('#')[-1] for row in records if row['context'].startswith('Portfolio')}
        self.assertEqual(targets,set(CASES))
        generated=dict(notes())
        self.assertEqual(len(generated),2*len(CASES))
        for language,filename in [('en','README.md'),('zh','README.zh-CN.md')]:
            page=hub(language)
            for case_id,case in CASES.items():
                self.assertIn(f'id="{case_id}"',page)
                document=generated[Path('work',case_id,filename)]
                self.assertIn('(results.csv)',document)
                self.assertIn(CASES[case_id]['role'][0 if language=='en' else 1],document)
                for field,*_ in case['charts']:
                    self.assertIn(f'aria-controls="{case_id}-{field}"',page)
                    self.assertEqual(page.count(f'id="{case_id}-{field}"'),1)

    def test_reading_paths_and_overview(self):
        for key,course in COURSES.items():
            for lesson in course['lessons']:
                for part in [lesson,*lesson.get('parts',[])]:
                    page=Page(key,part['url'])
                    self.assertIs(page.lesson,lesson)
                    self.assertIs(page.part,part)
                    self.assertTrue(page.overview.endswith('/'+CATALOG['hub']+'/zh.html'))
                    self.assertIn('href="'+page.overview+'"',page.header())
                    if part['url'].endswith('/'):
                        self.assertEqual(canonical(part['url']+'index.html'),canonical(part['url']))
            self.assertTrue(Page(key,'index.html','en').overview.endswith('/'+CATALOG['hub']+'/'))


if __name__=='__main__':
    main()
