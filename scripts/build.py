"""Generate the dependency-free public site from approved academic data."""
from pathlib import Path
from html import escape as e
import json

ROOT = Path(__file__).resolve().parents[1]
D = json.loads((ROOT / 'data/academic.json').read_text(encoding='utf-8'))
NAV = [('index.html','Home'),('about.html','About'),('research.html','Research'),('publications.html','Publications'),('projects.html','Projects'),('blog.html','Writing'),('cv.html','CV'),('contact.html','Contact')]

def link(url, label, cls=''):
    return f'<a href="{e(url, quote=True)}" class="{cls}">{e(label)}</a>'

def profiles():
    return '<div class="profile-links">' + ''.join(link(v,k) for k,v in D['links'].items()) + '</div>'

def education():
    return '<ol class="timeline">' + ''.join(f'<li><p class="meta">{e(x["dates"])}</p><h3>{e(x["degree"])}</h3><p>{e(x["institution"])}</p><p class="muted">{e(x["detail"])}</p></li>' for x in D['education']) + '</ol>'

def affiliations():
    return '<div class="two-col">' + ''.join(f'<section><p class="eyebrow">{e(x["relationship"])}</p><h3>{e(x["name"])}</h3><p>{e(x["description"])}</p>{link(x["url"],"Official faculty profile")}</section>' for x in D['affiliations']) + '</div>'

def experience():
    return ''.join(f'<h3>{e(x["role"])} · {e(x["organization"])}</h3><p>{e(x["dates"])}</p>' + (f'<p class="muted">{e(x["detail"])}</p>' if x.get("detail") else '') for x in D['experience'])

def skills():
    return '<section><h2>Technical skills</h2><dl>' + ''.join(f'<dt>{e(x["label"])}</dt><dd>{e(x["text"])}</dd>' for x in D['skills']) + '</dl></section>'

def service():
    if not D.get('service'):
        return ''
    return '<section><h2>Academic service</h2>' + ''.join(f'<article><h3>{e(x["role"])} · {e(x["organization"])}</h3><p>{e(x["dates"])}</p>' + (f'<p class="muted">{e(x["detail"])}</p>' if x.get("detail") else '') + '</article>' for x in D['service']) + '</section>'


def selected_project():
    x = D['selected_project']
    return f'<section><h2>Selected project</h2><h3>{e(x["title"])}</h3><p>{e(x["text"])}</p></section>'

def project(x, full=False):
    url = 'https://github.com/hammadhaideer/' + x['id']
    body = f'<p>{e(x["problem"])}</p>'
    if full:
        body += '<dl>' + ''.join(f'<dt>{a}</dt><dd>{e(x[b])}</dd>' for a,b in [('My contribution','contribution'),('Methods & tools','methods'),('Datasets','benchmarks'),('Evidence & limits','evidence')]) + '</dl>'
    else:
        body += f'<p class="muted">{e(x["contribution"])}</p>'
    heading = 'h2' if full else 'h3'
    return f'<article class="project" id="{e(x["id"])}"><p class="eyebrow">{e(x["type"])}</p><{heading}>{e(x["title"])}</{heading}>{body}{link(url,"Code & documentation", "text-link")}</article>'

def theme(x):
    refs=' '.join(link('projects.html#'+v, next(p['title'] for p in D['projects'] if p['id']==v)) for v in x['projects'])
    return f'<section class="theme" id="{x["id"]}"><h2>{e(x["title"])}</h2><p>{e(x["text"])}</p><div class="related">{refs}</div></section>'

def writing():
    return ''.join(f'<article class="writing"><p class="meta">{e(x["date"])}</p><h2>{link(x["url"],x["title"])}</h2><p>{e(x["text"])}</p></article>' for x in D['writing'])

def cv():
    x=D['cv']
    pdf=''
    if x['approved'] and x['path']:
        target=ROOT / x['path']
        if not target.is_file() or target.suffix.lower()!='.pdf':
            raise ValueError('Approved CV must reference an existing PDF')
        pdf=f'<p><a class="button" href="{e(x["path"])}" download>Download academic CV (PDF)</a></p>'
    else:
        pdf='<p class="note">This page is the current public version of my academic CV. A downloadable PDF will be added after final review.</p>'
    return pdf + '<section><h2>Education</h2>'+education()+'</section><section><h2>Research affiliation</h2>'+affiliations()+'</section><section><h2>Experience</h2>'+experience()+'</section>'+service()+'<section><h2>Research areas</h2><p>Computer vision; visual and time-series anomaly detection; test-time adaptation; parameter-efficient fine-tuning; reliable foundation-model adaptation; multimodal learning; reproducible evaluation; low-resource multilingual NLP, including Punjabi cross-script retrieval and grammatical error correction.</p></section>' + selected_project() + skills()

