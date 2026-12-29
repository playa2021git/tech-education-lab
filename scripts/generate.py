"""Generate the static portal from its JSON catalogue. Python 3, standard library only."""
import argparse
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://playa2021git.github.io/tech-education-lab/'
TITLE = 'TECH EDUCATION LAB'
SUBTITLE = '中学校技術科 教材開発・授業実践ポータル'
NAV = [('ホーム', '#home'), ('代表教材', '#featured'), ('教材ライブラリ', '#library'),
       ('授業実践', '#practices'), ('開発について', '#about')]
CATEGORIES = {'材料と加工の技術':'materials', 'エネルギー変換の技術':'energy',
              '情報の技術':'information', '生物育成の技術':'biology'}


def read(name):
    return json.loads((ROOT / 'data' / f'{name}.json').read_text())


PROJECTS = sorted(read('projects'), key=lambda p: p['displayOrder'])
BY_ID = {p['id']: p for p in PROJECTS}
FEATURED = sorted((p for p in PROJECTS if p['featured']), key=lambda p: p['featuredOrder'])
PROFILE = read('profile')
PRACTICES = read('practices')
RESOURCES = read('resources')
E = escape


def external(url, label, css=''):
    return f'<a class="{css}" href="{E(url)}" target="_blank" rel="noopener noreferrer">{E(label)} <span aria-hidden="true">↗</span></a>'


def project_link(project_id, prefix=''):
    return f'{prefix}projects/{project_id}/index.html'


def layout(title, description, path, body, prefix='', image='assets/branding/share.png', noindex=False):
    nav = ''.join(f'<a href="{prefix}index.html{anchor}">{label}</a>' for label, anchor in NAV)
    gh = external(PROFILE['github'], 'GitHub', 'github-link')
    policy = f'{prefix}usage.html'
    report = external('https://github.com/playa2021git/tech-education-lab/issues', '不具合報告')
    canonical = BASE + path
    return f'''<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{E(description)}">
{('<meta name="robots" content="noindex">' if noindex else '')}
<title>{E(title)}</title>
<link rel="canonical" href="{canonical}">
<link rel="icon" href="{prefix}assets/branding/mark.svg" type="image/svg+xml">
<meta property="og:type" content="website">
<meta property="og:locale" content="ja_JP">
<meta property="og:site_name" content="{TITLE}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{BASE + image}">
<meta name="twitter:card" content="summary_large_image">
<script src="{prefix}js/theme.js"></script>
<link rel="stylesheet" href="{prefix}css/site.css">
<script type="module" src="{prefix}js/app.js"></script>
</head>
<body id="home">
<a class="skip" href="#main">本文へ移動</a>
<header class="site-header">
<div class="shell header-inner">
<a class="brand" href="{prefix}index.html"><img src="{prefix}assets/branding/mark.svg" alt="" width="36" height="36"><span>TECH EDUCATION<span class="brand-lab"> LAB</span></span></a>
<nav id="main-nav" aria-label="メインナビゲーション">{nav}{external(PROFILE["github"], "GitHub", "mobile-github")}</nav>
<div class="header-actions">{gh}<button class="icon-button" type="button" id="theme" aria-label="配色を切り替える">◐</button><button class="icon-button menu-toggle" type="button" aria-controls="main-nav" aria-expanded="false"><span aria-hidden="true">☰</span><span class="visually-hidden">メニュー</span></button></div>
</div>
</header>
<main id="main">{body}</main>
<footer class="site-footer"><div class="shell footer-inner">
<div><a class="brand" href="{prefix}index.html"><img src="{prefix}assets/branding/mark.svg" alt="" width="36" height="36">{TITLE}</a><p>{SUBTITLE}</p></div>
<nav aria-label="フッター">{gh}<a href="{policy}">教材の利用について</a><a href="{policy}#license">ライセンス</a><a href="{policy}#privacy">プライバシーポリシー</a>{report}</nav>
<p class="copyright">© {E(PROFILE['englishName'])} <a href="#home">ページ上部へ ↑</a></p>
</div></footer>
</body></html>
'''


