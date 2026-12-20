"""Generate portable, fully linked HTML pages using only the Python standard library."""
from pathlib import Path
from html import escape

out = Path(__file__).parent / 'dist'
school = 'Chamomile Springs Academy Kakamega'
phone = '0116060044'
email = 'info@chamomileacademy.co.ke'
address = 'Along Amalemba Airstrip Road, opposite Township Primary, Kakamega'
maps = 'https://www.google.com/maps/search/?api=1&amp;query=Township+Primary+School%2C+Amalemba+Airstrip+Road%2C+Kakamega%2C+Kenya'
whatsapp = 'https://wa.me/254116060044?text=Hello%20Chamomile%20Springs%20Academy%2C%20I%20would%20like%20to%20make%20an%20enquiry.'
pages = {'index':'Home','about':'About Us','programmes':'Programmes','admissions':'Admissions','learning':'Learning &amp; Activities','contact':'Contact Us'}
icons = {
'mail':'<rect x="2" y="4" width="20" height="16" rx="3"/><path d="m3 6 9 7 9-7"/>',
'phone':'<path d="M7 3H4a2 2 0 0 0-2 2c.8 9 8 16.4 17 17a2 2 0 0 0 2-2v-3l-5-3-2.5 2.4a16 16 0 0 1-6-6L10 8 7 3Z"/>',
'pin':'<path d="M20 10c0 5-8 12-8 12S4 15 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.7"/>',
'cap':'<path d="m1 9 11-5 11 5-11 5L1 9Zm4 2v6q7 5 14 0v-6M22 10v7"/>',
'book':'<path d="M12 6C9 4 5 4 2 5v14q5-2 10 1 5-3 10-1V5q-6-2-10 1v14"/>',
'down':'<path d="m6 9 6 6 6-6"/>','menu':'<path d="M3 6h18M3 12h18M3 18h18"/>','close':'<path d="m5 5 14 14M19 5 5 19"/>',
'sun':'<circle cx="12" cy="12" r="5"/><path d="M12 1v3m0 16v3M1 12h3m16 0h3M4 4l2 2m12 12 2 2M4 20l2-2M18 6l2-2"/>',
'heart':'<path d="M12 21 3 12C-2 5 7-1 12 6c5-7 14-1 9 6Z"/>',
'sprout':'<path d="M12 22v-7Q2 16 2 6q10-1 10 9 0-12 10-12 0 10-10 10M5 22h14"/>',
'check':'<path d="m4 12 5 5L20 6"/>','expand':'<path d="M3 9V3h6M15 3h6v6M3 15v6h6M15 21h6v-6"/>',
'chat':'<path d="M3.8 17.4a10 10 0 1 1 3 3L2 22Z"/><path fill="currentColor" stroke="none" d="M7 7c.4-.6 1.8-.7 2.1-.1l1.1 2.5c.4.9-1.2 1.3-1 2.1q1.2 2.1 3.7 3.1c.6.3 1.4-1.7 2-1.5l2.7 1.3c.6.4.1 2.3-.9 2.8-2.9 1.7-8.7-2.8-10.1-6.5C6.1 9.4 6.1 8 7 7Z"/>',
'calendar':'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M7 3v4m10-4v4M3 10h18m-13 5h2m4 0h2"/>'
}
def icon(k):
    return f'<svg class="icon {k}" aria-hidden="true" viewBox="0 0 24 24" stroke="currentColor" fill="none" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{icons[k]}</svg>'
def btn(href,label,k='',kind='gold'):
    return f'<a class="btn {kind}" href="{href}">{icon(k) if k else ""}{label}</a>'
def picture(k,early=False):
    return f'<img src="assets/{k}.webp" width="620" height="410" alt="{alt[k]}" decoding="async" loading="{"eager" if early else "lazy"}">'
def eyebrow(s): return f'<p class="eyebrow">{s}</p>'
def checks(items): return '<ul class="checks">'+''.join(f'<li>{icon("check")}{s}</li>' for s in items)+'</ul>'

