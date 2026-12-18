# 维护 CityUHK MScAI 学习平台

总览与各门课程保留独立的 Git 历史与构建方式。Pages 目录与各自的仓库名一致。课程仓库带有生成所需的本地副本。打开网页或单独构建一门课时，无需从其他仓库加载模板、脚本和课程原文。

## 找到需要修改的位置

|工作|优先修改|如何核对|
|---|---|---|
|更改站点名称、讲次顺序、资料路径或代表作|[catalog.json](catalog.json)|核对真实发布路径、大小写、锚点、归属与来源，再同步所有站点|
|调整双层导航、页面语言、抽屉或页脚|[shared/ui.py](shared/ui.py)|中英文总览、手机课程菜单、深层子章节和英文复习站|
|调整作品集、个人分工或实验图表|[portfolio.py](portfolio.py)、[汇总数据](../work/)、[样式](../assets/portfolio.css)、[交互](../assets/portfolio.js)|核对原实验的样本、指标口径、署名和精度。运行复算脚本，重新同步双语案例|
|调整课程首页、阅读区或作业导读|[shared/render.py](shared/render.py)|保留原文、标题与锚点。讲次、作业与资源各自有模板|
|调整资料筛选与预览|[shared/resources.py](shared/resources.py)|只提取该页已有的本地文件链接|
|调整排版、深浅色、断点与焦点|[shared/study.css](shared/study.css)、[shared/theme.js](shared/theme.js)|窄屏、长表格、MathML、键盘和打印|
|调整检索或续读|[shared/study.js](shared/study.js)|同课程路径别名、旧存储键、禁用存储和跨课跳转|
|调整分步算例|[shared/figures.py](shared/figures.py)、[shared/visual.py](shared/visual.py)、[shared/visual.js](shared/visual.js)|核对作品原文与数据。测试触摸、重播、键盘、减弱动态和无脚本阅读|
|调整离线复习站的外层|[exam.py](exam.py)、[shared/exam.css](shared/exam.css)|内嵌主题和导航，保持原 CSP、计时、练习、索引、内嵌 PDF 与草稿|
|维护构建边界|[sync.py](sync.py)、[shared/static_pages.py](shared/static_pages.py)、[validate.py](validate.py)|逐项审查生成文件，不自动扩展发布清单|

共享版本在 `shared/ui.py` 的 `VERSION`，由各页的 `data-platform` 标记。改公共行为时更新版本、执行同步并检查差异。每门课只带本课完整配置、跨课导航所需的名称与地址，以及公开的联合目录。每一站均使用本地 CSS、原生 JS 和 SVG。

## 作品集与同学查阅入口

作品集使用英文 [README](../README.md) 和[中文介绍](../README.zh-CN.md)。每份案例的 `results.csv` 只含已核实的汇总数值。`portfolio.py` 从表格生成双语说明和图表。修改案例后同步两种语言，并核对仓库首页的摘要。个人实验与团队研究分列，团队工作说明个人负责的部分。不要把私人提交、身份信息、原始样本或受限链接放入站点。图表禁用脚本时显示所有指标，开启脚本时支持切换指标、方向键和重播。

各课程面向同学，根目录 README 导向 `Lecture/`、`Tutorials/`、`Assignment/`、`Project/`、`Review/` 和 `References/`。编号使用两位数字，合讲使用 `08-09`。文件名优先使用小写英文、编号和连字符，如 `Lecture/02/lecture-02-slides.pdf`。多文件 Notebook、第三方工具包、已核准的脱敏归档和可离线运行的交付物保留依赖所需的文件名与相对路径。课件和实验更新时同时核查课程首页、分类 README、讲次自测、网站链接和各自的构建清单。

## 同步与检查

使用已有 Python 3.10 或以上环境。将总览仓库放在 `hub`，各课程放在同级的小写课程编号目录，如 `cs5486`。在这些目录的共同父目录运行以下命令。若选择其他共同父目录，给同步脚本传入 `--root`。

```sh
python3 -B hub/work/verify.py
python3 -B hub/platform/test_platform.py -v
python3 -B hub/platform/sync.py --check
python3 -B hub/platform/sync.py
python3 -B hub/platform/sync.py --check
```

