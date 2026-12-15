"""Generate the GitHub Pages entry point from trusted local portfolio data."""
import json
from hashlib import sha256
from pathlib import Path
from html import escape
from urllib.parse import quote

root = Path(__file__).resolve().parent
data = json.loads((root / 'content.json').read_text(encoding='utf-8'))
social = data['social']
external = 'target="_blank" rel="noopener noreferrer"'
pdf = data['resume']
url = data['url']
mail = 'mailto:' + data['email']
wa = 'https://wa.me/' + data['whatsapp'] + '?text=' + quote('Hi Ganesh, I saw your portfolio and would like to discuss a software engineering opportunity.')
icons = {
 'GitHub':'<path fill="currentColor" stroke="none" d="M12 1a11 11 0 0 0-3.48 21.44c.55.1.75-.24.75-.53v-2.05c-3.06.67-3.7-1.3-3.7-1.3-.5-1.27-1.22-1.61-1.22-1.61-1-.69.08-.68.08-.68 1.1.08 1.69 1.14 1.69 1.14.98 1.68 2.58 1.2 3.2.92.1-.71.38-1.2.7-1.47-2.44-.28-5.01-1.22-5.01-5.44 0-1.2.43-2.18 1.13-2.95-.11-.28-.49-1.4.11-2.91 0 0 .93-.3 3.03 1.13a10.6 10.6 0 0 1 5.52 0c2.1-1.43 3.02-1.13 3.02-1.13.61 1.51.23 2.63.12 2.91.71.77 1.13 1.75 1.13 2.95 0 4.23-2.57 5.15-5.02 5.43.4.35.75 1.02.75 2.06v3.01c0 .3.2.64.76.53A11 11 0 0 0 12 1Z"/>',
 'LinkedIn':'<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M7.5 10v7M7.5 7v.2M11.5 17v-7m0 3a2.7 2.7 0 0 1 5.4 0v4"/>',
 'mail':'<rect x="2" y="4" width="20" height="16" rx="3"/><path d="m3 6 9 7 9-7"/>',
 'out':'<path d="M5 19 19 5M6 5h13v13"/>',
 'down':'<path d="M12 3v17m-7-7 7 7 7-7"/>',
 'doc':'<path d="M5 2h9l5 5v15H5zM14 2v6h5M9 12h6m-6 5h6"/>',
 'sun':'<circle cx="12" cy="12" r="4"/><path d="M12 1v2m0 18v2M1 12h2m18 0h2M4 4l1.5 1.5m13 13L20 20M4 20l1.5-1.5m13-13L20 4"/>',
 'LeetCode':'<path d="M15 2 4 13q-2 2 0 4l4 4q2 2 5 0l3-3M9 8q3-3 6 0l2 2m-7 5h11"/>',
 'Codeforces':'<path stroke-width="4" d="M5 20V9m7 11V3m7 17V12"/>',
 'HackerRank':'<path d="m12 1 10 6v10l-10 6-10-6V7zM9 8v8m6-8v8m-6-4h6"/>',
 'CodeChef':'<path d="M6 15a5 5 0 1 1 2-9 4 4 0 0 1 8 0 5 5 0 1 1 2 9v6H6zM6 17h12"/>',
 'menu':'<path d="M2 8h20M2 16h20"/>'
}
def icon(key):
    return f'<svg aria-hidden="true" viewBox="0 0 24 24">{icons[key]}</svg>'

def link(href, label, cls=''):
    return f'<a class="{cls}" href="{escape(href)}" {external}>{label}</a>'