def preview(p, prefix='', eager=False, full=False):
    if p['screenshot']:
        shot = p['screenshot']
        thumb = shot.get('thumbnail') if not full else None
        file = thumb or shot['file']
        width, height = (768, 432) if thumb else (shot['width'], shot['height'])
        return f'<img src="{prefix}{E(file)}" alt="{E(shot["alt"])}" width="{width}" height="{height}" {"fetchpriority=high" if eager else "loading=lazy"} decoding="async">'
    return f'<div class="placeholder {CATEGORIES[p["category"]]}"><img src="{prefix}assets/branding/mark.svg" alt="" width="38" height="38"><strong>{E(p["title"])}</strong><small>画面画像未掲載</small></div>'


def demo(p):
    if p['demoStatus'] in ('verified','published'):
        return external(p['demoUrl'], '教材を使う', 'button primary')
    return '<span class="availability"><i></i>公開未確認</span>'


def category(p):
    return f'<span class="category {CATEGORIES[p["category"]]}">{E(p["category"])}</span>'


def tags(p):
    return '<ul class="tags">' + ''.join(f'<li>{E(t)}</li>' for t in p['tags']) + '</ul>'


def card(p, featured=False):
    url = project_link(p['id'])
    style = 'feature-card' if featured else 'library-card'
    search = ' '.join([p['title'], p['subtitle'], p['description'], p['category'], *p['tags']])
    data = '' if featured else f' data-search="{E(search)}" data-category="{E(p["category"])}" data-tags="{E(json.dumps(p["tags"], ensure_ascii=False))}"'
    status = f'<span class="status">{E(p["status"])}</span>' if p['status'] else ''
    media_label = f' aria-label="{E(p["title"])}の詳細"' if p["screenshot"] else ""
    samples = f'<a class="detail-link" href="{url}#samples">サンプル{len(p["samples"])}作品</a>' if p.get('samples') else ''
    return f'''<article class="{style}"{data}>
<a class="card-media" href="{url}"{media_label}>{preview(p)}</a>
<div class="card-body"><div class="card-meta">{category(p)}{status}</div><h3><a href="{url}">{E(p['title'])}</a></h3>
<p>{E(p['description'])}</p>{tags(p)}
<div class="card-actions">{demo(p)}<a class="detail-link" href="{url}">詳しく見る <span aria-hidden="true">→</span></a>{samples}{external(p['repositoryUrl'], 'GitHub')}</div></div>
</article>'''


def related(ids, prefix=''):
    return '<ul class="related">' + ''.join(f'<li><a href="{project_link(id, prefix)}">{E(BY_ID[id]["title"])} <span aria-hidden="true">→</span></a></li>' for id in ids) + '</ul>'


def resources(rows):
    return '<ul class="resource-list">' + ''.join(f'<li>{external(r["repositoryUrl"], r["title"])}<p>{E(r["description"])}</p></li>' for r in rows) + '</ul>'


def heading(en, ja, id, description=''):
    return f'<div class="section-heading"><div><p class="kicker">{en}</p><h2 id="{id}">{ja}</h2></div>' + (f'<p>{description}</p>' if description else '') + '</div>'


