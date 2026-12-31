# -*- coding: utf-8 -*-
"""Builds the redesigned chapter pages. All personal content is preserved verbatim."""
import pathlib

OUT = pathlib.Path(__file__).parent / 'pages'
OUT.mkdir(exist_ok=True)

HEAD = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__ · A Thousand Little Memories</title>
<link rel="stylesheet" href="../assets/fonts.css">
<link rel="stylesheet" href="../site.css">
</head>
<body data-page="__PAGE__">
<div class="scene"><div class="art"></div><div class="aurora"><i></i><i></i><i></i></div><div class="grain"></div><div class="vignette"></div></div>
<canvas id="fx"></canvas>
__EXTRA__
<main class="wrap __WRAPCLASS__">
'''

FOOT = '''
<div class="lightbox" id="lightbox"><button class="x" aria-label="Close image">✕</button><figure><img alt="Expanded photograph"><figcaption></figcaption></figure></div>
__PRESCRIPT__
<script src="../shared.js"></script>
</body>
</html>
'''

def lines(*rows):
    return '<h1 class="display lines">' + ''.join('<span class="ln"><span>%s</span></span>' % r for r in rows) + '</h1>'

def nav(prev, nxt, prevlabel, nxtlabel):
    s = '<nav class="chapter-nav" data-reveal>'
    if prev:
        s += '<button class="btn btn--ghost" data-next="%s">← %s</button>' % (prev, prevlabel)
    else:
        s += '<span></span>'
    s += '<span class="spacer"></span>'
    if nxt:
        s += '<button class="btn" data-next="%s">%s →</button>' % (nxt, nxtlabel)
    s += '</nav>'
    return s

def star(sid, style):
    return '<button class="hidden-star" data-star="%s" style="%s" aria-label="A hidden star" title="✦">✦</button>' % (sid, style)

def polaroid(src, alt, caption, credit=''):
    c = '<div class="credit">%s</div>' % credit if credit else ''
    return ('<figure class="polaroid" data-reveal="scale"><div class="ph"><img class="gallery-image" src="%s" alt="%s" loading="lazy"></div>'
            '<figcaption class="caption">%s</figcaption>%s</figure>') % (src, alt, caption, c)

def ph_slot(icon, label, sub, caption):
    return ('<figure class="polaroid" data-reveal="scale"><div class="ph-slot"><span class="ico">%s</span>'
            '<span class="lbl">%s</span><span class="sub">%s</span></div>'
            '<figcaption class="caption">%s</figcaption></figure>') % (icon, label, sub, caption)

P = {}

# ---------------------------------------------------------------- HOME
P['home'] = dict(title='Home', extra='', wrap='', body='''
<div class="ghost-num">✦</div>
''' + star('s-home', 'right:6%;top:120px') + '''
<header class="center mxnarrow">
  <div class="eyebrow" data-reveal>Welcome to your little museum</div>
  ''' + lines('A story made', 'of <em>little things.</em>') + '''
  <p class="lede" data-reveal style="--d:.15s;margin-inline:auto">Some memories are big. Some are tiny, random, and probably make no sense to anyone else. Those are the ones this place is made for.</p>
</header>
<div class="rule"></div>
<div class="plate plate--seal" data-reveal>
  <div class="kicker">A note before you explore</div>
  <p>This isn't meant to be a perfect timeline or a collection of grand moments. It's a little corner for the jokes, the conversations, the random days, the things you love, and the small details that make a friendship feel like itself.</p>
  <p class="hand">Take your time. There are little surprises tucked around.</p>
</div>

<section class="section">
  <div class="kicker" data-reveal>The chapters</div>
  <h2 class="h2" data-reveal>Wander in any order.</h2>
  <div class="grid grid--3" style="margin-top:30px">
    <article class="plate" data-reveal style="--d:0s">
      <span class="chip">01 · the beginning</span>
      <h3 class="h3" style="margin-top:16px">Our memories</h3>
      <p class="body" style="font-size:14px">A few moments from trips, projects, corridors and all the in-between bits.</p>
      <div class="btnrow"><button class="btn" data-next="memories">Open chapter</button></div>
    </article>
    <article class="plate" data-reveal style="--d:.12s">
      <span class="chip">02 · the chaos</span>
      <h3 class="h3" style="margin-top:16px">The randomness museum</h3>
      <p class="body" style="font-size:14px">Accidental comedy, iconic typos, time checks and tiny arguments.</p>
      <div class="btnrow"><button class="btn" data-next="randomness">Enter museum</button></div>
    </article>
    <article class="plate" data-reveal style="--d:.24s">
      <span class="chip">03 · the person</span>
      <h3 class="h3" style="margin-top:16px">Her little world</h3>
      <p class="body" style="font-size:14px">A gallery for Sahej, plus the moon, racing, movies, characters and Boxer.</p>
      <div class="btnrow"><button class="btn" data-next="sahej">Explore galleries</button></div>
    </article>
  </div>
  <p class="smallprint" data-reveal style="margin-top:22px">A little digital scrapbook for a very real friendship. Built with care, one page at a time.</p>
</section>