alt = dict(care="A toddler builds a tower with a caregiver",art="Children painting colourful pictures together",reading="A pupil reading a storybook in class",computer="A teacher guiding a pupil at a laptop",play="Children running on grass by a play centre",garden="Children and a teacher examining seedlings")
programmes = [
 ('day-care','Professional Day Care','care','heart','Gentle routines and time to play help young children feel at home.','A familiar voice, a song or a favourite toy can help a young child settle into a new day. Our approach puts care and connection first.','Build trust, express needs and develop coordination.','Stacking blocks, singing together and exploring textures.'),
 ('preschool','Preschool','art','sprout','Stories, art and play give children new ways to express themselves.','A familiar story can become a conversation, a drawing or a counting game. Preschool helps children find their voice as they learn alongside friends.','Develop early language and number skills, listen and take turns.','Picture stories, sorting colours, counting objects and painting.'),
 ('primary','Primary','reading','book','Classroom lessons and practical CBC activities connect ideas to daily life.','Children learn to ask questions, try out ideas and explain what they discover. Computer classes offer another way to practise new skills.','Strengthen literacy, numeracy, problem solving and digital confidence.','Reading together, measuring everyday objects and using a keyboard.')]
tel=f'<a href="tel:+254116060044">{icon("phone")}{phone}</a>'
mail=f'<a href="mailto:{email}">{icon("mail")}{email}</a>'
location=f'<a href="{maps}">{icon("pin")}{address}</a>'
brand=f'<a href="index.html" class="brand" aria-label="{school} home"><img src="assets/crest.webp" alt="" width="84" height="84"><span>Chamomile Springs<small>Academy Kakamega</small></span></a>'
proglinks=''.join(f'<a href="programmes.html#{p[0]}">{p[1]}</a>' for p in programmes)
def nav(current):
    links=''
    for k,v in pages.items():
        active=' aria-current="page"' if k==current else ''
        link=f'<a href="{k}.html"{active}>{v}</a>'
        if k=='programmes':
            link=f'<div class="drop">{link}<button type="button" class="drop-toggle" aria-label="Programme options" aria-expanded="false" aria-controls="options">{icon("down")}</button><div id="options" hidden>{proglinks}</div></div>'
        links+=link
    return f'''<a href="#main" class="skip">Skip to content</a>
    <div class="utility"><div class="wrap">{tel}{mail}{location}</div></div>
    <header><div class="wrap bar">{brand}
    <button class="toggle" aria-label="Main menu" aria-controls="nav" aria-expanded="false">{icon("menu")}{icon("close")}</button>
    <nav id="nav" aria-label="Main">{links}</nav>
    {btn('admissions.html#enquiry','Apply Now','cap')}</div></header>'''
quick=''.join(f'<a href="{k}.html">{v}</a>' for k,v in pages.items() if k!='programmes')
footer=f'''<footer><div class="wrap"><div class="footgrid">
<div>{brand}<p class="motto">Flow. Grow. Glow.</p>{btn('admissions.html#enquiry','Apply for Admission','cap')}</div>
<div><h3>Quick links</h3>{quick}</div>
<div><h3>Programmes</h3>{proglinks}</div>
<div><h3>Get in touch</h3>{tel}{mail}{location}<a href="https://www.chamomileacademy.co.ke">www.chamomileacademy.co.ke</a></div>
</div><div class="base"><span>© 2026 {school}. All rights reserved.</span><span>Images are AI-generated illustrations of learning activities.</span></div></div></footer>
<a class="wa" href="{whatsapp}" aria-label="Enquire on WhatsApp" title="Enquire on WhatsApp">{icon("chat")}</a>'''
cta=f'''<section class="cta"><div class="wrap"><div>{eyebrow("2026 Admissions")}<h2>Join the Chamomile Springs family</h2>
<p>Tell us a little about your child and the programme you’re interested in.</p></div>{btn("admissions.html#enquiry","Apply for Admission","cap")}</div></section>'''
def page(key,desc,content):
    title=school+' | Day Care, Preschool &amp; Primary' if key=='index' else pages[key]+(' 2026' if key=='admissions' else '')+' | '+school
    (out/f'{key}.html').write_text(f'''<!doctype html>
<html lang="en-KE">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{escape(desc)}">
<meta name="theme-color" content="#082F6B">
<link rel="icon" href="assets/crest.webp" type="image/webp">
<link rel="preload" as="font" href="assets/fraunces-700.woff" type="font/woff" crossorigin>
<link rel="stylesheet" href="style.css">
<script defer src="main.js"></script>
</head>
<body class="{key}">{nav(key)}
<main id="main">{content}</main>
{footer}</body></html>''',encoding='utf8')