pages={
'index.html':('Reliable machine learning & computer vision', f'''<section class="hero"><div class="hero-copy"><p class="eyebrow">{e(D['role'])} · Xinjiang University</p><h1>{e(D["name"])}</h1><p class="hero-field">Reliable machine learning<br>and computer vision</p><p class="intro">{e(D['intro'])}</p><p class="muted">I am also developing research interests in autonomous aerial robotics and reliable onboard perception.</p><div class="actions">{link('mailto:'+D['email'],'Email me','button')}{link('cv.html','Academic CV','button secondary')}</div>{profiles()}</div><figure class="portrait"><img src="https://avatars.githubusercontent.com/u/134192713?v=4" data-fallback="assets/portrait.webp" width="480" height="480" alt="Hammad Ali Haider" referrerpolicy="no-referrer" fetchpriority="high"><figcaption><strong>Hammad Ali Haider</strong><br>School of Computer Science and Technology<br>Xinjiang University · Ürümqi, China</figcaption></figure></section><section class="section-heading"><p class="eyebrow">Research focus</p><h2>Reliable decisions when conditions change</h2><p>Anomaly detection connects my work across images, streaming observations and pretrained models.</p></section><div class="focus-grid">{''.join(f'<section><h3>{link("research.html#"+x["id"],x["title"])}</h3><p>{e(x["text"])}</p></section>' for x in D['research'][:3])}</div><section class="selected"><div class="section-title"><div><p class="eyebrow">Public software</p><h2>Selected research projects</h2></div>{link('projects.html','All projects')}</div><div class="project-grid">{''.join(project(x) for x in D['projects'][:3])}</div></section><aside class="opportunity"><h2>Research opportunities</h2><p>I welcome discussions about research internships and future PhD opportunities in reliable machine learning, computer vision and related areas. I am also seeking practical training in aerial robotics.</p>{link('mailto:'+D['email'],D['email'])}</aside>'''),
'about.html':('About', '<p class="lead">I am an MSc researcher in Computer Science and Technology at Xinjiang University. My work focuses on anomaly detection, adaptation and reproducible evaluation.</p><section><h2>Education</h2>'+education()+'</section><section><h2>Academic affiliation & collaboration</h2>'+affiliations()+'</section><section><h2>Experience</h2>'+experience()+'</section>'),
'research.html':('Research', '<p class="lead">I study anomaly detection and reliable learning, with an emphasis on how evaluation choices affect the conclusions we draw.</p><figure class="concept"><img src="assets/reliability.svg" width="1080" height="300" alt="Conceptual workflow: observations, model and scores, evaluation under changing conditions, and documented evidence"><figcaption>Illustrative research workflow, not an experimental result or a proposed method.</figcaption></figure><ol class="workflow-text"><li><strong>Observations:</strong> images, streams and multiple modalities.</li><li><strong>Model &amp; scores:</strong> representations and anomaly estimates.</li><li><strong>Evaluation:</strong> changing conditions and explicit assumptions.</li><li><strong>Evidence:</strong> protocols, outputs and documented limits.</li></ol>'+''.join(theme(x) for x in D['research'])+'<section class="developing" id="robotics"><p class="eyebrow">Developing interests</p><h2>Autonomous aerial robotics</h2><p>'+e(D['developing'])+'</p></section><section id="reproducibility"><h2>Reproducible evaluation</h2><p>I aim to make evaluation assumptions, commands, outputs and limitations inspectable. Public reproduction work is listed separately from original methods.</p><a href="projects.html">Explore public software</a></section>'),
'projects.html':('Research projects', '<p class="lead">Public research software, independent baseline reproductions and an applied AI workflow. Each entry links to its evidence and limitations.</p><p class="note">Reproduction repositories implement or evaluate other authors’ methods. Original method attribution and licensing remain with their respective authors; experimental records should be read in the linked repositories.</p><div class="projects-list">'+''.join(project(x,True) for x in D['projects'])+'</div>'),
'publications.html':('Publications & ongoing research', '<p class="lead">My current work concerns visual and time-series anomaly detection, adaptation and multimodal learning.</p>'+(''.join(f'<article><h2>{e(x["title"])}</h2><p>{e(x["citation"])}</p></article>' for x in D['publications']) if D['publications'] else '<section><h2>Research in progress</h2><p>Public paper records will be added when they are available for disclosure. In the meantime, the research overview and public software describe my current areas of work.</p><div class="actions"><a class="button" href="research.html">Research overview</a><a class="button secondary" href="projects.html">Public software</a></div></section>')),
'blog.html':('Writing & research notes', '<p class="lead">Research notes on machine learning, computer vision and experimental practice.</p>'+(writing() if D['writing'] else '<section class="writing-empty"><h2>No articles available yet</h2><p>New articles will appear here when published.</p></section>')+'<p>'+link(D['links']['Medium'],'Medium profile')+'</p>'),
'cv.html':('Academic CV',cv()),
'contact.html':('Contact', f'<p class="lead">For research opportunities and academic correspondence, please use my university email.</p><p class="contact-email">{link("mailto:"+D["email"],D["email"])}</p><section><h2>Affiliation</h2><p>{e(D["role"])}<br>{e(D["school"])}<br>{e(D["institution"])}<br>{e(D["location"])}</p></section><section><h2>Academic & professional profiles</h2>{profiles()}</section>'),
'404.html':('Page not found','<p class="lead">The page may have moved. Use the navigation or return to the homepage.</p><a class="button" href="/">Return home</a>')
}
for filename,(title,body) in pages.items():
    nav=''.join(f'<a href="{p}"'+(' aria-current="page"' if p==filename else '')+f'>{label}</a>' for p,label in NAV)
    description=D['intro'] if filename=='index.html' else f'{title} — Hammad Ali Haider, MSc researcher at Xinjiang University working on reliable machine learning and computer vision.'
    person={'@context':'https://schema.org','@type':'Person','name':D['name'],'url':D['url'],'jobTitle':D['role'],'affiliation':{'@type':'CollegeOrUniversity','name':D['institution']},'email':'mailto:'+D['email'],'sameAs':list(D['links'].values())}
    head_title='Hammad Ali Haider | Reliable ML & Computer Vision' if filename=='index.html' else title+' | Hammad Ali Haider'
    header='' if filename=='index.html' else f'<header class="page-heading"><p class="eyebrow">{e(D["name"])}</p><h1>{e(title)}</h1></header>'
    html=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(head_title)}</title><meta name="description" content="{e(description,quote=True)}"><meta name="color-scheme" content="light"><link rel="canonical" href="{D['url']+('' if filename=='index.html' else filename)}"><meta property="og:type" content="website"><meta property="og:title" content="{e(head_title)}"><meta property="og:description" content="{e(description,quote=True)}"><meta property="og:url" content="{D['url']+('' if filename=='index.html' else filename)}"><meta property="og:image" content="{D['url']}assets/social.png"><meta property="og:image:alt" content="Hammad Ali Haider — Reliable machine learning and computer vision"><meta name="twitter:card" content="summary_large_image"><link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="assets/styles.css"><script type="application/ld+json">{json.dumps(person,ensure_ascii=False).replace('<','&#60;')}</script></head>