<section class="section">
  <div class="kicker" data-reveal>A small guide before you begin</div>
  <h2 class="h2" data-reveal>There is no right order.</h2>
  <p class="body" data-reveal>You can wander through this scrapbook however you like. Follow the chapters, jump straight to a gallery, open a random note, or spend a little extra time on the pages that make you smile. It is not a test, and there is no finish line.</p>
  <p class="body" data-reveal>Some pages are about things that happened. Some are about things you love. Some are simply here because they felt like they belonged in a little corner made for you. The point was never to make a perfect record of everything. It was to collect a few pieces of our friendship and give them somewhere to live.</p>
  <p class="hand" data-reveal style="margin-top:18px">Take your time. This little world is yours to explore. ♡</p>
</section>
''' + nav(None, 'memories', '', 'Begin: Our Memories'))

# ---------------------------------------------------------------- MEMORIES
P['memories'] = dict(title='Our Memories', extra='', wrap='', body='''
<div class="ghost-num">01</div>
''' + star('s-memories', 'left:3%;bottom:200px') + '''
<header>
  <div class="eyebrow" data-reveal>Chapter 01 · The Timeline</div>
  ''' + lines('A thousand', 'little <em>memories.</em>') + '''
  <p class="lede" data-reveal style="--d:.15s">Not every memory needs a date stamped on it. Some just deserve a little space.</p>
</header>
<div class="rule"></div>
<div class="spine">
  <div class="node" data-reveal="left"><span class="kicker">Kandaghat · The school trip</span><h3 class="h3">The hidden scenic spot</h3><p>That little place with the beautiful view you wanted to show me. The search, the small disagreement when we couldn't find each other, and eventually getting to see it together with the others. A tiny trip memory that stayed.</p></div>
  <div class="node" data-reveal="left" style="--d:.05s"><span class="kicker">The Vikasit Bharat Project</span><h3 class="h3">Project days</h3><p>Working on the project with the group, then continuing the work at Kabir's house. I was late and only there for about an hour, but it's still one of those specific little snapshots from that time.</p></div>
  <div class="node" data-reveal="left" style="--d:.1s"><span class="kicker">The everyday episodes</span><h3 class="h3">Corridor conversations</h3><p>The random chats in between everything else. Nothing dramatic needed — just the kind of ordinary moments that quietly become part of the story.</p></div>
  <div class="node" data-reveal="left" style="--d:.15s"><span class="kicker">The friendship gets closer</span><h3 class="h3">More conversations, more trust</h3><p>Somewhere along the way, talking became easier. From random updates to proper conversations, from jokes to things that actually mattered. I'm grateful for that.</p></div>
  <div class="node" data-reveal="left" style="--d:.2s"><span class="kicker">Still adding to it</span><h3 class="h3">And all the moments still waiting</h3><p>There are memories that don't fit into a neat paragraph — and plenty of new ones we haven't made yet.</p></div>
</div>

<section class="section">
  <div class="kicker" data-reveal>Frames still developing</div>
  <h2 class="h2" data-reveal>Space for the next ones.</h2>
  <p class="body" data-reveal>A couple of empty frames, kept ready for the memories we haven't made yet. Your photographs will live here.</p>
  <div class="gallery" style="grid-template-columns:repeat(2,1fr);max-width:620px">
    ''' + ph_slot('✦', 'Photo coming soon', 'A future adventure together', 'The next little memory.') + '''
    ''' + ph_slot('✧', 'Photo coming soon', 'Another ordinary, perfect day', 'A frame worth keeping.') + '''
  </div>
</section>

<section class="section">
  <div class="kicker" data-reveal>A note from the archivist</div>
  <h2 class="h2" data-reveal>The ordinary bits count, too.</h2>
  <p class="body" data-reveal>When I think about memories, I don't only think about the big events. I think about the small scenes that would probably look unimportant to anyone else: being on a school trip, trying to find a place, talking between classes, or carrying on with a project even when the day doesn't go exactly to plan.</p>
  <p class="body" data-reveal>The Kandaghat trip is one of those memories because it has a little bit of everything: a place you wanted to show me, the confusion of not finding each other, a tiny disagreement, and then finally getting to see the view together with the others. It is such a specific little story, which is exactly why it belongs here.</p>
  <p class="body" data-reveal>And then there are the project days and corridor conversations. They don't need dramatic endings or perfect photographs. They are reminders that a friendship is also built in the spaces between the big moments.</p>
  <p class="body" data-reveal>This timeline is deliberately unfinished. There are plenty of blank spaces because the story is still happening. Maybe, a year from now, we'll look back and realise that some completely normal day became another favourite memory.</p>
  <div class="plate" data-reveal style="margin-top:30px"><p>Maybe the best part isn't one specific memory. It's that there are so many small ones that I can pick almost any ordinary day and find something worth keeping.</p></div>
