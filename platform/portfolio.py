"""Bilingual portfolio and GitHub case notes, rendered from public aggregate results."""
from csv import DictReader
from html import escape as esc
from pathlib import Path

from figures import figure
from ui import Page, COURSES, GIT, HUB, ORIGIN, icon

ROOT = Path(__file__).resolve().parent.parent
REPO = GIT + HUB
BASE = ORIGIN + HUB + '/'
TALK = ORIGIN + 'qlora-paper-presentation/'
CASES = {
    'qa-adapters': {
        'course': 'cs5494', 'team': False,
        'label': ('LLM fine-tuning', '大模型微调'),
        'tools': 'Gemma 4 E4B · QLoRA · T4',
        'title': ('Where did fine-tuning help most?', '微调在哪类问题上帮助最大？'),
        'short': ('65 more exact matches', '多答对 65 题'),
        'lead': (
            'On 350 questions with a supplied passage, exact matches rose from 180 to 245. On 330 questions without a passage, they rose from 80 to 85.',
            '在 350 道给定材料的问答题中，完全匹配从 180 题增至 245 题。另 330 道无材料问答只从 80 题增至 85 题。'),
        'role': (
            'I grouped examples by source before splitting the data, ran zero-shot and three-shot baselines, then trained and evaluated a 4-bit QLoRA adapter.',
            '我按原始来源分组划分数据，运行零样本和三样本基线，再训练并评估基于 4 位量化模型的 QLoRA 适配器。'),
        'method': (
            'I reserved 907 of 9,067 labeled examples for validation. I froze the NF4 base model and trained rank-8 adapters on query and value projections for one epoch on 8,160 examples. I saved the final predictions before scoring all three runs on the same 1,007 questions.',
            '9,067 条标注样本中，907 条留作验证。冻结 NF4 量化的基座，在查询和值投影上训练秩为 8 的适配器，8,160 条样本训练一轮。固定输出后，在同一批 1,007 题上为三种方法评分。'),
        'limit': (
            'The passages came with the questions, so this measures answering with context. Retrieval quality was never tested. Math remained difficult at 107 correct out of 327. Each configuration ran once.',
            '题目已附材料，实验衡量的是利用给定上下文作答的能力，未测试检索质量。数学题仍只答对 107/327。每种配置运行一次。'),
        'source': (
            'Individual experiment report, test results on page 1 and protocol on pages 2–3. EM means exact match. The mean gives equal weight to QA F1, passage F1 and math accuracy. Rates are rounded to four decimals.',
            '个人实验报告第 1 页测试结果及第 2–3 页实验设置。EM 表示完全匹配。综合分为无材料问答 F1、材料问答 F1 和数学准确率的等权平均，各项保留四位小数。'),
        'headers': ('Method|QA EM|QA F1|Passage EM|Passage F1|Math accuracy|Mean','方法|问答 EM|问答 F1|材料 EM|材料 F1|数学准确率|综合分'),
        'fields': 'method qa_em qa_f1 passage_em passage_f1 math_accuracy task_mean',
        'charts': [
            ('passage_em', ('Passage', '材料问答'), ('Exact matches out of 350', '完全匹配题数，满分 350'), 350, 0),
            ('qa_em', ('QA', '普通问答'), ('Exact matches out of 330', '完全匹配题数，满分 330'), 330, 0),
            ('math_accuracy', ('Math', '数学'), ('Correct answers out of 327', '正确题数，满分 327'), 327, 0),
            ('task_mean', ('Mean', '综合分'), ('Mean of three task scores · 0–1', '三项得分等权平均 · 0–1'), 1, 4)],
        'links': [('talk', '', 'Related paper presentation', '相关论文讲解')],
    },
    'entity-evaluation': {
        'course': 'cs5489', 'team': True,
        'label': ('Entity recognition', '命名实体识别'),
        'tools': 'BERT · Qwen2.5-7B · CoNLL-2003',
        'title': ('Which model found whole entities?', '哪个模型能把实体找完整？'),
        'short': ('0.9252 entity F1', '实体 F1 达 0.9252'),
        'lead': (
            'On the same 500 test sentences, fine-tuned BERT scored 0.9252 in strict entity F1. Ten-shot Qwen scored 0.6807. The larger gap was in recall.',
            '在相同的 500 个测试句子上，微调 BERT 的严格实体 F1 为 0.9252，十样本提示的 Qwen 为 0.6807。两者的差距更多体现在召回率。'),
        'role': (
            'I aligned words with subwords, ran BERT fine-tuning across three seeds, and built the Qwen prompting and parsing pipeline. I checked that both systems saw the same sentence IDs.',
            '我负责词与子词对齐、三个随机种子下的 BERT 微调，以及 Qwen 提示与输出解析流程，并核对两种模型的句子编号。'),
        'method': (
            'Our team compared five approaches on English CoNLL-2003. We chose configurations using training and development data, then scored complete entity spans under strict IOB2. Both boundaries and the type had to match.',
            '团队在英文 CoNLL-2003 上比较了五类方法。用训练与开发集选择配置，再按严格 IOB2 标准评估实体。起止位置与实体类别均匹配才算正确。'),
        'limit': (
            'The chart uses the matched Test-500 subset. Architectures, pretraining and supervision all differ, so this comparison cannot isolate the effect of fine-tuning. The separate Python lesson uses fictional sentences.',
            '图表只使用两种系统共同评估的 Test-500 子集。二者的架构、预训练和监督方式均有差异，无法单独归因于微调。独立的 Python 教学示例使用虚构文本。'),
        'source': (
            'Team report, table 4 and contribution statement on pages 4–5. All values are entity-level scores on a 0–1 scale. The development subset is reported separately.',
            '团队报告第 4–5 页的表 4 与分工说明。指标按实体计算，范围为 0–1。开发子集与测试子集分列。'),
        'headers': ('Subset|System|Precision|Recall|Entity F1','子集|系统|精确率|召回率|实体 F1'),
        'fields': 'scope system precision recall entity_f1',
        'charts': [
            ('entity_f1', ('F1','F1'), ('Test-500 · Strict entity F1 · 0–1','测试集 500 句 · 严格实体 F1 · 0–1'),1,4),
            ('precision', ('Precision','精确率'), ('Test-500 · Entity precision · 0–1','测试集 500 句 · 实体精确率 · 0–1'),1,4),
            ('recall', ('Recall','召回率'), ('Test-500 · Entity recall · 0–1','测试集 500 句 · 实体召回率 · 0–1'),1,4)],
        'links': [('repo','/tree/main/Project/ner-span-evaluation','Independent scoring demo','独立评分示例')],
    },
    'bird-parts': {
        'course': 'cs5495', 'team': True,
        'label': ('Visual explanations','视觉模型解释'),
        'tools': 'CNN · XAI · Prototypes',
        'title': ('A higher score with weaker evidence?', '总分升高，原有线索却变弱了？'),
        'short': ('+4.56 score, −4.31 interaction','总分 +4.56，交互项 −4.31'),
        'lead': (
            'Swapping a gull’s wing and tail raised the target score from 19.41 to 23.97. The head–wing interaction fell from 4.88 to 0.57, and one prototype contribution almost disappeared.',
            '交换海鸥的翼和尾后，目标分数从 19.41 升至 23.97。头翼交互却从 4.88 降至 0.57，一个主要原型的贡献也几乎消失。'),
        'role': (
            'I joined the edited images to the score tables and led the AI-assisted interaction analysis. Teammates exported model scores, edited the parts, ran controls and reviewed the evidence.',
            '我将编辑后的图像与评分表对齐，并主导 AI 辅助的部件交互分析。其他成员负责导出模型分数、部件编辑、对照实验与审核。'),
        'method': (
            'We kept the target species fixed and compared the original and swapped layouts. I examined a second-order difference for the head and wing alongside a separate prototype explanation. Of 20 wing–tail swaps, six raised the score.',
            '团队固定目标鸟种，对比原布局与互换布局。我结合头翼二阶差分和另一种原型解释检查分数变化。20 次翼尾互换中，有 6 次使分数升高。'),
        'limit': (
            'The model reports a class score in its own units. The interaction and prototype values come from different decompositions. Adding them would be invalid. One image cannot establish a general rule about bird recognition.',
            '目标分数是模型输出，不代表概率。交互项与原型贡献来自两种不同的分解，不能直接相加。单张图像的结论不能直接推广到所有鸟类识别。'),
        'source': (
            'Team assignment and public Bird Parts analysis, gull example. Values retain the two-decimal precision of the published comparison. My contribution is identified as member C.',
            '团队作业及已公开的 Bird Parts 海鸥案例。沿用公开比较中的两位小数，个人分工对应成员 C。'),
        'headers': ('Layout|Target score|Head–wing interaction|Prototype 158','布局|目标分数|头翼交互|原型 158 贡献'),
        'fields': 'layout target_score head_wing_interaction prototype_158',
        'charts': [
            ('target_score', ('Score','总分'), ('Gull · Target class score','海鸥 · 目标类别得分'),25,2),
            ('head_wing_interaction', ('Interaction','交互项'), ('Head–wing interaction','头翼交互项'),5,2),
            ('prototype_158', ('Prototype','原型'), ('Prototype 158 contribution','原型 158 贡献'),8,2)],
        'links': [('page','Assignment/Bird-Parts/','Worked example','图解案例'),('page','Assignment/Answers/Assignment2/Bird-Parts.mp4','Captioned video','字幕视频')],
    },
    'kernel-regression': {
        'course':'cs5486','team':False,
        'label': ('Kernel regression','核回归'),
        'tools': 'MATLAB · ε-SVR · LS-SVM',
        'title': ('Fit once or predict often?', '训练一次，还是反复预测？'),
        'short': ('Fit and prediction costs','拟合与预测各有优势'),
        'lead': (
            'LS-SVM took 6.41 ms to fit against 89.75 ms for ε-SVR. For predictions on the entire grid the order reversed, with ε-SVR at 0.91 ms and LS-SVM at 4.57 ms.',
            'LS-SVM 的拟合中位耗时为 6.41 毫秒，ε-SVR 为 89.75 毫秒。整张网格预测时顺序反转，ε-SVR 为 0.91 毫秒，LS-SVM 为 4.57 毫秒。'),
        'role': (
            'I implemented both experiments in MATLAB, shared the same five validation folds between the models and alternated the timing order across 40 repetitions.',
            '我在 MATLAB 中搭建两组对照实验，使用相同的五折划分，在 40 次重复测量中交替安排两个模型的测试顺序。'),
        'method': (
            'I sampled 100 points from z = sin(x + y), fixed the Gaussian kernel width and chose parameters by out-of-fold MSE. I refit on all 100 points before evaluating a 101 × 101 grid. Each model had five warm-ups before timing.',
            '对 z = sin(x + y) 采样 100 点，固定高斯核宽度，以折外均方误差选参。在全部 100 个点上重新拟合，再评估 101 × 101 网格。每个模型先预热五次。'),
        'limit': (
            'Grid RMSE was 0.134672 for ε-SVR and 0.136610 for LS-SVM. Timings describe this implementation and batch size. Tuning, file writes and plotting were outside the timers.',
            '网格 RMSE 分别为 0.134672 和 0.136610。计时结果依赖本次实现和批量大小，未计入选参、文件写入与绘图。'),
        'source': (
            'Individual report and archived comparison table. Times are medians in milliseconds. Prediction covers all 10,201 query points. Lower values are better for all three displayed metrics.',
            '个人实验报告与已归档的比较表。时间为毫秒中位数，预测覆盖全部 10,201 个点。三个展示指标均为越低越好。'),
        'headers': ('Model|CV MSE|Grid RMSE|Fit (ms)|Grid prediction (ms)','模型|交叉验证 MSE|网格 RMSE|拟合 (ms)|网格预测 (ms)'),
        'fields': 'model cv_mse grid_rmse fit_median_ms grid_predict_median_ms',
        'charts': [
            ('fit_median_ms',('Fit','拟合'),('Median fit time · ms ↓','拟合耗时中位数 · 毫秒 ↓'),100,2),
            ('grid_predict_median_ms',('Predict','预测'),('Median time for 10,201 predictions · ms ↓','整张网格预测耗时中位数 · 毫秒 ↓'),5,2),
            ('grid_rmse',('Grid RMSE','网格 RMSE'),('Grid RMSE · lower is better','网格 RMSE · 越低越好'),0.15,6)],
        'links': [('repo','/blob/main/Assignment/02/solution/assignment-2-report.md','Report','实验报告'),('repo','/blob/main/Assignment/02/code/run_assignment2.m','MATLAB code','MATLAB 代码')],
    },
}