<body><a class="skip-link" href="#main">Skip to content</a><header class="site-header"><div class="shell header-inner"><a class="wordmark" href="index.html">{e(D["name"])}<span>Machine learning · Computer vision</span></a><button class="menu-toggle" type="button" aria-controls="primary-nav" aria-expanded="false" hidden>Menu</button><nav id="primary-nav" aria-label="Primary navigation">{nav}</nav></div></header><main id="main" class="shell">{header}{body}</main><footer class="site-footer"><div class="shell footer-inner"><p><strong>{e(D["name"])}</strong><br>{e(D["role"])} · {e(D["institution"])}</p><div>{link('mailto:'+D['email'],'Email')}{link(D['links']['GitHub'],'GitHub')}{link('cv.html','CV')}</div><p class="meta">© 2026 {e(D["name"])}</p></div></footer><script src="assets/app.js" defer></script></body></html>'''
    if filename=='404.html':
        html=html.replace('href="assets/', 'href="/assets/').replace('src="assets/', 'src="/assets/')
        for target,_ in NAV:
            html=html.replace('href="'+target+'"','href="/'+target+'"')
    (ROOT/filename).write_text(html+'\n',encoding='utf-8')
(ROOT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+D['url']+('' if p=='index.html' else p)+'</loc></url>' for p,_ in NAV)+'</urlset>\n',encoding='utf-8')
(ROOT/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+D['url']+'sitemap.xml\n',encoding='utf-8')
print(f'Built {len(pages)} pages from data/academic.json')