`--check` 仅读取并比较预期输出，发现不同步的文件就以非零状态退出。先查看这些差异，尤其是其他人直接改过的生成文件。无参数同步只处理指定的本地仓库，不执行网络、依赖安装、Git 写入或发布。试改一个模板时可用 `--only hub cs5494`。修改全局目录或公共组件后要同步全套。

## 按站点构建

|站点|在对应仓库内执行|边界|
|---|---|---|
|总览|同步已生成 `index.html`、`zh.html` 和 `assets/`|保留英文根入口及中文路径|
|CS5486|`npm run build`，再运行 `npm run check`、`npm run test:browser`|沿用 Node 24+ 与项目锁文件。Node 调用 Python 3 渲染外层，输出 `dist/`。保留便携版和原资源检查|
|CS5489|`python3 -B scripts/build.py`，再用 `python3 -B scripts/stage_pages.py <外部空目录>`|使用现有 lxml 5 或 6。从 `content/` 重建 `docs/`，复核 `materials/paths.json`、`resource_layout.py` 和原始预览。提交生成的 `docs/`|
|CS5494|`python3 -B scripts/unify_ui.py`，再用 `python3 -B scripts/stage_site.py <外部空目录>` 及 `python3 -B scripts/check_site.py <同一目录>`|日常维护只需要公开成品。`assemble.py --course` 涉及另外保存的源教材，使用前确认资料权限和脱敏。发布材料由 `materials.json` 与 `scripts/material-digests.json` 双重校验|
|CS5495|同步后在 `Assignment/Answers/` 运行 `shasum -a 256 -c SHA256SUMS.txt`|只更新目录页摘要，不重新核准文件。工作流只增加 `visual/index.html` 的明确复制规则|
|CS6480|同步后直接检查网站根目录和 `final-review/index.html`|复习站保持单文件，不能把全课程资源内嵌进试卷或迁移答题数据|

检查时将每个站点的发布文件放在同一临时目录下各自的 Pages 项目名目录中。把 `<镜像根目录>` 替换为该临时目录的实际路径。运行 `python3 -B hub/platform/verify.py <镜像根目录>`。脚本逐项检查站内路径、锚点、CSS 地址、总览语言、检索索引和联合目录。另用浏览器检查脚本生成的结果、交互与断网文件。

## 添加讲次和子章节

1. 在课程自己的内容源增加正文和资源。保持已有页面路径，不改变旧标题的 `id`。如果只改标题，仍保留被引用过的锚点。标题次序遵循教学内容。
2. 在 `catalog.json` 对应课程的 `lessons` 中按顺序记录 `no`、`url`、`title`、`en` 和 `summary`。有公开材料时添加 `material`。`parts` 是可选的子章节列表，每项包含 `title` 和 `url`。合并讲使用原编号，例如 `08-09`。补充讲使用 `extra`。
3. 静态教材将原文保存在 `<!--study:content-->` 与 `<!--/study:content-->` 之间。除了首页，页面正文应有一个带稳定标识的 `h1`。为 `h2` 至 `h4` 添加 `id`，即可生成本页目录。导读块 `study:guide` 每次按元数据重建，应修改 `guides`，避免手改生成块。`pages` 只列正文以外需要重新排版的页面，不列原始课件、Notebook、试卷、PDF 或二进制文件。
4. 核对课内检索。CS5486、CS5489 在各自生成器内创建同源 Worker 索引和备用 `search.js`。CS5494 保留原讲次索引与别名。CS5495、CS6480 保留原索引记录，额外条目只来自 `indexPages` 指定的已公开页面。新增讲次时同时更新课程原有知识点索引。答案归档保留专用检索。总览跨课检索只涵盖公开目录与作品信息。
5. 同步、重建、运行检查，试点本讲卡片、上一讲、下一讲、搜索、刷新和继续阅读。检查地址末尾有无 `index.html`、查询串和深层片段。静态手册还应在断网时打开本地文件，检查本课跳转。

## 接入后续课程