def select(text, language):
    return text[0 if language == 'en' else 1]


def role_label(case, language):
    terms = ('Team project', '团队项目') if case['team'] else ('Individual', '个人实验')
    if case is CASES['bird-parts']:
        terms = ('Team assignment', '团队作业')
    return select(terms, language)


def data(case_id):
    with (ROOT / 'work' / case_id / 'results.csv').open(encoding='utf-8', newline='') as source:
        return list(DictReader(source))


def resources(case, language):
    slug = COURSES[case['course']]['slug']
    for kind, path, en, zh in case['links']:
        base = {'page':ORIGIN + slug + '/', 'repo':GIT + slug, 'talk':TALK}[kind]
        yield select((en, zh), language), base + path


def series(case_id, field, language):
    for row in data(case_id):
        if row.get('scope', 'Test-500') != 'Test-500':
            continue
        label = next(row[key] for key in ('method','system','layout','model') if key in row)
        label = label.replace('epsilon-', 'ε-')
        if language == 'zh':
            label = {'0-shot':'零样本','3-shot':'三样本','Original':'原布局','Wing-tail swap':'翼尾互换',
                     'Qwen 10-shot':'Qwen 十样本'}.get(label, label)
        number = float(row[field])
        if field in ('qa_em', 'passage_em', 'math_accuracy'):
            number = round(number * int(row[field.split('_')[0] + '_n']))
        yield label, number


