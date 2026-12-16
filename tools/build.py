"""Builds the static pages. Run: python3 tools/build.py"""
import os, re, json, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys; sys.path.insert(0, os.path.join(ROOT, 'tools'))
from blog_content import POSTS

SITE = 'https://saadiyahnaeemi1.github.io/saadiya-portfolio/'
LINKEDIN = 'https://www.linkedin.com/in/dr-saadiya-naeemi-pt-337b24119/'
EMAIL = 'saadiyah.naeemi1@gmail.com'


def head(title, desc, path, prefix='', image='images/saadiya-portrait.jpg'):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="author" content="Saadiya Naeemi">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}{image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/jpeg" href="{prefix}favicon.png.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{prefix}style.css">
</head>
<body>
'''


def nav(active, prefix=''):
    items = [('Work', 'index.html', 'work'), ('My Story', 'about.html', 'story'), ('Blog', 'blog.html', 'blog')]
    links = ''.join(f'<a href="{prefix}{h}"{" class=\"on\"" if k == active else ""}>{t}</a>' for t, h, k in items)
    cta_cls = 'cta on' if active == 'connect' else 'cta'
    return f'''<header class="nav">
  <div class="wrap">
    <a class="logo" href="{prefix}index.html"><span class="mark">SN</span><span><b>Dr. Saadiya Naeemi</b><small>Marketing &amp; Brand Leader</small></span></a>
    <button class="burger" aria-label="Menu" onclick="document.querySelector('.menu').classList.toggle('open')">&#9776;</button>
    <nav class="menu">{links}<a class="{cta_cls}" href="{prefix}connect.html">Let's Connect</a></nav>
  </div>
</header>
'''


def footer(prefix=''):
    return f'''<footer class="foot">
  <div class="wrap">
    <div class="top">
      <h3>Have a brand that needs to be held to <em>real numbers</em>? Let's talk.</h3>
      <div class="links">
        <a href="mailto:{EMAIL}">Email me</a>
        <a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>
        <a href="{prefix}pdfs/Dr.Saadiya_Naeemi.pdf" target="_blank" rel="noopener">Download Resume</a>
        <a href="{prefix}pdfs/Saadiya_Naeemi_Cover_Letter.pdf" target="_blank" rel="noopener">Download Cover Letter</a>
      </div>
    </div>
    <div class="bottom"><span>© 2026 Dr. Saadiya Naeemi · Karachi, Pakistan</span><span><a href="{prefix}connect.html" style="color:#fff">Digital business card</a></span></div>
  </div>
</footer>
'''


CASES = [
    ('pdfs/Liberty Liens Case Study.pdf', 'images/cases/liberty.jpg', 'Liberty Liens'),
    ('pdfs/VGOTEL Pakistan.pdf', 'images/cases/vgotel.jpg', 'VGOTEL Pakistan'),
    ('pdfs/Executive Leadership Profiling.pdf', 'images/cases/leadership.jpg', 'Executive Leadership Profiling'),
    ('pdfs/Executive & Corporate Communications.pdf', 'images/cases/corporate.jpg', 'Executive &amp; Corporate Communications'),
]
TOOLS_OLD = ['HubSpot_Logo.svg.png:HubSpot', 'Salesforce.com_logo.svg.png:Salesforce', 'ZOHO_logo.png:Zoho', 'mailshake.png:Mailshake', 'lemlist_logo.png:Lemlist',
             'Salesloft-New-Logo.png:Salesloft', 'Outreachbin logo.png:Outreach', 'ZoomInfo_logo_(2024).svg.png:ZoomInfo', 'Snov.io-logo1.png:Snov', 'Meta-Logo.png:Meta',
             'Google Ads.png:Google Ads', 'LinkedIn Ads.png:LinkedIn Ads', 'GA4.png:GA4', 'SEMrush.png:SEMrush', 'ahrefs-SEO-Tool-Logo-Vector.svg-.png:Ahrefs',
             'Wordpress_Blue_logo.png:WordPress', 'shopify-logo-png-transparent.png:Shopify', 'Canva_logo.svg.png:Canva', 'ClickUp-Logo.png:ClickUp',
             'tiktok-logo-tik-tok-logo-icon-png-svg.png:TikTok']
TOOLS_NEW = ['Claude.png:Claude', 'Typefully.png:Typefully', 'Metricool.png:Metricool', 'Windsor-ai.png:Windsor.ai', 'Figma.png:Figma',
             'Search-Console.png:Google Search Console', 'RingCentral.png:RingCentral', 'Scriptivox.png:Scriptivox', 'Google-Drive.png:Google Drive',
             'Google-Sheets.png:Google Sheets', 'Gmail.png:Gmail', 'Freepik.png:Freepik', 'Envato.png:Envato']


def tools_html():
    imgs = ''.join(f'<img src="images/tool-logos/{f}" alt="{a}" loading="lazy">' for f, a in (t.split(':', 1) for t in TOOLS_NEW + TOOLS_OLD))
    return f'''<section class="tools">
  <h2>Platforms, tools &amp; AI I work with</h2>
  <div class="marquee"><div class="track">{imgs}{imgs}</div></div>
</section>
'''


def post_card(p, prefix=''):
    return f'''<a class="post" href="{prefix}blog/{p['slug']}.html">
  <img src="{prefix}images/blog/{p['img']}" alt="" loading="lazy">
  <div class="in"><time datetime="{p['date']}">{p['date_h']}</time><h3>{html.escape(p['title'])}</h3><p>{html.escape(p['excerpt'])}</p></div>
</a>'''


LI_SCRIPT = '''<script>
fetch('data/linkedin.json',{cache:'no-store'}).then(r=>r.json()).then(list=>{
  const row=document.getElementById('li-row');
  const esc=t=>t.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  list.slice(0,10).forEach(p=>{
    const d=new Date(p.published_at);
    const body=esc((p.text||p.title||'').replace(/(\\s#\\w+)+\\s*$/,'')).replace(/\\n/g,'<br>');
    const tags=((p.text||'').match(/#\\w+/g)||[]).slice(0,4).map(t=>`<span>${t}</span>`).join('');
    row.insertAdjacentHTML('beforeend',`<a class="li-card" href="${p.url}" target="_blank" rel="noopener">
      <div class="who"><img src="images/saadiya-portrait.jpg" alt=""><div><b>Dr. Saadiya Naeemi PT</b><small>${d.toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric'})}</small></div><svg viewBox="0 0 24 24" class="in"><path d="M4.98 3.5C4.98 4.88 3.87 6 2.5 6S0 4.88 0 3.5 1.12 1 2.5 1s2.48 1.12 2.48 2.5zM.22 8h4.56v14H.22zM8 8h4.37v1.92h.06c.61-1.15 2.1-2.37 4.32-2.37 4.62 0 5.47 3.04 5.47 6.99V22h-4.56v-6.5c0-1.55-.03-3.55-2.16-3.55-2.17 0-2.5 1.69-2.5 3.44V22H8z"/></svg></div>
      <div class="txt">${body}</div><div class="tags">${tags}</div>
      <div class="meta"><span>Read the full post</span><span class="go">›</span></div></a>`);
  });
}).catch(()=>{});
</script>'''


def index():
    cases = ''.join(f'''    <a class="case" href="{h}" target="_blank" rel="noopener">
      <div class="thumb"><img src="{i}" alt="{t} case study"></div>
      <div class="body"><h3>{t}</h3><span class="arrow">›</span></div>
    </a>
''' for h, i, t in CASES)
    latest = ''.join(post_card(p) for p in POSTS[:3])
    return head('Dr. Saadiya Naeemi | Marketing & Brand Leadership Portfolio',
                'Saadiya Naeemi is a marketing and brand leader specialising in brand growth, digital marketing, public relations, corporate communications and business outcomes.', '') + nav('work') + f'''
<main>
<section class="hero"><div class="wrap"><div class="grid">
    <a class="person" href="about.html" aria-label="Read my story">
      <img src="images/saadiya-portrait.jpg" alt="Dr. Saadiya Naeemi">
      <div class="cap"><b>Dr. Saadiya Naeemi</b><small>Head of Marketing &amp; Brand</small><span class="pill">My story</span></div>
    </a>
{cases}</div></div></section>

{tools_html()}
<section class="impact"><div class="wrap">
  <div class="kicker">What I believe</div>
  <h2>Building <em>brands</em> is easy. Delivering business <em>outcomes</em> is what matters.</h2>
  <div class="numbers">
    <div><b>10+</b><span>Years experience</span></div>
    <div><b>17M+</b><span>Campaign views</span></div>
    <div><b>15+</b><span>International awards</span></div>
    <div><b>8M</b><span>Peak daily engagement</span></div>
    <div><b>PKR 9.6M</b><span>Revenue in 24 hours</span></div>
  </div>
</div></section>

<section class="summary"><div class="wrap">
  <div>
    <div class="kicker">Professional summary</div>
    <p class="quote">A Doctor of Physical Therapy by qualification. <span>A marketer by profession.</span></p>
    <div class="sig"><img src="images/saadiya-portrait.jpg" alt=""><div><b>Dr. Saadiya Naeemi</b><small>Group Head of Brand &amp; Marketing, AI Square</small></div></div>
  </div>
  <div>
    <p>Brand and marketing leader with 10+ years in consumer, technology, healthcare and financial services, marketing to audiences in Pakistan, the GCC, the US and the UK. Currently Group Head of Brand &amp; Marketing at AI Square, responsible for four businesses with a lean team of 5 and self-built AI agents doing work scoped for 15. Previously ran marketing, creative, PR and e-commerce for VGOTEL, a national smartphone brand, and led a 15-person digital, PR and communications team at Horseshoe Group.</p>
    <p>Has managed teams of 10, 15 and 25, and has reported directly to CEOs since 2020. Results include PKR 9.6M in e-commerce sales in 24 hours, over US$1M in campaign revenue at CareCloud, and more than double the monthly client wins at Liberty Liens within a month of its website relaunch.</p>
    <div class="chips"><span>Brand strategy</span><span>Performance marketing</span><span>PR &amp; corporate comms</span><span>Sponsorships</span><span>E-commerce</span><span>AI agents &amp; automation</span></div>
    <a class="btn solid" href="about.html">Read my story ›</a>
  </div>
</div></section>

<section class="li"><div class="wrap">
  <div class="head"><div><div class="kicker">From my LinkedIn</div><h2 class="title">Latest posts</h2><p>What I'm writing about this month: AI call agents, brand building and careers in marketing.</p></div>
  <a class="btn line" href="{LINKEDIN}" target="_blank" rel="noopener">Follow on LinkedIn</a></div>
  <div class="li-row" id="li-row"></div>
</div></section>

<section class="blogs"><div class="wrap">
  <div class="head"><div><div class="kicker">Blog</div><h2 class="title">Longer reads</h2><p>My LinkedIn posts, expanded with the detail and numbers that don't fit in a post.</p></div>
  <a class="btn line" href="blog.html">All articles ›</a></div>
  <div class="posts">{latest}</div>
</div></section>
</main>
''' + footer() + LI_SCRIPT + '\n</body>\n</html>\n'


JOURNEY = [
    ('chapter', 'Chapter one · Words'),
    ('l', '2011 – 2017', 'I started with words', 'Freelance content writer', [
        "Before anyone gave me a job title, I was writing for clients online. I was still at school when I started, and I kept going all the way through university.",
        "I didn't know it yet, but this is where I learned the first rule of marketing: if the reader doesn't care by the second line, nothing else you write matters."],
     'Write for the person reading, not for the person paying.', False),
    ('r', '2015 – 2019', 'Then I became a doctor of physical therapy', 'Doctor of Physical Therapy · SBB Dewan University', [
        "Yes, really. I studied anatomy, assessment and treatment for five years, and I graduated with a DPT in 2019.",
        "People expect me to say I wasted that degree. I didn't. Physical therapy gave me the habit I use more than any marketing framework."],
     'Find the real problem before you treat the pain. The place that hurts is often not the cause.', False),
    ('chapter', 'Chapter two · Learning the trade'),
    ('l', '2017 – 2020', 'I took the bottom rung, on purpose', 'Belagaam · Find My Doctor · Bytologics · Pixelz360 · Ali Saqlain · Skin Deva', [
        "In 2017 I walked into an internship as a content writer. From there I moved through agencies and brands in healthcare, technology and real estate, and became a senior SEO and content manager.",
        "These were the years of learning on the job: writing, ranking, testing, and getting things wrong in front of real clients."],
     'Every junior role taught me a skill I still use when I check my team’s work.', False),
    ('r', '2020 – 2022', 'I learned that marketing is measured in money', 'Content Strategist & Email Marketing Lead · Zaphyre / McLean', [
        "This is where I started reporting to a CEO, and I haven't stopped since. Email taught me something social media never did: every send has a revenue number next to it.",
        "If you've ever wondered why I talk about outcomes so much, it started here."],
     'Opens and likes are nice. Revenue is the only number a CEO remembers.', False),
    ('chapter', 'Chapter three · Leading'),
    ('l', '2022 – 2023', 'A Nasdaq-listed US healthcare company', 'Digital Marketing Manager · CareCloud', [
        "My healthcare background finally met my marketing career. I ran campaigns for US medical practices, helped launch products like TherapyEHR and CirrusAI, and handled executive and corporate communications.",
        "Campaigns I worked on brought in over US$1M in revenue, and I helped position the CEO into the Forbes Business Council."],
     'In a regulated industry, every word is checked twice. It made me a sharper writer.', False),
    ('r', '2023 – 2025', 'Partner, director, and a team of 15', 'Director Digital, PR & Communications · Horseshoe Group', [
        "I became a partner in the agency and led a 15-person digital, PR and communications team. Our clients included banks and corporates, and we supported iib Group's rebrand as its agency.",
        "I handled media relations and award submissions, and our clients were recognised by platforms like Euromoney and Global Finance."],
     'Awards are third-party proof. Earned media borrows trust you can’t buy.', False),
    ('chapter', 'Chapter four · Building'),
    ('l', 'Jan – Jun 2026', 'A national smartphone brand', 'Manager Marketing, Creative, PR & E-commerce · VGOTEL Pakistan', [
        "Six months, nationwide activations, and the HBL PSL 11 official telecom partnership. I sat in on the PSL team auction, signed MOUs in Islamabad and ran Ramadan campaigns.",
        "On our biggest day, the online store made PKR 9.6M in 24 hours."],
     'A logo on a boundary board doesn’t sell phones. What fans do next does.', False),
    ('r', 'Jul 2026 – now', 'Four businesses, a lean team and AI agents', 'Group Head of Brand & Marketing · AI Square', [
        "I was approved to hire 15 people across four businesses. I hired 3 and built AI agents for the rest: flyers, social calendars, SEO and posting.",
        "At Liberty Liens we repositioned a medical billing website into a personal injury network, launched a digital directory, and went from zero website leads to 4 new clients in a month. I also built a live AI voice agent on its US toll-free line."],
     'I’m not a developer. I just understand the customer, the call and the cost.', True),
]


def about():
    stops = ''
    for item in JOURNEY:
        if item[0] == 'chapter':
            stops += f'<div class="chapter">{item[1]}</div>\n'
            continue
        side, yr, title, where, paras, lesson, dark = item
        ps = ''.join(f'<p>{html.escape(p)}</p>' for p in paras)
        stops += f'''<div class="stop {side}"><div class="card{' dark' if dark else ''}"><span class="yr">{yr}</span><h3>{html.escape(title)}</h3><div class="where">{html.escape(where)}</div>{ps}<div class="lesson"><b>What it taught me:</b> {html.escape(lesson)}</div></div></div>\n'''
    script = '''<script>
(function(){
  const j=document.querySelector('.journey .wrap'), svg=document.querySelector('.journey svg.path');
  function draw(){
    if(innerWidth<=780) return;
    const jb=j.getBoundingClientRect(); const pts=[];
    document.querySelectorAll('.stop').forEach(s=>{const c=s.querySelector('.card').getBoundingClientRect();
      const left=s.classList.contains('l'); pts.push([left? jb.width*0.66 : jb.width*0.34, c.top-jb.top+60]);});
    pts.unshift([jb.width/2,-40]); pts.push([jb.width/2,j.scrollHeight+20]);
    let d=`M ${pts[0][0]} ${pts[0][1]}`;
    for(let i=1;i<pts.length;i++){const [x0,y0]=pts[i-1],[x1,y1]=pts[i];const my=(y0+y1)/2;d+=` C ${x0} ${my}, ${x1} ${my}, ${x1} ${y1}`;}
    svg.setAttribute('viewBox',`0 0 ${jb.width} ${j.scrollHeight}`);
    svg.innerHTML=`<path d="${d}" fill="none" stroke="#c8d8e4" stroke-width="4" stroke-dasharray="2 12" stroke-linecap="round"/><path id="pp" d="${d}" fill="none" stroke="#52ab98" stroke-width="5" stroke-linecap="round"/>`+
      pts.slice(1,-1).map(p=>`<circle cx="${p[0]}" cy="${p[1]}" r="11" fill="#fff" stroke="#52ab98" stroke-width="5"/>`).join('');
    progress();
  }
  function progress(){const p=document.getElementById('pp'); if(!p) return; const L=p.getTotalLength(); p.style.strokeDasharray=L;
    const r=j.getBoundingClientRect(); const t=Math.min(1,Math.max(0,(innerHeight*0.7-r.top)/r.height)); p.style.strokeDashoffset=L*(1-t);}
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)e.target.classList.add('show')}),{threshold:.2});
  document.querySelectorAll('.card').forEach(c=>io.observe(c));
  addEventListener('scroll',progress,{passive:true}); addEventListener('resize',draw); addEventListener('load',draw); setTimeout(draw,300);
})();
</script>'''
    return head('My Story | Dr. Saadiya Naeemi', 'From freelance writer and Doctor of Physical Therapy to marketing and brand leader: the journey of Dr. Saadiya Naeemi.', 'about.html') + nav('story') + f'''
<main>
<section class="phero"><div class="wrap">
  <div class="kicker">My story</div>
  <h1>Writer. Physical therapist. <em>Marketer.</em> Here's how all three fit.</h1>
  <p>Hi, I'm Saadiya. Most people meet me as a marketing and brand leader. But my path here was anything but straight. Scroll with me, and follow the line.</p>
</div></section>
<section class="journey"><div class="wrap" style="position:relative">
<svg class="path" aria-hidden="true"></svg>
{stops}</div></section>
<section class="endcta"><div class="wrap">
  <h2>The next chapter could be <em>yours</em>.</h2>
  <p>If you're building a brand that needs to be held to real numbers, I'd love to hear about it.</p>
  <a class="btn solid" href="connect.html">Let's connect ›</a> &nbsp; <a class="btn line" href="index.html">See my work</a>
</div></section>
</main>
''' + footer() + script + '\n</body>\n</html>\n'


def blog_index():
    cards = ''.join(post_card(p, '../') for p in POSTS)
    return head('Blog | Dr. Saadiya Naeemi', 'Articles by Dr. Saadiya Naeemi on marketing, brand building, AI call agents and careers.', 'blog/', prefix='../') + nav('blog', '../') + f'''
<main>
<section class="phero"><div class="wrap">
  <div class="kicker">Blog</div>
  <h1>Notes from the <em>marketing</em> floor.</h1>
  <p>My LinkedIn posts, expanded into full articles, with the numbers, examples and detail that don't fit in a post.</p>
</div></section>
<section class="blogs" style="padding-top:20px"><div class="wrap"><div class="posts">{cards}</div></div></section>
</main>
''' + footer('../') + '\n</body>\n</html>\n'


def article(p):
    return head(f"{p['title']} | Dr. Saadiya Naeemi", p['excerpt'], f"blog/{p['slug']}.html", prefix='../', image=f"images/blog/{p['img']}") + nav('blog', '../') + f'''
<main class="wrap"><article class="article">
  <a class="back" href="../blog.html">‹ All articles</a>
  <div class="kicker" style="margin-top:20px">{p['date_h']}</div>
  <h1>{html.escape(p['title'])}</h1>
  <div class="by"><img src="../images/saadiya-portrait.jpg" alt=""><span>Dr. Saadiya Naeemi · Head of Marketing &amp; Brand</span></div>
  <div class="cover"><img src="../images/blog/{p['img']}" alt=""></div>
  <div class="prose">{p['body']}</div>
  <div class="orig"><span>This article started as a LinkedIn post. Join the conversation there.</span><a class="btn solid" href="{p['linkedin']}" target="_blank" rel="noopener">Read the post on LinkedIn ›</a></div>
</article></main>
''' + footer('../') + '\n</body>\n</html>\n'


ICON = {
 'mail': '<svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/></svg>',
 'in': '<svg viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"/></svg>',
 'web': '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.2 3 14.8 0 18M12 3c-3 3.2-3 14.8 0 18"/></svg>',
 'pin': '<svg viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>',
 'doc': '<svg viewBox="0 0 24 24"><path d="M14 2.5H6.5a2 2 0 0 0-2 2v15a2 2 0 0 0 2 2h11a2 2 0 0 0 2-2V8z"/><path d="M14 2.5V8h5.5M8.5 13h7M8.5 16.5h5"/></svg>',
 'case': '<svg viewBox="0 0 24 24"><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 13h18"/></svg>',
}


def row(href, icon, title, sub, new=True):
    t = ' target="_blank" rel="noopener"' if new else ''
    return f'<a class="row" href="{href}"{t}><span class="ic">{ICON[icon]}</span><span><b>{title}</b><small>{sub}</small></span><span class="go">›</span></a>'


def connect():
    vcf = 'BEGIN:VCARD%0AVERSION:3.0%0AN:Naeemi;Saadiya;;Dr.;PT%0AFN:Dr. Saadiya Naeemi PT%0ATITLE:Head of Marketing %26 Brand%0AEMAIL:' + EMAIL + '%0AURL:' + SITE + '%0AADR:;;;Karachi;;;Pakistan%0AEND:VCARD'
    return head("Let's Connect | Dr. Saadiya Naeemi", "Digital business card of Dr. Saadiya Naeemi: email, LinkedIn, resume, cover letter and case studies.", 'connect.html') + nav('connect') + f'''
<main class="idpage"><div class="wrap">
<div class="idcard">
  <div class="side">
    <div class="photo"><img src="images/saadiya-portrait.jpg" alt="Dr. Saadiya Naeemi"></div>
    <div><h1>Dr. Saadiya Naeemi</h1><div class="role">Head of Marketing &amp; Brand<br>Brand Growth · PR · Corporate Communications</div></div>
    <div class="loc">Karachi, Pakistan · Working with teams in Pakistan, the GCC, the US and the UK</div>
    <div class="qr"><img src="images/connect-qr.png" alt="QR code for this card"><small>Scan to save this card</small></div>
  </div>
  <div class="main">
    <h2>Reach me</h2>
    <div class="rows">
      {row('mailto:' + EMAIL, 'mail', 'Email', EMAIL, False)}
      {row(LINKEDIN, 'in', 'LinkedIn', 'Dr. Saadiya Naeemi PT')}
    </div>
    <h2>Documents</h2>
    <div class="docs">
      {row('pdfs/Dr.Saadiya_Naeemi.pdf', 'doc', 'Resume', 'PDF download')}
      {row('pdfs/Saadiya_Naeemi_Cover_Letter.pdf', 'doc', 'Cover letter', 'PDF download')}
    </div>
    <div class="idactions">
      <a class="btn solid" href="data:text/vcard;charset=utf-8,{vcf}" download="Saadiya-Naeemi.vcf">Save to contacts</a>
      <a class="btn line" href="mailto:{EMAIL}?subject=Hello%20Saadiya">Send me an email</a>
    </div>
  </div>
</div>
</div></main>
''' + footer() + '\n</body>\n</html>\n'


def clean_url(v):
    """Page links without .html: index.html -> folder, blog.html -> blog/, about.html -> about."""
    if not v.endswith('.html') or (v.startswith('http') and not v.startswith(SITE)):
        return v
    base = v[:-5]
    if base.endswith('index') and (base == 'index' or base.endswith('/index')):
        base = base[:-5]
        return base or './'
    if base == 'blog' or base.endswith('/blog'):
        return base + '/'
    return base


def clean(s):
    return re.sub(r'((?:href|content)=")([^"]*)(")', lambda m: m.group(1) + clean_url(m.group(2)) + m.group(3), s)


REDIRECT = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><title>Blog | Dr. Saadiya Naeemi</title>
<link rel="canonical" href="{SITE}blog/"><meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url=blog/"></head>
<body><a href="blog/">Blog</a></body></html>
"""


if __name__ == '__main__':
    os.makedirs(os.path.join(ROOT, 'blog'), exist_ok=True)
    w = lambda p, s: open(os.path.join(ROOT, p), 'w').write(clean(s) if p.endswith('.html') else s)
    w('index.html', index()); w('about.html', about()); w('blog/index.html', blog_index()); w('connect.html', connect())
    open(os.path.join(ROOT, 'blog.html'), 'w').write(REDIRECT.replace('{SITE}', SITE))
    for p in POSTS: w(f"blog/{p['slug']}.html", article(p))
    sm = ['', 'about', 'blog/', 'connect'] + [f"blog/{p['slug']}" for p in POSTS]
    w('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{SITE}{u}</loc></url>\n' for u in sm) + '</urlset>\n')
    print('built')