def intro(label,title,desc):
    return f'<section class="intro"><div class="wrap">{eyebrow(label)}<h1>{title}</h1><p>{desc}</p></div></section>'
cards=''.join(f'''<a class="card" href="programmes.html#{slug}">{picture(img)}
<div><span>{icon(i)}</span><h3>{name}</h3><p>{summary}</p><strong>Explore programme</strong></div></a>''' for slug,name,img,i,summary,*_ in programmes)
wave='''<svg class="wave" viewBox="0 0 1440 80" preserveAspectRatio="none" aria-hidden="true">
<path fill="#ffc900" d="M850 76Q1160 61 1440 5V80H850Z"/>
<path fill="white" d="M0 16Q350 88 756 54T1440 28V80H0Z"/></svg>'''
rays='''<svg class="rays" aria-hidden="true" viewBox="0 0 66 60" stroke="currentColor" stroke-width="6" stroke-linecap="round"><path d="M6 27 16 5M20 37 47 16M28 51 60 47"/></svg>'''
underline='''<svg class="stroke" aria-hidden="true" viewBox="0 0 240 18" preserveAspectRatio="none"><path fill="currentColor" d="M2 14Q96 -10 231 9Q244 12 234 14Q100 6 6 18Q0 18 2 14"/></svg>'''
page('index','Discover child-centred day care, preschool and primary learning at Chamomile Springs Academy in Kakamega. Enquire about 2026 admissions.',f'''
<section class="hero">
<img class="portrait" fetchpriority="high" src="assets/hero.webp" width="1942" height="809" alt="A smiling pupil with her pencil and notebook in class">
<div class="wrap"><a class="announcement" href="admissions.html">{icon("calendar")}2026 Admissions</a>
<h1>Where Every Child<br>Begins to <em>FLOW,</em><br><em>GROW</em> and <em>GLOW{underline}{rays}</em>.</h1>
<p>At Chamomile Springs Academy Kakamega, we nurture curious minds through child-centred learning, creative play and care.</p>
<div class="actions">{btn('admissions.html#enquiry','Apply for Admission','cap')}{btn('about.html','Explore Our School','book','outline')}</div>
</div>{wave}</section>
<section class="wrap section programmes-home"><div class="center">{eyebrow("Learning pathways")}<h2>Our Programmes</h2></div>
<div class="cards">{cards}</div></section>
<section class="tint"><div class="wrap split section"><div class="photo">{picture("garden")}</div><div>{eyebrow("School highlights")}<h2>Why choose Chamomile Springs Academy?</h2>
<p>Children notice small things, like the first leaf on a seedling. Our teachers build on that curiosity, giving each learner time to ask questions and try things for themselves.</p>
{checks(["Qualified teachers who put children at the centre of learning","Practical CBC activities and computer classes","Delicious, balanced meals"])}
{btn("about.html","Get to Know Us","","blue")}</div></div></section>
<section class="wrap split section"><div>{eyebrow("Life at school")}<h2>Room to learn and play</h2>
<p>Our learning environment extends beyond the classroom. An equipped play centre within the school compound gives children space to move, make friends and practise taking turns.</p>
{btn("learning.html","Explore Learning &amp; Activities","book","blue")}</div><div class="photo">{picture("play")}</div></section>'''+cta)
page('about','Meet Chamomile Springs Academy Kakamega, established in 2025. Learn about our motto, child-centred approach and commitment to young learners.',
intro('Established in 2025','About our school','Chamomile Springs Academy offers Professional Day Care, Preschool and Primary education in Kakamega.')+f'''
<section class="wrap section split"><div class="photo">{picture("computer",True)}</div>
<div>{eyebrow("Our approach")}<h2>We start with the child</h2>
<p>One child might talk through an idea. Another might draw it or build it with blocks. Child-centred learning gives both children a way to join in.</p>
<p>Our qualified teachers encourage children to explore, practise and share what they discover. We’re committed to helping each learner grow in confidence at their own pace.</p>
{btn("programmes.html","Our Programmes","book","blue")}</div></section>
<section class="tint"><div class="wrap section"><div class="center">{eyebrow("Our motto")}<h2>FLOW. GROW. GLOW.</h2></div>
<div class="values"><div>{icon("heart")}<h3>Flow</h3><p>Feel at ease, find a rhythm and follow a question wherever it leads.</p></div>
<div>{icon("sprout")}<h3>Grow</h3><p>Try a new skill, learn from mistakes and keep practising.</p></div>
<div>{icon("sun")}<h3>Glow</h3><p>Take pride in progress and share what you know with others.</p></div></div></div></section>
<section class="wrap section split statements"><div>{eyebrow("Suggested wording")}<h2>Our mission</h2><p>To nurture young learners through caring relationships, purposeful play and practical learning rooted in each child’s interests.</p></div>
<div>{eyebrow("Suggested wording")}<h2>Our vision</h2><p>A community in Kakamega where every child feels they belong and grows into a curious, confident learner.</p></div></section>'''+cta)