def chart(case_id, case, language):
    en = language == 'en'
    options, panels = [], []
    for j, (field, labels, headings, maximum, digits) in enumerate(case['charts']):
        label, heading = select(labels, language), select(headings, language)
        uid = case_id + '-' + field
        options.append(f'<button type="button" aria-pressed="{str(j == 0).lower()}" aria-controls="{uid}">{esc(label)}</button>')
        rows = ''
        for i,(name, number) in enumerate(series(case_id, field, language)):
            if not 0 <= number <= maximum:
                raise ValueError(f'{uid} scale does not cover {number}')
            display = f'{number:.{digits}f}'
            rows += f'''<div class="result-row"><dt>{esc(name)}</dt><dd>
<span class="result-track" aria-hidden="true"><i style="--amount:{100*number/maximum:.5f}%;--delay:{i*85}ms"></i></span>
<b>{display}</b></dd></div>'''
        panels.append(f'''<div id="{uid}" class="plot-panel">
<p>{esc(heading)}</p><dl>{rows}</dl><div class="plot-range" aria-hidden="true"><span>0</span><span>{maximum:g}</span></div></div>''')
    title = 'Compare metrics' if en else '切换指标'
    replay = 'Replay chart' if en else '重播图表'
    return f'''<figure class="result-plot" aria-label="{esc(select(case['label'],language))}">
<div class="plot-controls" hidden><div role="group" aria-label="{title}">{''.join(options)}</div>
<button type="button" class="plot-replay" title="{replay}" aria-label="{replay}">{icon('reset')}</button></div>
<div class="plot-values" aria-live="polite" aria-atomic="true">{''.join(panels)}</div>
</figure>'''