</section>
''' + nav('home', 'randomness', 'Home', 'Next: The Randomness Museum'))

# ---------------------------------------------------------------- RANDOMNESS
exhibits = [
    ('001', 'The foil-paper incident', 'That accidental foil-paper ball moment in 9th. A completely normal school day, apparently.', 'Somehow, even the random accidents became lore. 😭'),
    ('002', 'Sahej Kaur Heema', 'The legendary board-exam name upgrade.', 'Cheema? Never heard of her. Heema has entered the chat.'),
    ('003', "Ma'am… not aunty", 'When I called your mom “ma\'am” instead of “aunty”.', 'Respectful? Yes. Slightly too formal? Also yes.'),
    ('004', 'The 4:44 alert', '4 + 4 + 4 = 12. Oyeee timeee.', 'An elite time-check system. No further explanation required.'),
    ('005', 'The Kimi era', "One moment it's a normal conversation, the next it's another Kimi update.", 'Car number 12 has its own permanent museum wing now. 🏁'),
    ('006', 'Little tiny fights', 'Sometimes the smallest things somehow become the biggest debate.', 'And then, eventually, we move on to the next random topic.'),
]
ex_html = ''.join(
    '<article class="exhibit" data-reveal style="--d:%.2fs"><span class="no">Exhibit %s</span><h3 class="h3" style="margin-top:6px">%s</h3><p class="body" style="font-size:14px">%s</p><div class="reveal-note">%s</div><button class="btn flip">Reveal note</button></article>' % (i*0.08, no, t, p, r)
    for i, (no, t, p, r) in enumerate(exhibits)
)
P['randomness'] = dict(title='The Randomness Museum', extra='', wrap='', body='''
<div class="ghost-num">02</div>
''' + star('s-randomness', 'right:8%;bottom:160px') + '''
<header>
  <div class="eyebrow" data-reveal>Chapter 02 · The Randomness Museum</div>
  ''' + lines('Exhibits in', 'unnecessary <em>chaos.</em>') + '''
  <p class="lede" data-reveal style="--d:.15s">A very serious museum dedicated to things that absolutely did not need to become this memorable.</p>
</header>
<div class="rule"></div>
<div class="grid grid--3">''' + ex_html + '''</div>

<section class="section">
  <div class="plate" data-reveal>
    <div class="kicker">Mini game · Guess the memory</div>
    <h2 class="h2">Which exhibit is this?</h2>
    <p class="body">“4 + 4 + 4 = 12” — what does this remind us of?</p>
    <div class="quiz">
      <div class="opts">
        <button class="opt" data-answer="no">A maths test</button>
        <button class="opt" data-answer="yes">The 4:44 time check</button>
        <button class="opt" data-answer="no">A lunch break</button>
      </div>
      <div class="result" id="quizResult"></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="kicker" data-reveal>The museum's official statement</div>
  <h2 class="h2" data-reveal>None of this was planned.</h2>
  <p class="body" data-reveal>Every friendship seems to develop its own collection of references: a sentence that refuses to die, a tiny incident that gets remembered forever, or a joke that makes absolutely no sense without the full backstory. This is our very unofficial archive of that kind of nonsense.</p>
  <p class="body" data-reveal>The best part is how ordinary some of these moments were at first. A bit of foil paper. One spectacular spelling upgrade. A very formal way of addressing someone's mum. A time on the clock that somehow became an event. And now they have permanent museum status.</p>
  <p class="body" data-reveal>Some exhibits may be brought up again at completely unnecessary moments. Some may cause immediate laughter. The museum accepts no responsibility for spontaneous flashbacks, dramatic retellings, or the phrase “remember when…?” appearing out of nowhere.</p>
  <p class="hand" data-reveal style="margin-top:18px">Please enjoy the exhibits. Please do not attempt to make them make sense. 😭</p>
</section>
''' + nav('memories', 'little-things', 'Our Memories', 'Next: The Little Things'))

# ---------------------------------------------------------------- LITTLE THINGS
envs = [
    ('Open when your day feels long', "One day doesn't get to define the whole week. Take a breath, find one small thing that makes you happy, and remember that you deserve good days too."),
    ('Open when you need a laugh', "Remember: Sahej Kaur Heema. That's the whole message. 😭"),
    ('Open when you miss the random talks', 'There are always more things to talk about. The topic can be important, completely pointless, or somewhere in between.'),
    ('Open when you need a reminder', "You're appreciated. Your effort, your humour, your honesty, and the little things you do don't go unnoticed."),
]
env_html = ''.join(
    '<div class="env" data-reveal style="--d:%.2fs"><div class="body"><div class="flap"></div><div class="seal">✦</div><div class="label">%s</div><div class="letter">%s</div></div></div>' % (i*0.1, t, b)
    for i, (t, b) in enumerate(envs)
)
jar_notes = ["You make ordinary conversations feel less ordinary.", "Your random sense of humour deserves its own award.", "You are allowed to take up space and be fully yourself.", "Some of the best memories are the ones we never planned.", "Your honesty and trust mean a lot.", "Never underestimate the power of a perfectly timed “oyeee”."]
import json
P['little-things'] = dict(title='The Little Things That Matter', extra='', wrap='', prescript='<script>window.__jarNotes=%s;</script>' % json.dumps(jar_notes, ensure_ascii=False), body='''
<div class="ghost-num">03</div>
<header>
  <div class="eyebrow" data-reveal>Chapter 03 · The Little Things That Matter</div>
  ''' + lines('The things that', 'make it <em>special.</em>') + '''
  <p class="lede" data-reveal style="--d:.15s">Not every important thing is loud. Sometimes it's the small, consistent things.</p>
</header>
<div class="rule"></div>
<div class="plate plate--seal" data-reveal>
  <p>I'm grateful for the late-night conversations, the random updates, the songs that match a mood, the laughter that comes out of nowhere, and the fact that I can talk to you about almost anything without feeling judged.</p>
  <p>I appreciate the trust, the honesty, the humour, and the way even a completely ordinary conversation can turn into something memorable.</p>
  <p class="hand">The little things count. A lot.</p>