def skill_page():
    cards = []
    for i, row in enumerate(read('skills'), 1):
        key = row['id']
        text = (ROOT / 'skills' / (key + '.txt')).read_text()
        launch = external(row['shareUrl'], 'Geminiでスキルを開く', 'button primary') if row['shareUrl'] else ''
        copy_label = '入門用の指示文をコピー' if key == 'code' else '指示文をコピー'
        extra = external('https://github.com/playa2021git/block2script-v3/tree/main/docs/gem-knowledge', 'V3の命令辞書を見る') if key == 'code' else ''
        cards.append(f'''<article id="{key}" class="skill-card">
<p class="kicker">0{i} / {len(text):,} 文字</p><h2>{E(row['title'])}</h2>
<p>{E(row['description'])}</p><blockquote>{E(row['example'])}</blockquote>
<div class="hero-actions">{launch}<button type="button" class="button primary" data-skill-copy hidden>{copy_label}</button><a href="{key}.txt" download class="button secondary">保存 .txt ↓</a></div>
<p role="status"></p><details><summary>指示文の全文を読む</summary><pre tabindex="0"><code>{E(text)}</code></pre></details>
{extra}</article>''')
    links = ''.join(f'<a href="#{r["id"]}">{label}</a>' for r,label in zip(read('skills'),['構想','構想図','コード','解説図']))
    return layout('再発明のAIスキル | '+TITLE, '発想からプログラム解説まで、コピーして使える公開用の指示文。', 'skills/', f'''
<div class="shell detail-page">
<p class="kicker">RE:INVENT / AI SKILLS</p><h1>再発明を支える、4つのAIスキル。</h1>
<p class="lead">コードメーカーV3は「Geminiでスキルを開く」から利用できます。指示文をコピーして使う場合は、チャットに貼り付けてから相談内容を続けてください。</p>
<p>このページで配布するTXTは添付なしで試せます。入力欄の上限や画像生成の可否は利用環境で確認してください。個人情報や未公開資料は入力しないでください。</p>
<div class="skill-nav">{links}</div>
<div class="skill-grid">{''.join(cards)}</div>
<section class="detail-section"><h2>生成したコードを試す</h2>
<p>コピー・保存できるコードメーカーの指示文は入門版です。例にない命令は、V3のブロックから得たScriptや命令辞書の該当箇所を相談文に加えます。生成したコードは仮想基板で検証し、実機の配線・電源・停止条件を確認してください。</p>
<a class="button primary" href="../projects/block2script/index.html#hardware">V3のサンプルを見る →</a></section></div><script defer src="skills.js"></script>''', '../')


def v3_panel(prefix=''):
    links = [('reinvent-manual/?via=lab#workbench','作品例を動かす'),('reinvent-device-guide/?via=lab#combine','部品を組み合わせる'),('block2script-prompt-builder/?via=lab','指示文を作る'),('block2script-v3/','V3で試す')]
    actions = ''.join(external('https://playa2021git.github.io/'+path, label) for path,label in links)
    return f'''<section class="lab-path"><div><p class="kicker">RE:INVENT / BLOCK2SCRIPT V3</p><h2>アイデアを、動く試作に。</h2>
<p>重さで月を灯す。傾きで、離れたライトを調節する。<br>ブラウザの模型から、実機を使った検証まで。</p>
<div class="path-links">{actions}</div><a href="{prefix}skills/index.html" class="button primary">公開用AIスキルを使う →</a></div>
<div class="lab-art" aria-hidden="true"><span></span><img src="{prefix}assets/branding/lab-board.svg" width="720" height="530" alt=""></div></section>'''


def hardware():
    examples = [('music','ハートと音階','緑の旗でド・ミ・ソとメロディを再生。実機では音量を下げてから試します。'),
                ('scale','重さと風袋引き','Mini Scalesを接続して重さを表示。空の容器を載せてAでゼロ合わせ。'),
                ('radio','無線で42を送る','仮想基板2台で、Aを押して相手の数値とハートを確認。実機は同じグループに設定します。')]
    cards = ''.join(f'<article class="sample-card"><h3>{title}</h3><p>{text}</p>{external(BY_ID["block2script"]["demoUrl"]+"examples/"+key+".sb3","作品を保存 .sb3","button secondary")}</article>' for key,title,text in examples)
    return f'''<section class="detail-section" id="hardware"><h2>V3で試す、3つの基板サンプル</h2><p>作品を保存し、V3の「ファイル」から読み込みます。まずは仮想基板で緑の旗を押してください。</p><div class="hardware-grid">{cards}</div>
<div class="hero-actions">{external('https://playa2021git.github.io/reinvent-manual/?via=lab#usb','USB接続と共通HEXの準備','button secondary')}<a href="../../skills/index.html#code" class="button primary">コードメーカーV3を使う →</a></div></section>'''