def feature(case_id, case, language, index):
    en = language == 'en'
    def field(key):
        return esc(select(case[key],language))
    note = 'Method and limitations' if en else '实验方法与局限'
    credit = 'My work' if en else '我的工作'
    evidence = 'Case notes' if en else '案例记录'
    file = 'README.md' if en else 'README.zh-CN.md'
    items = [(evidence, f'{REPO}/blob/main/work/{case_id}/{file}'), *resources(case, language)]
    links = ''.join(f'<a href="{esc(url)}">{esc(name)} {icon("out")}</a>' for name,url in items)
    return f'''<article id="{case_id}" class="case-study" aria-labelledby="{case_id}-heading">
<div class="case-copy">
<p class="case-eyebrow"><span>{index:02d}</span> {field('label')} <em>{role_label(case,language)}</em></p>
<h3 id="{case_id}-heading">{field('title')}</h3>
<p class="case-lead">{field('lead')}</p>
<p class="case-role"><strong>{credit}</strong>　{field('role')}</p>
<details class="case-method"><summary>{note}</summary><p>{field('method')}</p><p>{field('limit')}</p><p class="case-source">{field('source')}</p></details>
</div>
<div class="case-evidence">{chart(case_id,case,language)}
<p class="case-kit">{esc(case['tools'])}</p>
<nav class="case-files" aria-label="{field('label')} · {evidence}">{links}<a href="work/{case_id}/results.csv" download="{case_id}.csv">CSV {icon("download")}</a></nav>
</div></article>'''