</div>

<section class="section">
  <div class="kicker" data-reveal>Open when…</div>
  <h2 class="h2" data-reveal>A few tiny reminders</h2>
  <p class="body" data-reveal>Tap an envelope to open it. Each one holds a little note for a particular kind of day.</p>
  <div class="envs">''' + env_html + '''</div>
</section>

<section class="section">
  <div class="plate" data-reveal>
    <div class="kicker">The memory jar</div>
    <h2 class="h2">Pick a little note.</h2>
    <p class="body">Tap the jar and let it choose a random reminder.</p>
    <div class="jar-wrap">
      <div class="jar" role="button" tabindex="0" aria-label="Pick a note from the memory jar">
        <svg viewBox="0 0 150 190">
          <rect class="lid" x="40" y="14" width="70" height="20" rx="5"/>
          <path class="glass" d="M44 34 h62 v18 q14 10 14 34 v78 q0 18 -18 18 h-54 q-18 0 -18 -18 v-78 q0 -24 14 -34 z"/>
          <rect class="paper" x="58" y="120" width="34" height="22" rx="3" transform="rotate(-8 75 131)"/>
          <rect class="paper" x="62" y="96" width="30" height="20" rx="3" transform="rotate(6 77 106)"/>
          <rect class="paper" x="56" y="140" width="36" height="20" rx="3" transform="rotate(3 74 150)"/>
        </svg>
      </div>
      <div class="jar-out" id="jarOutput">A little note is waiting here…</div>
    </div>
    <div class="btnrow"><button class="btn" id="drawNote">✦ Pick a note</button></div>
  </div>
</section>

<section class="section">
  <div class="kicker" data-reveal>The part that is harder to put into words</div>
  <h2 class="h2" data-reveal>A friendship is made of little things.</h2>
  <p class="body" data-reveal>It is easy to notice the big occasions, but I think a lot of the meaning lives in the everyday things. Having someone you can message without needing a special reason. Being able to switch from a serious conversation to the most random topic in existence. Sharing a song, an update, a thought, or something that made you laugh.</p>
  <p class="body" data-reveal>I appreciate that our conversations can be about almost anything. They don't have to be perfectly organised or especially interesting. Sometimes the topic is important; sometimes it is completely pointless. Both kinds have their place, and both can make an ordinary day feel less ordinary.</p>
  <p class="body" data-reveal>I also appreciate the trust that comes with being able to speak honestly. It matters to have someone who listens, who can be real, and who doesn't make every conversation feel like you have to choose the perfect words.</p>
  <p class="body" data-reveal>So this page is a reminder that the little things aren't actually little. The check-ins, the jokes, the honesty, the music, the random updates and the moments of understanding all add up. They are part of what makes this friendship ours.</p>
</section>
''' + nav('randomness', 'sahej', 'The Randomness Museum', 'Next: Her Little World'))

# ---------------------------------------------------------------- LETTER
P['letter'] = dict(title='A Few Words For You', extra='', wrap='', body='''
<div class="ghost-num">04</div>
<header class="center mxnarrow">
  <div class="eyebrow" data-reveal>Chapter 04 · A Few Words For You</div>
  ''' + lines('A little letter,', 'just for <em>you.</em>') + '''
  <p class="lede" data-reveal style="--d:.15s;margin-inline:auto">No big speech. Just a few things I wanted you to know.</p>
</header>
<div class="rule"></div>
<article class="letter-paper" data-reveal="scale">
  <div class="kicker">Dear Sahej,</div>
  <p class="drop">I don't think every friendship needs a perfect description. Sometimes it is enough to know that there's someone you can talk to about almost anything, someone who can make you laugh over the most random things, and someone whose presence makes an ordinary day feel a little different.</p>
  <p>I'm genuinely grateful that we got closer. I appreciate the trust, the honesty, the conversations, the jokes, the little disagreements, and all the random moments that somehow became memories.</p>
  <p>I hope you keep finding things that make you excited — good music, good food, new places, beautiful skies, races worth cheering for, and plenty of reasons to smile. I hope this next year is kind to you and brings you more of the things you love.</p>
  <p>Thank you for being you, and for being an important part of my life. Here's to more laughs, more random talks, more little adventures, and a thousand more memories waiting to happen.</p>
  <p class="sign">With lots of appreciation,<br>Daleep ♡</p>
  <div class="wax">✦</div>
</article>

<section class="section mxnarrow">
  <div class="kicker" data-reveal>A little more, before you go</div>
  <h2 class="h2" data-reveal>And I mean every word.</h2>
  <p class="body" data-reveal>I know this website is full of galleries, jokes, little interactive things and references that probably make sense only to us. But underneath all of that, the reason I wanted to make it was simple: I wanted to put some appreciation into something you could actually open and explore.</p>
  <p class="body" data-reveal>A message can be sent in a few seconds, but I wanted to make something that took a little more thought. Something with separate corners for the things you enjoy, a place for a few memories, and a letter that says the part that sometimes gets lost between all the jokes.</p>
  <p class="body" data-reveal>I'm glad our friendship became what it is. I hope you know that your place in it is appreciated, not because every day has to be exciting, but because even the ordinary conversations and little moments have become things I value.</p>
  <p class="hand" data-reveal style="margin-top:18px">Thank you for being part of my story, too. ♡</p>