def home():
    tiles = ''.join(f'<figure class="tile tile-{i}">{preview(p, eager=i == 0)}<figcaption>{E(p["title"])}</figcaption></figure>'
                    for i, p in enumerate(FEATURED[:3]))
    active_categories = [k for k in CATEGORIES if any(p['category'] == k for p in PROJECTS)]
    categories = ''.join(f'<button type="button" data-category-filter="{E(k)}" aria-pressed="{str(not k).lower()}">{E(k or "すべて")}</button>' for k in ['', *active_categories])
    all_tags = sorted({t for p in PROJECTS for t in p['tags']})
    tag_options = ''.join(f'<option value="{E(t)}">{E(t)}</option>' for t in all_tags)
    practice_cards = ''
    for i, p in enumerate(PRACTICES, 1):
        steps = ''.join(f'<li>{E(step)}</li>' for step in p['steps'])
        practice_cards += f'''<article class="practice"><div><p class="kicker">授業構想 {i:02} / {E(p['theme'])}</p><h3>{E(p['title'])}</h3><p>{E(p['text'])}</p></div><ol class="steps">{steps}</ol>{related(p['related'])}</article>'''
    values = ''.join(f'<li><h3>{E(name)}</h3><p>{E(text)}</p></li>' for name, text in PROFILE['values'])
    intro = '中学校技術科の授業から生まれたデジタル教材と授業実践を公開しています。生成AI、プログラミング、3DCAD、シミュレーション、デジタルファブリケーションを通して、生徒が技術を理解し、自ら課題を解決する学びを探究しています。'
    return layout(f'{SUBTITLE} | {TITLE}', intro, '', f'''
<section class="hero"><div class="shell hero-grid">
<div class="hero-copy"><p class="kicker"><span class="signal"></span>{SUBTITLE}</p>
<h1>技術教育の、<br><em>その先へ。</em></h1>
<p class="lead">テクノロジーを学ぶ授業から、<br class="wide">テクノロジーで未来をつくる授業へ。</p>
<p class="intro">{intro}</p>
<div class="hero-actions"><a class="button primary" href="#library">教材を探す <span aria-hidden="true">→</span></a><a class="button secondary" href="#featured">代表教材を見る</a><a class="button secondary" href="skills/index.html">AIスキルを使う</a></div>
<p class="byline">{E(PROFILE['name'])}<span> / {E(PROFILE['role'])}</span></p>
</div><div class="mosaic" aria-label="代表教材の画面">{tiles}</div>
</div></section>
<div class="index-strip"><div class="shell strip-inner"><span>学習領域</span>{''.join(f'<a href="#library" data-quick-filter="{E(k)}"><i class="{CATEGORIES[k]}"></i>{E(k)} <span aria-hidden="true">↗</span></a>' for k in active_categories)}</div></div>
<div class="shell">{v3_panel()}</div>
<section id="featured" class="section shell">{heading('FEATURED PROJECTS','代表教材','featured-title','設計、プログラミング、シミュレーション。<br>技術科の授業で深めたい学びから生まれた教材です。')}
<div class="feature-grid">{''.join(card(p, True) for p in FEATURED)}</div></section>
<section id="library" class="section library"><div class="shell">{heading('RESOURCE LIBRARY','教材ライブラリ','library-title')}
<div class="filters" hidden><div class="search-row"><label class="search-box"><span class="visually-hidden">教材を検索</span><span aria-hidden="true">⌕</span><input id="query" type="search" placeholder="教材名、キーワードで検索（例：歯車、AI）"></label>
<label class="tag-select">タグ <select id="tag"><option value="">すべて</option>{tag_options}</select></label></div>
<div class="filter-buttons" role="group" aria-label="学習領域">{categories}</div></div>
<div class="results-bar"><p id="result-count" role="status" aria-live="polite">{len(PROJECTS)}件の教材</p><button type="button" id="reset" class="text-button" hidden>条件をリセット</button></div>
<p id="empty-results" class="empty" hidden>条件に一致する教材が見つかりません。別のキーワードや学習領域でお試しください。</p>
<div class="library-grid">{''.join(card(p) for p in PROJECTS)}</div>
<details class="technical"><summary>関連教材・技術資料</summary>{resources(RESOURCES)}</details>
</div></section>
<section id="practices" class="section shell">{heading('CLASSROOM APPLICATIONS','授業実践','practices-title','教材を組み合わせた授業構想と活用の流れ。')}{practice_cards}</section>
<section id="about" class="section about"><div class="shell">{heading('ABOUT THE DEVELOPER','開発について','about-title')}
<div class="about-grid"><div class="profile"><p class="kicker">{E(PROFILE['role'])}</p><h3>{E(PROFILE['name'])}</h3><p class="english-name">{E(PROFILE['englishName'])}</p><p>{E(PROFILE['bio'])}</p>{external(PROFILE['github'],'GitHub','button secondary')}<p class="site-note">個人が運営する教材開発ポータルです。所属校・教育委員会の公式サイトではありません。</p></div>
<div><h3 class="values-title">教材開発で重視する5つの視点</h3><ol class="values">{values}</ol></div></div></div></section>''')