公共模板支持从一门纯笔记课程开始。[模板测试](test_platform.py) 的 `fixture` 是可执行的最小字段示例。用临时内存中的第六、第七门课检验新导航和空栏目的省略，测试数据不会进入正式配置。

1. 使用已准备好的独立仓库与 Pages 项目名。将 `cs` 加四或五位数字作为课程键，填写 `slug`、`zh`、`en`、`short`、`shortEn`、`intro`、`zhTopics`、`enTopics`、`unit`、`refs` 和 `lessons`。全局导航顺序跟随课程配置，超过五门时桌面也使用切换菜单。课程根路径或地址更名时同步更新依赖原项目名的独立仓库设置，例如 CS5486 的 `site.config.json`。
2. 默认 `adapter` 为 `static`。为首页与每个静态正文建立带 `title` 和上述内容标记的 HTML，路径写到具体文件。用 `indexPages` 明确列出允许加入搜索的已公开讲次和其他页面。没有独立全文索引时，静态适配器可从这些页面的标题和可读正文建立索引。不同生成器可以使用本地 `scripts/study/render.py`，参照现有 Node 或 Python 调用方式接入构建。
3. 仅为实际存在的内容设置 `groups.work`、`groups.materials`、`groups.review`，每行按标题、目标、说明排列。`work`、`materials` 和 `review` 分别指定栏目入口。`workTabs` 和 `library` 分别配置作业区及资料页的快捷链接，按「标题、目标」成对填写。文件面板按页面上的公开链接生成。只有当首页的 `groups.materials` 已列明公开文件而资料页未列出时，才启用 `homeFiles` 将这份清单并入资料页。项目内链接以课程根目录为起点，`@/tree/main/…` 和 `@/blob/main/…` 代表本仓库路径。跨站链接使用 HTTPS。新增资源要单独核准发布范围，不会因配置了链接就自动复制。
4. 有真实代表作时添加 `feature`、`featureEn`、`kind`、`kindEn`、`zhCaption`、`enCaption` 和 `target`。`original` 可以指向原报告、演示或代码。分别标明个人练习、团队研究、讲解和在组内承担的部分。没有算例时省略 `story`。需要图解时先实现 SVG、逐步说明、交互选项及替代文字，再启用 `story`。
5. 新课首次加入时先检查局部同步，再全量更新导航与索引。验证该课独立访问、子目录发布以及旧课入口，检查各自的发布白名单。

## 进度、主题与离线

- 三态主题使用 `mscai:theme:v2`。同一个协议、主机和端口下共享主动选择。第一次会读取原课程的 `cs…:theme`、`cityu:编号:theme` 和 `cs6480-notes-theme`。在写入新键时保留旧键。
- 阅读记录采用 `mscai:read:v2:课程编号:规范路径`，同目录的 `index.html`、查询串和片段共用记录。按标题标识和相对偏移恢复，进度以到达过的最远位置计算。拆成子章节时先在讲内等权平均，再按讲次等权平均。这个比例衡量阅读位置，不代表知识掌握程度。
- 继续支持两门生成式手册中的 `reading:v1`、独立的 `midterm-reading:v1`，以及静态手册的 `cityu:编号:last` 和 `cs5494:progress:路径`。旧数据只有像素位置时，打开正文后才可换算。不得使用 `localStorage.clear()` 或重置答题记录。浏览器拒绝存储时仍能阅读。
- CS6480 的 `cs6480.review.2026.1` 仅由原复习站管理。CS5486 的便携教材使用自己的离线索引。浏览器可能隔离 `file:` 的存储，切换浏览器、端口或设备时不保证共享。外站作品和 GitHub 仍需网络。

## 核对与回退

每次发布前检查工作区差异、原有测试、资源摘要、内嵌试卷和受限材料。使用隔离浏览器和模拟数据，尤其在试卷、答题记录与阅读进度测试中。分仓库记录基准和交付 SHA。变更多个站点时先保证目标地址已有兼容内容。

若需要撤销已发布的改版，在对应仓库核对 `git log --oneline` 后按从新到旧使用 `git revert <提交SHA>`，重跑构建与回归，保留原来的总览地址修复。若只在本地试用且原主分支仍在，可在工作区干净时切换回原分支。不要重写共享历史。