</section>
''' + nav('boxer', 'finale', "Boxer's Corner", 'One last chapter'))

# ---------------------------------------------------------------- SAHEJ
sahej_photos = [
    ('../assets/sahej-bouquet.webp', 'Sahej in a brown sweater vest holding flowers', 'A little moment, kept.'),
    ('../assets/sahej-outdoors.webp', 'Sahej outdoors in a striped shirt and blue skirt', 'A sunny-day chapter.'),
    ('../assets/sahej-cafe.webp', 'Sahej sitting at a cafe table', 'Caught being Sahej.'),
    ('../assets/sahej-yellow.webp', 'Sahej in a yellow traditional outfit', 'A favourite little frame.'),
]
P['sahej'] = dict(title="Sahej's Gallery", extra='', wrap='', body='''
<div class="ghost-num">05</div>
<header class="center mxnarrow">
  <div class="eyebrow" data-reveal>Chapter 05 · A Gallery for Sahej</div>
  ''' + lines('Her Little <em>World</em>') + '''
  <p class="lede" data-reveal style="--d:.15s;margin-inline:auto">Because this story would not feel complete without the person at its centre.</p>
</header>
<div class="rule"></div>
<div class="plate plate--seal" data-reveal>
  <p>Four little frames from the person this whole scrapbook is for. No big explanation needed — just a gallery that belongs to you.</p>
  <p class="hand">A little space, just for Sahej. ♡</p>
</div>
<div class="gallery gallery--4">
''' + ''.join(polaroid(*p) for p in sahej_photos) + '''
''' + ph_slot('♡', 'One more frame', 'A favourite photo of you', 'Always room for one more.') + '''
</div>
<p class="smallprint" data-reveal>Tap any photograph to see it larger.</p>

<section class="section">
  <div class="kicker" data-reveal>The person at the centre of this scrapbook</div>
  <h2 class="h2" data-reveal>A few frames, a whole lot of personality.</h2>
  <p class="body" data-reveal>This page doesn't need a long explanation for every photograph. Sometimes a picture is simply a picture worth keeping. These four frames are here because this scrapbook would feel incomplete without a little space dedicated to you.</p>
  <p class="body" data-reveal>I wanted this gallery to feel like a page in an old album: simple, warm, and full of little moments. No ranking, no grand captions, and definitely no pressure to look at them in any particular way. Just four photographs, each getting its own little place in the story.</p>
  <p class="body" data-reveal>And beyond the frames, the person they belong to is the reason this whole project exists: someone funny, someone I trust, someone I can talk to about all sorts of things, and someone whose friendship I genuinely appreciate.</p>
  <p class="hand" data-reveal style="margin-top:18px">A little gallery for you, because you deserve a page of your own. ♡</p>
</section>
''' + nav('little-things', 'moon', 'The Little Things', 'Next: Moon World'))

# ---------------------------------------------------------------- MOON
moon_photos = [
    ('../assets/moon-crescent.webp', 'A crescent moon in the evening sky', 'The quiet kind of magic.'),
    ('../assets/moon-lights.webp', 'Warm lights crossing the night sky', 'Little lights, big sky.'),
    ('../assets/moon-full.webp', 'A glowing full moon', 'A moon worth keeping.'),
]
P['moon'] = dict(title='Her Little Moon World', extra='<div class="moon-orb" aria-hidden="true"></div>', wrap='', body='''
''' + star('s-moon', 'left:5%;top:150px') + '''
<header class="center mxnarrow">
  <div class="eyebrow" data-reveal>Chapter 06 · Moonlight Archive</div>
  ''' + lines('Her Little', '<em>Moon World</em>') + '''
  <p class="lede" data-reveal style="--d:.15s;margin-inline:auto">Three little pieces of the sky, captured by Sahej herself.</p>
</header>
<div class="rule"></div>
<div class="plate" data-reveal>
  <p>Some people look up and keep scrolling. Some people stop, notice the moon, and save the moment. This little corner is for the sky through your camera.</p>
</div>
<div class="gallery">
''' + ''.join(polaroid(*p) for p in moon_photos) + '''
</div>
<p class="smallprint" data-reveal>Tap any photograph to see it larger.</p>

<section class="section">
  <div class="kicker" data-reveal>A little pause under the same sky</div>
  <h2 class="h2" data-reveal>Some moments are worth looking up for.</h2>
  <p class="body" data-reveal>There is something lovely about noticing the moon and deciding to keep the moment. It is always up there, but it never looks exactly the same from one evening to another. Sometimes it is bright and clear; sometimes it is only a small detail in a much bigger sky.</p>
  <p class="body" data-reveal>These photographs are yours, which makes this page feel especially personal. They are not just pictures of the moon; they are little moments you noticed and chose to capture. I like that this gallery is quiet compared with the louder, more chaotic pages in this scrapbook.</p>
  <p class="body" data-reveal>So take a second here. Look through the photographs, open them up, and enjoy this small pocket of calm. A little moonlight, a little space to breathe, and a reminder that beautiful things can be found in ordinary evenings.</p>
  <p class="hand" data-reveal style="margin-top:18px">Keep looking up. 🌙</p>