details=''
for slug,name,img,i,summary,detail,aim,activities in programmes:
    details+=f'''<section class="programme" id="{slug}"><div class="wrap section split">
    <div class="photo">{picture(img,slug=='day-care')}</div><div><h2>{name}</h2><p>{detail}</p>
    <h3>Learning objectives</h3><p>{aim}</p><h3>Activities to explore</h3><p>{activities}</p>
    {btn('admissions.html?programme='+slug+'#enquiry','Apply for Admission','cap')}</div></div></section>'''
page('programmes','Compare Professional Day Care, Preschool and Primary at Chamomile Springs Academy. Explore learning objectives and example activities.',
intro('Academics','Our programmes','Explore what your child could learn at each stage, from first discoveries to independent problem solving.')+
f'<nav class="jump wrap" aria-label="Jump to programme">{proglinks}</nav>'+details)

gallery=[
 ('reading','Classroom learning','Reading a story together gives children a chance to predict what happens next and explain why.'),
 ('computer','Computer classes','Finding letters on a keyboard and typing a familiar word can make the first steps with a computer feel manageable.'),
 ('art','Creative activities','A brush and a few colours let children show how they see the world. Talking about a picture helps them put their ideas into words.'),
 ('play','Outdoor play','Running and group games in the play centre help children practise balance, coordination and taking turns.'),
 ('garden','CBC activities','A simple task like comparing seedlings brings observation, counting and communication together.'),
 ('care','Child-centred development','When a child chooses how to build a tower, an adult can support them with a question, a new shape or time to try again.')]
tiles=''.join(f'''<button class="tile" aria-haspopup="dialog">{picture(k,j<3)}<span><strong>{title}</strong>{icon("expand")}</span><span>{body}</span></button>''' for j,(k,title,body) in enumerate(gallery))
page('learning','Explore computer classes, classroom learning, creative activities, outdoor play and CBC learning at Chamomile Springs Academy Kakamega.',
intro('School life','Learning &amp; activities','See how children can explore new skills in the classroom, at the computer and outdoors.')+f'''
<section class="wrap section"><h2>Activity gallery</h2><p>These illustrative images show examples of learning activities. Select a picture to enlarge it.</p>
<div class="cards gallery">{tiles}</div></section>
<dialog aria-labelledby="caption"><form method="dialog"><button aria-label="Close gallery">{icon("close")}</button></form>
<img alt=""><div class="viewer"><h2 id="caption"></h2><p></p><div class="controls"><button data-move="-1">Previous</button><span aria-live="polite"></span><button data-move="1">Next</button></div></div></dialog>'''+cta)