def listing(title, values):
    return f'<section class="detail-section"><h2>{title}</h2><ul>' + ''.join(f'<li>{E(v)}</li>' for v in values) + '</ul></section>'


def sample_downloads(p):
    samples = p.get('samples', [])
    if not samples:
        return ''
    cards = []
    folder = ROOT / 'projects' / p['id'] / 'samples'
    for sample in samples:
        name = E(sample['file'])
        title = E(sample['title'])
        source = E((folder / f'{sample["file"]}.txt').read_text(encoding='utf-8'))
        cards.append(f'''<article class="sample-card">
<h3>{title}</h3><p>{E(sample['description'])}</p>
<p class="sample-extension">編集用コードの拡張機能「{E(sample['extension'])}」</p>
<div class="sample-actions">
<a class="button primary" href="samples/{name}.sb3" download aria-label="{title}の完成品（.sb3）">完成品 .sb3 <span aria-hidden="true">↓</span></a>
</div>
<details class="sample-code">
<summary>コードを表示</summary>
<div class="sample-actions">
<button class="button secondary" type="button" data-copy-sample hidden>コードをコピー</button>
<a class="button secondary" href="samples/{name}.txt" download>テキストを保存 .txt <span aria-hidden="true">↓</span></a>
</div>
<p class="sample-copy-status" role="status"></p>
<pre tabindex="0" aria-label="{title}のコード全文"><code>{source}</code></pre>
</details>
</article>''')
    return f'''<section id="samples" class="detail-section samples" aria-labelledby="samples-title">
<h2 id="samples-title">すぐ試せるサンプル{len(samples)}作品</h2>
<p>完成品（.sb3）を保存し、Block2Scriptの「ファイル」→「コンピューターから読み込む」で開き、緑の旗を押します。キー操作の前にステージを一度クリックします。</p>
<p>コードを試すときは、「コードを表示」→「コードをコピー」を押します。Block2Scriptで新しい作品を開き、指定の拡張機能を追加してBlock2Botを選びます。右のScript欄に貼り付け、「検証」→「Scratchへ反映」を押します。</p>
<div class="sample-actions">
{external(p['demoUrl'], 'Block2Script V3を開く', 'button secondary')}
<a class="button secondary" href="samples/{E(p['samplesArchive'])}" download>{len(samples)}作品をまとめて保存（ZIP） <span aria-hidden="true">↓</span></a>
</div>
<div class="sample-grid">{''.join(cards)}</div>
</section>
'''


def detail(p):
    prefix = '../../'
    shot = p['screenshot']
    media = preview(p, prefix, True, full=True)
    if shot:
        media = f'<a class="zoom" href="{prefix}{E(shot["file"])}" data-zoom>{media}<span>拡大表示 ↗</span></a>'
    refs = ''.join(f'<li>{external(ref, "README・教材情報")}</li>' for ref in p['sourceReferences'])
    credits = ''.join(f'<li>{external(c["url"], c["label"])}</li>' for c in p['credits'])
    extras = [r for r in RESOURCES if p['id'] in r['projects']]
    technical = f'<details class="technical"><summary>関連技術資料</summary>{resources(extras)}</details>' if extras else ''
    return layout(p['title'] + ' | ' + TITLE, p['description'], f'projects/{p["id"]}/', f'''
<div class="shell detail-page">
<nav class="breadcrumbs" aria-label="パンくずリスト"><a href="../../index.html#library">教材ライブラリ</a><span aria-hidden="true">/</span><span aria-current="page">{E(p['title'])}</span></nav>
<div class="detail-intro"><p class="kicker">{E(p['subtitle'])}</p><div>{category(p)}</div><h1>{E(p['title'])}</h1><p class="lead">{E(p['description'])}</p>
{tags(p)}<div class="hero-actions">{demo(p)}{external(p['repositoryUrl'], 'GitHubでソースを見る', 'button secondary')}</div></div>
{hardware() if p['id']=='block2script' else v3_panel(prefix) if p['id'] in ('reinvent-lab','prompt-maker') else ''}{sample_downloads(p)}<figure class="detail-media">{media}<figcaption>{E(p['screenshotSource']['caption']) if shot else '教材画面の画像は未掲載です。'}</figcaption></figure>
<div class="detail-grid"><div>
<section class="detail-section"><h2>教材の設計意図</h2><p>{E(p['background'])}</p></section>
{listing('学習目標', p['learningObjectives'])}
{listing('主な機能', p['features'])}
{listing('授業での活用提案', p['lessonIdeas'])}
<section class="detail-section"><h2>関連教材</h2>{related(p['relatedProjects'], prefix)}{technical}</section>
</div><aside class="detail-aside"><h2>利用ガイド</h2><dl><dt>対象と学習分野</dt><dd>{E(p['grade'])}<br>{E(p['category'])}</dd><dt>必要な端末や機材</dt><dd>{E(p['requirements'])}</dd><dt>利用上の注意</dt><dd>{E(p['limitations'])}</dd><dt>開発・公開状況</dt><dd>{E(p['status'] or '開発状況の明示なし')}<br>{'公開動作確認済み' if p['demoStatus']=='verified' else 'Pages配信・ローカル動作確認済み' if p['demoStatus']=='published' else '公開未確認'}<br>資料確認日：<time>{E(p['lastVerified'])}</time></dd><dt>ライセンス</dt><dd>{E(p['license'])}</dd></dl>
<h3>出典・クレジット</h3><ul>{refs}{credits}</ul></aside></div>
</div>''', prefix, shot['file'] if shot else 'assets/branding/share.png')