</section>
''' + nav('sahej', 'kimi', "Sahej's Gallery", 'Next: The Kimi Era'))

# ---------------------------------------------------------------- KIMI
kimi_photos = [
    ('../assets/kimi-racing.webp', 'Kimi Antonelli in racing overalls', 'The #12 era.'),
    ('../assets/kimi-portrait-1.webp', 'Kimi Antonelli portrait', 'Main character energy.'),
    ('../assets/kimi-portrait-2.webp', 'Kimi Antonelli black and white portrait', 'A little paddock archive.'),
    ('../assets/kimi-portrait-3.webp', 'Kimi Antonelli editorial portrait', 'Obviously, one more Kimi page.'),
]
P['kimi'] = dict(title='The Kimi Antonelli Era', extra='<div class="race-no" aria-hidden="true"><b>12</b></div>', wrap='', body='''
<header>
  <div class="eyebrow" data-reveal>Chapter 07 · Pit Lane Archive</div>
  ''' + lines('The Kimi', 'Antonelli <em>Era</em>') + '''
  <p class="lede" data-reveal style="--d:.15s">A dedicated little corner for car number 12 and the newest obsession.</p>
  <div class="telemetry" data-reveal style="--d:.25s">
    <span class="t">Car <b>#12</b></span><span class="t">Team <b>Mercedes</b></span><span class="t">Status <b>Obsessed</b></span><span class="t">Time check <b>4:44</b></span>
  </div>
</header>
<div class="checker" data-reveal></div>
<div class="plate" data-reveal>
  <p>Official museum notice: Kimi content levels may be high. This section is not responsible for sudden “look at this edit” messages or 4:44 time checks.</p>
  <p class="hand">Forza #12. 🏁</p>
</div>
<div class="gallery gallery--4">
''' + ''.join(polaroid(*p) for p in kimi_photos) + '''
</div>
<p class="smallprint" data-reveal>Tap any photograph to see it larger.</p>

<section class="section">
  <div class="kicker" data-reveal>Team radio: the obsession is official</div>
  <h2 class="h2" data-reveal>One number. A surprising amount of excitement.</h2>
  <p class="body" data-reveal>Every good museum needs a special wing, and this one is obviously dedicated to car number 12. The Kimi Antonelli era has earned its own page because apparently a normal conversation can turn into a racing update at any moment—and honestly, that is part of the fun.</p>
  <p class="body" data-reveal>There is the excitement of a race weekend, the edits that find their way onto your feed, and the little moments that become instant conversation material. Then there is 4:44: a perfectly ordinary time that has somehow become an elite notification system. Four plus four plus four equals twelve. Oyeee timeee.</p>
  <p class="body" data-reveal>This page is a playful tribute to that enthusiasm. May there be more exciting races, more reasons to cheer, and many more extremely important time checks. The museum staff would like to remind visitors that the number 12 is not to be taken lightly.</p>
  <p class="hand" data-reveal style="margin-top:18px">Forza #12. 🏁</p>
</section>
''' + nav('moon', 'tom', 'Moon World', 'Next: Mission Tom Cruise'))

# ---------------------------------------------------------------- TOM
tom_photos = [
    ('https://upload.wikimedia.org/wikipedia/commons/thumb/d/d4/Tom_Cruise_during_the_2025_Cannes_Film_Festival_01.jpg/960px-Tom_Cruise_during_the_2025_Cannes_Film_Festival_01.jpg', 'Tom Cruise at the 2025 Cannes photocall', 'A little Mission: Impossible moment.', '<a href="https://commons.wikimedia.org/wiki/File:Tom_Cruise_during_the_2025_Cannes_Film_Festival_01.jpg" target="_blank" rel="noopener">Photo credit: Gabriel Hutchinson / WikiPortraits · CC BY-SA 4.0</a>'),
    ('https://thumb.wikimedia.org/wikipedia/commons/thumb/d/de/Tom_Cruise_during_the_2025_Cannes_Film_Festival_12.jpg/960px-Tom_Cruise_during_the_2025_Cannes_Film_Festival_12.jpg', 'Tom Cruise at the 2025 Cannes photocall', 'The cinematic files.', '<a href="https://commons.wikimedia.org/wiki/File:Tom_Cruise_during_the_2025_Cannes_Film_Festival_12.jpg" target="_blank" rel="noopener">Photo credit: Gabriel Hutchinson / WikiPortraits · CC BY-SA 4.0</a>'),
    ('https://upload.wikimedia.org/wikipedia/commons/thumb/2/24/Tom_Cruise_by_Gage_Skidmore.jpg/960px-Tom_Cruise_by_Gage_Skidmore.jpg', 'Tom Cruise at San Diego Comic-Con in 2013', 'One more frame for the archive.', '<a href="https://commons.wikimedia.org/wiki/File:Tom_Cruise_by_Gage_Skidmore.jpg" target="_blank" rel="noopener">Photo credit: Gage Skidmore · CC BY-SA 3.0</a>'),
]
P['tom'] = dict(title='Mission: Tom Cruise', extra='', wrap='', body='''
<header class="center mxnarrow">
  <div class="eyebrow" data-reveal>Chapter 08 · Cinema Files</div>
  ''' + lines('Mission:', '<em>Tom Cruise</em>') + '''
  <p class="lede" data-reveal style="--d:.15s;margin-inline:auto">A little cinematic corner for the one and only Tom Cruise.</p>