def project(p):
    name = escape(p['title'])
    tags = ''.join(f'<span>{escape(t)}</span>' for t in p['stack'])
    demo = link(p['demo'], 'Live demo '+icon('out'))
    repo = link(social['GitHub']+'/'+p['repo'], icon('GitHub')+' Source')
    return f"""<article>
    <a class="shot" href="{p['image']}" aria-label="Enlarge {name} screenshot"><img loading="lazy" width="1100" height="772" src="{p['image']}" alt="{escape(p['alt'])}"></a>
    <div class="detail"><h3>{name}</h3><p>{escape(p['summary'])}</p>
    <div class="tags">{tags}</div><div class="links">{demo}{repo}</div></div></article>"""

nav = ''.join(f'<a href="#{key.lower()}">{key}</a>' for key in ['Home','Projects','About','Skills','Profiles','Contact'])
profiles = ''.join(link(social[k],icon(k)+k+icon('out')) for k in ['GitHub','LeetCode','Codeforces','HackerRank','CodeChef'])
skills = ''.join(f'<div><h3>{escape(k)}</h3><p>{escape(v)}</p></div>' for k,v in data['skills'].items())
timeline = ''.join(f'<div><small>{a}</small><h3>{escape(b)}</h3><p>{escape(c)}</p></div>' for a,b,c in data['timeline'])
certs = ''.join(f'<li>{escape(c)}</li>' for c in data['certificates'])
person = json.dumps(dict(name=data['name'],url=url,sameAs=list(social.values()),**{'@context':'https://schema.org','@type':'Person'}))
title = data['name']+' | Software Developer'
description = 'Computer science student graduating in 2027. Explore my Java and Python projects in banking, agriculture and natural language processing.'
html = f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{description}">
<link rel="canonical" href="{url}"><link rel="icon" href="assets/mark.svg">
<meta property="og:title" content="{title}"><meta property="og:type" content="website">
<meta property="og:description" content="{description}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{url}assets/share.jpg"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{person}</script>
<link rel="stylesheet" href="style.css"><script defer src="script.js"></script>
<script defer src="cursor/cursor.js"></script></head>
<body><a class="skip" href="#home">Skip to content</a>
<header><div class="wrap bar">
<a class="brand" href="#home"><img src="assets/mark.svg" alt="" width="33" height="33">Ganesh<span>.</span></a>
<nav id="nav">{nav}</nav>
<div class="tools"><button id="theme" aria-label="Light theme" aria-pressed="false">{icon('sun')}</button>
{link(pdf,'Resume '+icon('out'),'btn mini')}<button id="menu" aria-controls="nav" aria-label="Menu" aria-expanded="false">{icon('menu')}</button></div>
</div></header>
<main class="wrap">
<section id="home" tabindex="-1">
<div class="intro"><div class="status">Open to software engineering roles</div>
<h1>Hi, I’m <em>Ganesh.</em></h1>
<h2>Backend &amp; Full-Stack Developer</h2>
<p>I’m a computer science student graduating in 2027. I build web applications with Java, Python and React, from database transactions to the screens people use.</p>
<div class="actions"><a class="btn solid" href="#projects">View projects {icon('down')}</a>{link(pdf,icon('doc')+' View resume','btn')}</div>
<div class="social"><a href="{social['GitHub']}" {external} aria-label="GitHub">{icon('GitHub')}</a><a href="{social['LinkedIn']}" {external} aria-label="LinkedIn">{icon('LinkedIn')}</a><a href="{mail}" aria-label="Email Ganesh">{icon('mail')}</a><small>Andhra Pradesh, India</small></div></div>
<div class="art"><div class="portrait"><img src="assets/ganesh.webp" alt="{data['name']}" width="960" height="1280" fetchpriority="high"></div>
<svg class="orbit" viewBox="0 0 500 460" aria-hidden="true"><path d="M68 208C-68 361 123 376 314 282S539 93 427 113"/><circle cx="370" cy="252" r="5"/><path class="star" d="M87 37Q88 65 116 66Q88 67 87 95Q86 67 58 66Q86 65 87 37M444 312Q445 330 463 331Q445 332 444 350Q443 332 425 331Q443 330 444 312"/></svg>
<b aria-hidden="true">&lt;/&gt;</b></div>
</section>
<section id="projects"><div class="heading"><h2>Featured projects<em>.</em></h2>{link(social['GitHub']+'?tab=repositories','All repositories '+icon('out'))}</div>
<div class="cards">{''.join(map(project,data['projects']))}</div>
<p class="note">The demos run on Render and may take a minute to wake up.</p></section>
<section id="about" class="split"><div><h2>About me<em>.</em></h2><h3>{data['name']}</h3>
<p>I study computer science with a specialization in data science at Pragati Engineering College. During my internship, I connected web interfaces to databases. That work drew me to backend engineering.</p>
<p>I’m especially interested in what happens when requests overlap or fail. In SmartBank, I worked on making sure a retried transfer doesn’t move money twice.</p>
<a href="{pdf}" download class="btn">{icon('down')} Download resume</a></div>
<div class="timeline">{timeline}</div></section>
<section id="skills"><h2>Technical skills<em>.</em></h2><div class="skills">{skills}</div>
<p>Currently practicing Java data structures, algorithms and SQL queries.</p>
<details><summary>Certifications</summary><ul>{certs}</ul></details></section>
<section id="profiles"><h2>Coding profiles<em>.</em></h2><div class="profiles">{profiles}</div></section>
<section id="contact"><div class="reach"><h2>Let’s talk<em>.</em></h2><p>I’m looking for backend and full-stack opportunities for the 2027 graduating class.</p>
<div class="actions"><a class="btn solid" href="{mail}">{icon('mail')} Email me</a>{link(social['LinkedIn'],'LinkedIn '+icon('out'),'btn')}{link(wa,'WhatsApp '+icon('out'),'btn')}{link(social['Instagram'],'Instagram '+icon('out'),'btn')}</div>
<a href="{mail}">{data['email']}</a> <button id="copy">Copy email</button></div>
<form id="message-form" method="post" action="https://script.google.com/macros/s/AKfycbzmfr6pxlQpFF90OLKzrXFDmVQgkBqVeH8BYLA3BaFLiwo4f5aREWvEFhTSF2a70zLk/exec" hidden>
<h3>Send a message</h3>
<div class="fields">
<label>Name<input name="NAME" autocomplete="name" required maxlength="100" placeholder="Your name"></label>
<label>Email<input name="EMAIL" type="email" autocomplete="email" required maxlength="254" placeholder="you@example.com"></label>
</div>
<label>Message<textarea name="MESSAGE" rows="5" required maxlength="2000" placeholder="What would you like to ask or share?"></textarea></label>
<p class="privacy">Send message saves your details in my Google Sheet. WhatsApp opens a draft for you to review and send instead.</p>
<div class="send-options">
<button class="btn solid" type="submit">{icon('mail')} Send message</button>
<button class="btn" type="button" id="draft" data-number="{data['whatsapp']}">Use WhatsApp {icon('out')}</button>
</div>
<p id="feedback" role="status" aria-live="polite"></p>
</form></section>
</main><footer class="wrap">© {data['name']}<a href="#home">Back to top ↑</a></footer>
<dialog aria-label="Project preview"><button aria-label="Close preview">×</button><img alt=""></dialog></body></html>"""
for f in [pdf,'assets/share.jpg','assets/ganesh.webp','assets/mark.svg','style.css','script.js','cursor/cursor.js',*[p['image'] for p in data['projects']]]:
    if not (root/f).is_file():
        raise FileNotFoundError(f)
# Refresh cached resources whenever their contents change.
for asset in ('style.css', 'script.js', 'cursor/cursor.js'):
    version = sha256((root / asset).read_bytes()).hexdigest()[:12]
    html = html.replace(f'"{asset}"', f'"{asset}?v={version}"')
(root/'index.html').write_text(html,encoding='utf-8')
(root/'sitemap.xml').write_text(f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{url}</loc></url></urlset>')