def generate():
    pages = {'index.html': (ROOT / 'templates' / 'home.html').read_text(encoding='utf-8'), 'skills/index.html': skill_page()}
    pages.update({project_link(p['id']): detail(p) for p in PROJECTS})
    pages['usage.html'] = layout('教材の利用について | ' + TITLE, '利用条件、ライセンス、プライバシーについて', 'usage.html', '''
<div class="shell policy detail-page"><p class="kicker">USAGE & PRIVACY</p><h1>教材の利用について</h1>
<p>授業での活用前に、各教材の対象、必要機材、利用条件をご確認ください。教材ごとの注意点と出典は詳細ページに記載しています。</p>
<section id="license" class="detail-section"><h2>ライセンス</h2>
<p>ポータルのソースコードはMIT Licenseです。独自の紹介文は、著作者が公開前に確認した上で、第三者の権利を含まない範囲でCC BY 4.0とする方針です。</p>
<p>教材本体、教材画面、データ、商標、第三者素材には各権利者の条件が適用されます。出典と利用条件は教材詳細ページと公開リポジトリのクレジットをご確認ください。</p></section>
<section id="privacy" class="detail-section"><h2>プライバシーポリシー</h2>
<p>このポータルには広告、アクセス解析、トラッキング、ログイン、個人情報収集フォームを設置していません。テーマ設定のみ端末のブラウザに保存します。配信基盤や外部教材の通信・利用条件はサービスごとに異なります。外部教材でカメラやマイクを使用する場合は、各教材の案内をご確認ください。</p></section></div>''')
    # GitHub Pages can serve this file for unknown nested paths.
    not_found = layout('ページが見つかりません | ' + TITLE, 'ページが見つかりません', '404.html',
                       '<div class="shell detail-page"><h1>ページが見つかりません</h1><p><a class="button primary" href="index.html">ホームへ戻る</a></p></div>', noindex=True)
    pages['404.html'] = not_found.replace('<head>', f'<head>\n<base href="{BASE}">', 1)
    urls = ['', 'usage.html', 'skills/', *(f'projects/{p["id"]}/' for p in PROJECTS)]
    entries = ''.join(f'  <url><loc>{BASE + path}</loc></url>\n' for path in urls)
    pages['sitemap.xml'] = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + entries + '</urlset>\n'
    pages['robots.txt'] = f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n'
    return pages


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true', help='verify generated files are current')
    args = parser.parse_args()
    stale = []
    for name, content in generate().items():
        output = ROOT / name
        if args.check:
            if not output.exists() or output.read_text() != content:
                stale.append(name)
        else:
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(content)
    if stale:
        raise SystemExit('Regenerate: ' + ', '.join(stale))


if __name__ == '__main__':
    main()