</header>
<div class="filmstrip" data-reveal></div>
<div class="gallery">
''' + ''.join(polaroid(*p) for p in tom_photos) + '''
</div>
<p class="smallprint" data-reveal>Images are linked from Wikimedia Commons. Credits and licence details are attached to each image.</p>

<section class="section">
  <div class="kicker" data-reveal>A cinematic intermission</div>
  <h2 class="h2" data-reveal>Cue the dramatic soundtrack.</h2>
  <p class="body" data-reveal>Some people have a favourite actor. Some people have a whole cinematic universe in their favourites folder. This little archive is a nod to your Tom Cruise appreciation, with a few frames that deserve their own dramatic entrance.</p>
  <p class="body" data-reveal>The best thing about a dedicated movie-star page is that it can be a little extra without needing to explain itself. A film-strip feel, a few carefully chosen photographs, and the general atmosphere of a scene that is about to become much more dramatic than it needs to be.</p>
  <p class="body" data-reveal>Consider this a tiny cinema lobby inside the scrapbook. Take a look through the frames, enjoy the movie-star energy, and then continue exploring. No tickets required; the only rule is that every great archive deserves a sequel.</p>
</section>
''' + nav('kimi', 'damon', 'The Kimi Era', 'Next: The Damon Files'))

# ---------------------------------------------------------------- DAMON
damon_photos = [
    ('https://upload.wikimedia.org/wikipedia/commons/9/95/Ian_Somerhalder_by_Gage_Skidmore.jpg', 'Ian Somerhalder portrait', 'The face behind the files.', '<a href="https://commons.wikimedia.org/wiki/File:Ian_Somerhalder_by_Gage_Skidmore.jpg" target="_blank" rel="noopener">Photo credit: Gage Skidmore · CC BY-SA 3.0</a>'),
    ('https://upload.wikimedia.org/wikipedia/commons/9/92/Ian_Somerhalder_by_Gage_Skidmore_5.jpg', 'Ian Somerhalder at San Diego Comic-Con 2015', 'A little convention-era archive.', '<a href="https://commons.wikimedia.org/wiki/File:Ian_Somerhalder_by_Gage_Skidmore_5.jpg" target="_blank" rel="noopener">Photo credit: Gage Skidmore · CC BY-SA 3.0</a>'),
    ('https://upload.wikimedia.org/wikipedia/commons/5/55/Ian_Somerhalder.jpg', 'Ian Somerhalder at Collectormania 2006', 'One more from the files.', '<a href="https://commons.wikimedia.org/wiki/File:Ian_Somerhalder.jpg" target="_blank" rel="noopener">Photo credit: Emz M / Ema Martins · CC BY 2.0</a>'),
]
P['damon'] = dict(title='The Damon Salvatore Files', extra='', wrap='', body='''
<header>
  <div class="eyebrow" data-reveal>Chapter 09 · Character Archive</div>
  ''' + lines('The Damon', 'Salvatore <em>Files</em>') + '''
  <p class="lede" data-reveal style="--d:.15s">A dark little corner dedicated to Damon Salvatore — and Ian Somerhalder.</p>
</header>
<div class="rule"></div>
<div class="dossier" data-reveal>
  <div class="stamp">Case File №1864</div>
  <div class="kicker">Restricted character file</div>
  <p class="body" style="margin-top:10px">Subject: Damon Salvatore. Portrayed by Ian Somerhalder. Status: permanently archived. A few photographs, a little atmosphere, and enough mystery to belong in a completely different story.</p>
</div>
<div class="gallery">
''' + ''.join(polaroid(*p) for p in damon_photos) + '''
</div>
<p class="smallprint" data-reveal>Images are linked from Wikimedia Commons. Credits and licence details are attached to each image.</p>

<section class="section">
  <div class="kicker" data-reveal>Restricted character file</div>
  <h2 class="h2" data-reveal>A little mystery never hurt the aesthetic.</h2>
  <p class="body" data-reveal>This corner is dedicated to Damon Salvatore and the unmistakable screen presence of Ian Somerhalder. It gets its own darker little archive because not every page in a scrapbook has to be warm cream and golden light.</p>
  <p class="body" data-reveal>Think of this as a character-file page: a few photographs, a little atmosphere, and enough mystery to make it feel like it belongs in a completely different story. The burgundy and midnight tones are intentional. The dramatic entrance is also intentional.</p>
  <p class="body" data-reveal>Enjoy the gallery, inspect the files, and then return to the main scrapbook whenever you're ready. The archive is now officially open. ♡</p>
</section>
''' + nav('tom', 'boxer', 'Mission Tom Cruise', "Next: Boxer's Corner"))

# ---------------------------------------------------------------- BOXER
boxer_photos = [
    ('../assets/boxer-sweater.webp', 'Boxer in a red and navy sweater outdoors', 'The little outdoor star.'),
    ('../assets/boxer-sofa.webp', 'Boxer resting on a sofa by a window', 'Window-side nap expert.'),
    ('../assets/boxer-bed.webp', 'Boxer resting on a soft bed', 'Professional comfort tester.'),
    ('../assets/boxer-blue-coat.webp', 'Boxer in a blue coat on a patterned rug', 'A very important guest.'),
]
P['boxer'] = dict(title="Boxer's Little Corner", extra='', wrap='', body='''
<div class="ghost-num">10</div>
''' + star('s-boxer', 'right:6%;top:140px') + '''
<header class="center mxnarrow">
  <div class="eyebrow" data-reveal>Chapter 10 · Paw Print Archive</div>
  ''' + lines("Boxer's Little <em>Corner</em>") + '''
  <p class="lede" data-reveal style="--d:.15s;margin-inline:auto">A warm little gallery for Boxer, the very important four-legged member of this story.</p>