def selection(language):
    en = language == 'en'
    heading = 'Selected work' if en else '精选项目'
    label = 'Check the calculations' if en else '查看复算脚本'
    projects = ''.join(feature(key,c,language,i) for i,(key,c) in enumerate(CASES.items(),1))
    return f'''<section class="selected-work" id="projects" aria-labelledby="project-title">
<div class="case-heading"><h2 id="project-title">{heading}</h2>
<a href="{REPO}/blob/main/work/verify.py">{label} {icon("out")}</a></div>
{projects}</section>'''


def case_index(language):
    lines = []
    for i,(key,case) in enumerate(CASES.items(),1):
        lines.append(f'''<a href="#{key}"><span>{i:02d}</span><strong>{esc(select(case['label'],language))}</strong>
<small>{esc(select(case['short'],language))}</small>{icon('arrow')}</a>''')
    title = 'Jump to project' if language == 'en' else '直达案例'
    return f'<nav class="case-index" aria-label="{title}">{"".join(lines)}</nav>'

def case_note(key, case, language):
    en = language == 'en'
    doc = 'README.md' if en else 'README.zh-CN.md'
    other = '[中文](README.zh-CN.md)' if en else '[English](README.md)'
    home = 'Portfolio' if en else '作品集'
    web = BASE + ('' if en else 'zh.html') + '#' + key
    fields = case['fields'].split()
    table = [select(case['headers'],language).split('|'), ['---']*len(fields)]
    for row in data(key):
        table.append([row[f].replace('epsilon-','ε-') for f in fields])
    results = '\n'.join('| ' + ' | '.join(line) + ' |' for line in table)
    def field(k):
        return select(case[k],language)
    def label(eng, chinese):
        return '## ' + (eng if en else chinese)
    links = ' · '.join(f'[{t}]({u})' for t,u in resources(case,language))
    chart_link = 'Explore the chart' if en else '切换图表指标'
    script = 'Check calculations' if en else '复算脚本'
    return '\n\n'.join([
        f'[{home}](../../{doc}) · {other} · [{chart_link}]({web})',
        '# ' + field('title'),
        f"**{case['course'].upper()} · {role_label(case,language)}**　{case['tools']}",
        field('lead'),label('My contribution','我的贡献'), field('role'),
        label('Method','实验设计'),field('method'),label('Results','实验结果'),results,
        field('source'),label('What the comparison can tell us','结果边界'),field('limit'),
        f'[CSV](results.csv) · [{script}](../verify.py) · {links}'
    ]) + '\n'