def form(admit=False):
    title='Admissions enquiry' if admit else 'Contact the school'
    def field(name,label,kind='text',autocomplete='off',required=True,limit=95,extra=''):
        attr='required' if required else ''
        if kind=='textarea':
            control=f'<textarea name="{name}" id="{name}" rows="4" maxlength="650" {attr}></textarea>'
        elif kind=='select':
            options=''.join(f'<option value="{slug}">{prog}</option>' for slug,prog,*_ in programmes)
            control=f'<select name="{name}" id="{name}" required><option value="">Select a programme</option>{options}</select>'
        else:
            control=f'<input id="{name}" name="{name}" type="{kind}" autocomplete="{autocomplete}" maxlength="{limit}" {attr}>'
        return f'<div class="field {extra}"><label for="{name}">{label}{" (optional)" if not required else ""}</label>{control}<span class="error" id="{name}-error"></span></div>'
    fields=field('name','Parent or guardian name' if admit else 'Your name',autocomplete='name',extra='wide')
    fields+=field('telephone','Telephone number','tel','tel',admit,22)+field('email','Email address','email','email',True,180)
    if admit: fields+=field('child','Child’s name')+field('programme','Programme of interest','select')
    fields+=field('message','Additional message' if admit else 'Message','textarea',required=not admit,extra='wide')
    return f'''<form class="enquiry" id="enquiry" data-kind="{"admissions" if admit else "contact"}" method="post">
    <h2>{title}</h2><p class="mode">Prepare an email here, then send it in your email app. Please leave out sensitive information.</p>
    <div class="fields">{fields}</div>
    <noscript>Please enable JavaScript or contact us at {mail}.</noscript>
    <button class="btn gold submit" type="submit" disabled>{icon("mail")}<span>Prepare Email</span></button>
    <p role="status" tabindex="-1" class="result"></p>
    <div class="draft" hidden><a class="btn blue launch" href="mailto:{email}">Open Email App</a>
    <details><summary>Send manually or copy message</summary><p>Send your message to {mail}</p>
    <textarea readonly aria-label="Email draft" rows="7"></textarea><button type="button" class="copy">Copy message</button><span role="status"></span></details></div></form>'''

page('admissions','Enquire about 2026 admissions to Professional Day Care, Preschool or Primary at Chamomile Springs Academy Kakamega.',
intro('Admissions','2026 admissions','Considering Chamomile Springs Academy for your child? Enquire about a place in Professional Day Care, Preschool or Primary.')+f'''
<section class="wrap section columns"><div>{eyebrow('Getting started')}<h2>How to apply</h2>
<ol class="steps"><li><h3>Choose a programme</h3><p>Compare <a href="programmes.html">our three programmes</a> or call us for help deciding which may suit your child.</p></li>
<li><h3>Send an enquiry</h3><p>Use the form to introduce your family and ask about availability. Include your preferred start date if you have one.</p></li>
<li><h3>Confirm the next steps</h3><p>Check eligibility, fees and required documents directly with the school. An enquiry does not reserve a place.</p></li></ol>
<div class="help"><strong>Prefer to speak with us?</strong>{tel}{btn(whatsapp,"Enquire on WhatsApp","chat","green")}</div></div>{form(True)}</section>''')
page('contact','Call 0116060044, email the academy or find us on Amalemba Airstrip Road opposite Township Primary in Kakamega.',
intro('Get in touch','Contact us','Ask about admissions, school life or arranging a visit to Chamomile Springs Academy.')+f'''
<section class="wrap section columns"><div>{eyebrow('Kakamega, Kenya')}<h2>Talk to our team</h2>
<div class="contacts">{tel}{mail}{btn(whatsapp,"Enquire on WhatsApp","chat","green")}</div>
<h3>Find us</h3><p>{address}.</p>
<a class="map" href="{maps}">{icon('pin')}Find Township Primary on Google Maps</a>
<p>Look for the academy opposite the school. Please call before visiting.</p></div>{form()}</section>''')