</header>
<div class="paws" data-reveal><span>🐾</span><span>🐾</span><span>🐾</span><span>🐾</span><span>🐾</span></div>
<div class="plate plate--seal" data-reveal>
  <p>Official duties include looking adorable, claiming the comfiest spots, and making every room feel a little more alive.</p>
  <p class="hand">Boxer gets the VIP treatment. 🐾</p>
</div>
<div class="gallery gallery--4">
''' + ''.join(polaroid(*p) for p in boxer_photos) + '''
''' + ph_slot('🐾', 'One more paw', 'Another favourite of Boxer', 'VIP gallery, always growing.') + '''
</div>
<p class="smallprint" data-reveal>Tap any photograph to see it larger.</p>

<section class="section">
  <div class="kicker" data-reveal>A very important member of the household</div>
  <h2 class="h2" data-reveal>Four paws. Main-character privileges.</h2>
  <p class="body" data-reveal>No scrapbook would be complete without a page for Boxer. This corner is reserved for the extremely important work of being adorable, finding the comfortable spot, supervising the room, and generally making everyday life a little better.</p>
  <p class="body" data-reveal>The photographs capture a few different little looks: cosy moments indoors, a window-side pause, and an outdoor appearance. Each one gets a place in the gallery because pets have a way of becoming part of the memories without even trying.</p>
  <p class="body" data-reveal>There are no complicated captions here. Boxer has already done the hard work by showing up and being the star of the page. Please give this very important guest the appreciation deserved.</p>
  <p class="hand" data-reveal style="margin-top:18px">Official status: extremely good boy. 🐾</p>
</section>
''' + nav('damon', 'letter', 'The Damon Files', 'Next: A Few Words'))

# ---------------------------------------------------------------- FINALE
P['finale'] = dict(title='Happy New Year', extra='<div class="year-ghost" aria-hidden="true">2027</div>', wrap='center', body='''
<header class="mxnarrow">
  <div class="eyebrow" data-reveal>Chapter 11 · The Next Page</div>
  ''' + lines("Here's to", 'another <em>year.</em>') + '''
  <p class="lede" data-reveal style="--d:.15s;margin-inline:auto">More laughter. More little adventures. More conversations that go in absolutely no direction. And a thousand more reasons to smile.</p>
</header>
<div class="rule" style="max-width:320px;margin-inline:auto"></div>
<div class="plate plate--seal mxnarrow" data-reveal style="text-align:left">
  <div class="kicker">Happy New Year, Sahej</div>
  <p>Whatever 2027 brings, I hope it gives you good memories, exciting moments, peaceful days, and the confidence to keep being exactly who you are.</p>
  <p>Thank you for being part of this chapter. The next one is waiting.</p>
  <p class="hand">Happy New Year, Sahej. ♡</p>
</div>

<div class="plate mxnarrow" id="starBonus" data-reveal style="text-align:left;margin-top:26px" hidden>
  <div class="kicker">✦ A hidden surprise</div>
  <p class="msg" style="font-size:18px"></p>
</div>

<section class="section mxnarrow">
  <div class="kicker" data-reveal>One last thought for the new year</div>
  <h2 class="h2" data-reveal>The next pages are still blank.</h2>
  <p class="body" data-reveal style="margin-inline:auto">A new year doesn't need to come with a huge list of expectations. I just hope it brings you plenty of reasons to feel happy, moments that make you proud, places that make you pause and look around, and people who remind you how appreciated you are.</p>
  <p class="body" data-reveal style="margin-inline:auto">I hope there are exciting race weekends, songs you can't stop replaying, good food, new places, beautiful skies, unexpected little adventures and ordinary days that turn out better than expected. I hope you get time for the things you love and the space to figure out the things you haven't tried yet.</p>
  <p class="body" data-reveal style="margin-inline:auto">And I hope our friendship keeps collecting its own little stories: more random conversations, more laughter, more inside jokes, and more moments that will eventually deserve a place in a future scrapbook.</p>
  <p class="hand" data-reveal style="margin-top:18px">Here's to the pages we haven't written yet. Happy New Year, Sahej. ♡</p>
</section>

<div class="btnrow" data-reveal style="margin-top:40px">
  <button class="btn" data-next="home">Read it all again</button>
  <button class="btn btn--ghost" data-next="sahej">Visit the photo gallery</button>
</div>
<p class="smallprint" data-reveal style="margin-top:40px">Made with care · A Thousand Little Memories · 2027</p>
''')

# ---------------------------------------------------------------- render
for page, d in P.items():
    html = HEAD.replace('__TITLE__', d['title']).replace('__PAGE__', page).replace('__EXTRA__', d.get('extra', '')).replace('__WRAPCLASS__', d.get('wrap', ''))
    html += d['body']
    html += FOOT.replace('__PRESCRIPT__', d.get('prescript', ''))
    (OUT / (page + '.html')).write_text(html, encoding='utf-8')
    print('built', page + '.html', len(html), 'bytes')
print('DONE', len(P), 'pages')