def notes():
    for name, case in CASES.items():
        for lang, doc in [('en','README.md'),('zh','README.zh-CN.md')]:
            yield Path('work', name, doc), case_note(name, case, lang)



def hub(language):
    en=language=='en'
    page=Page('hub','',language)
    title='AI project portfolio' if en else '人工智能作品集'
    intro=('I’m UWay. I study how AI models respond to changes in data, training and evaluation. Explore four experiments with their evaluation data, my contributions and the limits of each comparison.' if en else
           '我是 UWay。我关注数据、训练方式和评价标准怎样改变模型表现。这里精选了四个实验，可以查看我的分工、对照方法和实际测量结果。')
    uni='City University of Hong Kong' if en else '香港城市大学'
    alternate='<link rel="alternate" hreflang="en" href="index.html"><link rel="alternate" hreflang="zh" href="zh.html">'
    assets='<link rel="stylesheet" href="assets/portfolio.css"><script defer src="assets/portfolio.js"></script>'
    head=page.start(title+' · CityUHK MScAI · UWay',intro,extra=alternate+assets)
    name='Course library' if en else '五门课的学习资料'
    browse='Browse courses' if en else '查找课程资料'
    evidence='View projects' if en else '查看项目'
    source='Repository' if en else '课程仓库'
    enter='Course notes' if en else '进入课程'
    rows=''
    for key,c in COURSES.items():
        base=ORIGIN+c['slug']+'/'
        repo=GIT+c['slug']
        plot=work=tour=''
        if c.get('feature'):
            path=c.get('original') or c['target']
            target=repo+path[1:] if path.startswith('@') else path if path.startswith('https://') else base+path
            label=c['kindEn' if en else 'kind']
            nameplate=esc(c['featureEn' if en else 'feature'])
            if c.get('story'):
                detail='Interactive walkthrough in Chinese' if en else '分步图解'
                tour=f'<a class="portfolio-tour" href="{base}visual/index.html" aria-label="{detail} · {nameplate}">{icon("play")} {"Walkthrough" if en else "分步图解"}</a>'
                plot=f'<a class="portfolio-plot" href="{base}visual/index.html" tabindex="-1" aria-label="{detail} · {nameplate}">{figure(key,c,language=language)}</a>'
            work=f'<div class="portfolio-work"><span class="kicker">{label}</span><h4><a href="{target}">{nameplate} {icon("out")}</a></h4><p>{c[language+"Caption"]}</p></div>'
        rows+=f'''<article id="{key}" class="portfolio-row">
<div class="portfolio-title"><div class="kicker">{key.upper()}</div><h3><a href="{base}">{c[language]}</a></h3><p>{c[language+'Topics']}</p>{tour}</div>
{plot}
{work}
<div class="portfolio-actions"><a class="secondary" href="{base}" data-open="{key}">{enter} {icon('arrow')}</a><a href="{repo}">{source} {icon('out')}</a></div></article>'''
    return head+f'''<main class="wrap portfolio" tabindex="-1" id="site-main">
<section class="overview-intro"><div><p class="kicker">{uni}　/　MScAI</p><h1>{title}</h1>
<p class="case-bio">{intro}</p>
<div class="case-jump"><a href="#projects">{evidence} {icon("down")}</a>
<a href="#courses">{browse} {icon("down")}</a></div></div>{case_index(language)}</section>
{selection(language)}
<section id="courses"><div class="section-head"><h2>{name}</h2><div class="jump">{''.join(f'<a href="#{k}">{v["shortEn" if en else "short"]}</a>' for k,v in COURSES.items())}</div></div>
{rows}</section></main>'''+page.end()
