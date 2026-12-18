"""Compile only the boundary of the portable CS6480 exam. Never relax its CSP."""
from ui import Page
from pathlib import Path

START='<!--study:exam-'
END='<!--/study:exam-'
SHARED=Path(__file__).parent/'shared'


def replace(source,area,anchor,value):
    left,right=START+area+'-->', END+area+'-->'
    if left in source:
        before,rest=source.split(left,1)
        after=rest.split(right,1)[1]
        return before+left+value+right+after
    return source.replace(anchor,left+value+right+'\n'+anchor,1)


def compile_review(path):
    source=path.read_text(encoding='utf-8')
    page=Page('cs6480','final-review/index.html','en')
    css=(SHARED/'study.css').read_text()
    # Scope just the common controls. The paper, diagrams and virtual pages keep their own typography.
    tokens,rest=css.split('.study, .study *',1)
    header='.study, .study *'+rest.split('.study progress {',1)[0]
    header=header.replace('body.study','.exam-bridge').replace('html {scroll-padding-top:calc(var(--bar) + 18px); -webkit-text-size-adjust:100%}','')
    # Keep the course controls and paper tabs together so the router measures one sticky header.
    responsive=(SHARED/'exam.css').read_text()
    markup=page.header().replace('aria-controls="site-navigation"','aria-controls="contents"').replace('aria-controls="site-search"','aria-controls="lookup"')
    network,controls=markup.split('<header class="site-header">')
    controls=controls.removesuffix('</header>')
    meta=f'''
<style>
{tokens.replace(':root[data-theme="dark"]','[data-theme="dark"] .exam-bridge').replace(':root', '.exam-bridge')}
@scope (.exam-bridge) {{
{header}
}}
{responsive}
</style>
<script>{(SHARED/'theme.js').read_text()}</script>
'''
    block=f'''
<div class="study exam-bridge"><div class="site-header">{controls}</div></div>
<script>
(() => {{
  const find = id => document.getElementById(id);
  find('site-nav-open').onclick = () => find('contentsOpen').click();
  find('site-search-open').onclick = () => find('searchOpen').click();
  const menu=document.querySelector('.course-menu');
  document.addEventListener('click',e=>{{if(!menu.contains(e.target))menu.open=false}});
  document.addEventListener('keydown',e=>{{if(e.key==='Escape'&&menu.open){{menu.open=false;menu.querySelector('summary').focus()}}}});
}})();
</script>
'''
    if 'content="default-src \'none\'' not in source or 'connect-src \'none\'' not in source:
        raise ValueError('Expected an offline document')
    source=source.replace('<html lang="en">','<html lang="en" data-course="cs6480">')
    source=replace(source,'style','</head>',meta)
    source=replace(source,'support','<footer class="frame foot">',
                   f'<div class="frame exam-support">{page.support_link()}</div>')
    source=replace(source,'header','<header class="headerbar" id="mast">',f'<div class="study exam-bridge">{network}</div>')
    source=replace(source,'controls','<div class="frame headerin">',block)
    for tab,long,short in [('study','Study guide','Guide'),('v3','v3 walkthrough','v3 paper'),('mock','Timed mock','Mock'),('quick','Quick sheet','Quick')]:
        prefix=f'data-tab="{tab}">'
        source=source.replace(prefix+long, prefix+f'<span class="tab-full">{long}</span><span class="tab-short">{short}</span>')
    return source
