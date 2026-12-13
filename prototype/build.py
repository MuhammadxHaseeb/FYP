"""Build one self-contained HTML prototype from the canvas artboards (*.dc.html).

Usage: python build_prototype.py <artboard dir> <output html>
"""
import re, sys, os

SRC, OUT = sys.argv[1], sys.argv[2]

SCREENS = [  # (file stem, group, label)
    ("SetupSide", "First run", "Choose your side"),
    ("SetupCode", "First run", "Family code"),
    ("FatherHome", "Father", "Home"),
    ("FatherLibrary", "Father", "Story library"),
    ("FatherRecord", "Father", "Recording a scene"),
    ("FatherSceneDone", "Father", "Scene done"),
    ("FatherReview", "Father", "Hear the whole story"),
    ("FatherSent", "Father", "Sent"),
    ("FatherQueued", "Father", "Saved, waiting for wifi"),
    ("Main", "Child", "Something from Baba"),
    ("ChildWatching", "Child", "Watching together"),
    ("ChildSouvenir", "Child", "After the story"),
    ("ChildPlay", "Child", "Nothing new, playing"),
]

def sub(s, old, new, n=1):
    c = s.count(old)
    assert c == n, (old[:80], c)
    return s.replace(old, new)

def body_of(stem):
    s = open(os.path.join(SRC, stem + ".dc.html"), encoding="utf8").read()
    s = s.split("</helmet>", 1)[1].split("</x-dc>", 1)[0].strip()
    s = re.sub(r'href="(\w+)\.dc\.html"', r'href="#\1"', s)
    return s

def scene_done(s):
    s = re.sub(r'<sc-for list="\{\{bars\}\}".*?</sc-for>',
               "\n".join(f'<div class="seg" data-seg="{i}" style="height: 6px; border-radius: 999px; background: #3A3936"></div>' for i in range(1, 7)),
               s, flags=re.S)
    s = sub(s, 'aria-label="{{progressLabel}}"', 'data-progress aria-label="2 of 6 scenes recorded"')
    s = s.replace("{{n}}", '<span data-n>2</span>')
    s = sub(s, "{{nextN}}", '<span data-next-n>3</span>')
    s = sub(s, "{{title}}", '<span data-title>Scene 2 is done</span>')
    s = sub(s, "{{length}}", '<span data-length>0:19</span>')
    s = sub(s, '<sc-if value="{{notLast}}" hint-placeholder-val="{{ true }}">', '<div data-when="notLast" style="display: contents">')
    s = sub(s, '<sc-if value="{{isLast}}" hint-placeholder-val="{{ false }}">', '<div data-when="isLast" style="display: none">')
    s = s.replace("</sc-if>", "</div>")
    s = sub(s, 'onClick="{{next}}"', 'data-action="next-scene"')
    s = sub(s, '<div class="pop"', '<div class="pop" data-pop')
    return s

def sent(s):
    for g, colour in (("cloud", "#FFBE4C"), ("drop", "#FBFAF9"), ("boat", "#FBFAF9")):
        name = g.capitalize()
        s = sub(s, f'aria-pressed="{{{{{g}Pressed}}}}" onClick="{{{{pick{name}}}}}"',
                f'aria-pressed="{"true" if g == "cloud" else "false"}" data-gift="{g}"')
        s = sub(s, f"{{{{{g}Border}}}}", colour)
    return s

def watching(s):
    s = sub(s, '<sc-if value="{{ended}}" hint-placeholder-val="{{ false }}">', '<div data-when="ended" style="display: none">')
    s = sub(s, "</sc-if>", "</div>")
    s = sub(s, 'onClick="{{restart}}"', 'data-action="restart-story"')
    s = sub(s, '<div class="prog"', '<div class="prog" data-prog')
    return s

FIX = {"FatherSceneDone": scene_done, "FatherSent": sent, "ChildWatching": watching}

sections = []
for stem, group, label in SCREENS:
    b = body_of(stem)
    b = FIX.get(stem, lambda x: x)(b)
    assert "{{" not in b and "<sc-" not in b, (stem, re.findall(r"\{\{.*?\}\}|<sc-\w+", b)[:3])
    sections.append(f'<section class="screen" id="s-{stem}" data-id="{stem}" data-label="{label}" hidden>\n{b}\n</section>')

nav = []
for group in ("First run", "Father", "Child"):
    items = "".join(f'<a href="#{stem}" data-nav="{stem}">{label}</a>' for stem, g, label in SCREENS if g == group)
    nav.append(f'<div class="group"><h2>{group}</h2>{items}</div>')

CSS = r"""
*{box-sizing:border-box}
html,body{margin:0;height:100%}
body{background:#E9E6E0;font-family:Inter,system-ui,sans-serif;color:#343433}
h1,h2,p{margin:0}
.layout{min-height:100%;display:flex;gap:40px;align-items:center;justify-content:center;padding:24px}
.panel{width:260px;display:flex;flex-direction:column;gap:18px}
.panel h1{font-family:Figtree,Inter,sans-serif;font-weight:600;font-size:22px;letter-spacing:-0.015em;line-height:1.2}
.panel .sub{font-size:14px;line-height:1.5;color:#6F6D6A}
.panel .start{display:inline-flex;align-items:center;justify-content:center;height:44px;padding:0 18px;border-radius:999px;background:#171717;color:#fff;text-decoration:none;font-weight:600;font-size:15px;align-self:flex-start}
.group h2{font-size:12px;font-weight:600;color:#6F6D6A;margin:0 0 6px;text-transform:none}
.group a{display:block;padding:7px 10px;border-radius:10px;color:#343433;text-decoration:none;font-size:14px}
.group a:hover{background:#F6F4EF}
.group a[aria-current="true"]{background:#171717;color:#fff}
.phone{flex:none;width:414px;height:868px;border-radius:56px;background:#141413;padding:12px;transform-origin:top center}
.viewport{width:390px;height:844px;border-radius:44px;overflow:hidden;position:relative;background:#fff}
.screen[hidden]{display:none}
.toast{position:absolute;left:50%;bottom:28px;transform:translate(-50%,12px);opacity:0;background:#171717;color:#fff;font-size:13px;padding:10px 16px;border-radius:999px;pointer-events:none;transition:opacity 180ms cubic-bezier(0.23,1,0.32,1),transform 180ms cubic-bezier(0.23,1,0.32,1);white-space:nowrap}
.toast.show{opacity:1;transform:translate(-50%,0)}
@media (max-width:760px){
  .layout{padding:0;display:block}
  .panel{display:none}
  .phone{width:100%;height:auto;border-radius:0;padding:0;background:none;transform:none!important}
  .viewport{width:100vw;height:100vh;height:100dvh;border-radius:0}
  .screen>div{width:100%!important;height:100%!important}
}
/* motion: per the animate skill, rare moments only; reduced motion falls back to fades */
.press{transition:transform 120ms cubic-bezier(0.23,1,0.32,1)}
.press:active{transform:scale(0.97)}
.pop{animation:pop 340ms cubic-bezier(0.23,1,0.32,1) both}
@keyframes pop{from{opacity:0;transform:scale(0.9)}}
.drop{animation:drop 420ms cubic-bezier(0.23,1,0.32,1) 280ms both}
@keyframes drop{from{opacity:0;transform:translateY(-28px)}}
.rise{animation:rise 320ms cubic-bezier(0.23,1,0.32,1) both}
@keyframes rise{from{opacity:0;transform:translateY(16px)}}
.bob{animation:bob 2.2s cubic-bezier(0.77,0,0.175,1) infinite}
@keyframes bob{0%,45%,100%{transform:translateY(0)}15%{transform:translateY(-10px)}30%{transform:translateY(0)}38%{transform:translateY(-4px)}}
.pulse{animation:pulse 2.4s cubic-bezier(0.77,0,0.175,1) infinite}
@keyframes pulse{0%,100%{transform:scale(1);opacity:.25}50%{transform:scale(1.12);opacity:.8}}
.float{animation:float 3.2s cubic-bezier(0.77,0,0.175,1) infinite alternate}
@keyframes float{to{transform:translateY(-10px)}}
.prog{transform-origin:left;animation:prog 6s linear both}
@keyframes prog{from{transform:scaleX(0.03)}to{transform:scaleX(1)}}
.bar{transform-box:fill-box;transform-origin:center;animation:bar 700ms cubic-bezier(0.77,0,0.175,1) infinite alternate}
@keyframes bar{to{transform:scaleY(0.35)}}
.seg{transition:background-color 200ms cubic-bezier(0.23,1,0.32,1)}
.gift{transition:border-color 150ms ease,transform 120ms cubic-bezier(0.23,1,0.32,1)}
.gift:active{transform:scale(0.96)}
@keyframes fade{from{opacity:0}}
@media (prefers-reduced-motion:reduce){
  .bob,.pulse,.float,.prog,.bar{animation:none}
  .pop,.drop,.rise{animation-name:fade}
  .press,.gift,.toast{transition:none}
}
"""

JS = r"""
(function () {
  var screens = Array.prototype.slice.call(document.querySelectorAll('.screen'));
  var ids = screens.map(function (s) { return s.getAttribute('data-id'); });
  var toast = document.getElementById('toast');
  var storyTimer = null, toastTimer = null;

  function show(id) {
    if (ids.indexOf(id) < 0) id = 'SetupSide';
    screens.forEach(function (s) { s.hidden = s.getAttribute('data-id') !== id; });
    document.querySelectorAll('[data-nav]').forEach(function (a) {
      a.setAttribute('aria-current', a.getAttribute('data-nav') === id ? 'true' : 'false');
    });
    document.title = document.getElementById('s-' + id).getAttribute('data-label') + ' · Reaching Home prototype';
    clearTimeout(storyTimer);
    if (id === 'ChildWatching') startStory();
    if (id === 'FatherSceneDone') setScene(2);
    if (id === 'FatherSent') pickGift('cloud');
  }

  // Story plays for 6 seconds, then the end button rises in.
  function startStory() {
    var root = document.getElementById('s-ChildWatching');
    root.querySelector('[data-when="ended"]').style.display = 'none';
    var prog = root.querySelector('[data-prog]');
    prog.classList.remove('prog'); void prog.offsetWidth; prog.classList.add('prog');
    clearTimeout(storyTimer);
    storyTimer = setTimeout(function () {
      root.querySelector('[data-when="ended"]').style.display = 'contents';
    }, 6000);
  }

  // Scene counter: Next moves through scenes 2 to 6.
  var lengths = ['0:21', '0:19', '0:34', '0:27', '0:30', '0:33'];
  var scene = 2;
  function setScene(n) {
    scene = n;
    var root = document.getElementById('s-FatherSceneDone');
    root.querySelectorAll('[data-n]').forEach(function (e) { e.textContent = n; });
    root.querySelector('[data-next-n]').textContent = n + 1;
    root.querySelector('[data-title]').textContent = n >= 6 ? 'All 6 scenes are done' : 'Scene ' + n + ' is done';
    root.querySelector('[data-length]').textContent = lengths[n - 1];
    root.querySelector('[data-progress]').setAttribute('aria-label', n + ' of 6 scenes recorded');
    root.querySelectorAll('[data-seg]').forEach(function (e) {
      e.style.background = Number(e.getAttribute('data-seg')) <= n ? '#34C759' : '#3A3936';
    });
    root.querySelector('[data-when="notLast"]').style.display = n < 6 ? 'contents' : 'none';
    root.querySelector('[data-when="isLast"]').style.display = n >= 6 ? 'contents' : 'none';
    var pop = root.querySelector('[data-pop]');
    pop.classList.remove('pop'); void pop.offsetWidth; pop.classList.add('pop');
  }

  // Gift choice on the Sent screen.
  function pickGift(g) {
    document.querySelectorAll('[data-gift]').forEach(function (b) {
      var on = b.getAttribute('data-gift') === g;
      b.style.borderColor = on ? '#FFBE4C' : '#FBFAF9';
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
  }

  function say(text) {
    toast.textContent = text;
    toast.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toast.classList.remove('show'); }, 1600);
  }

  document.addEventListener('click', function (e) {
    var a = e.target.closest('a, button');
    if (!a) return;
    var act = a.getAttribute('data-action');
    if (act === 'next-scene') { setScene(Math.min(6, scene + 1)); return; }
    if (act === 'restart-story') { startStory(); return; }
    if (a.hasAttribute('data-gift')) { pickGift(a.getAttribute('data-gift')); return; }
    if (a.tagName === 'A' && a.getAttribute('href') === '#') {
      e.preventDefault(); say('Not designed yet'); return;
    }
    if (a.tagName === 'BUTTON' && !a.closest('.panel')) {
      var label = a.getAttribute('aria-label') || a.textContent.trim();
      if (!/Back|Start again/.test(label)) say('Not designed yet');
    }
  });

  window.addEventListener('hashchange', function () { show(location.hash.slice(1)); window.scrollTo(0, 0); });

  // Fit the phone frame to the window height on desktop.
  var phone = document.querySelector('.phone');
  function fit() {
    if (window.innerWidth <= 760) { phone.style.transform = ''; phone.style.marginBottom = ''; return; }
    var s = Math.min(1, (window.innerHeight - 72) / 868);
    phone.style.transform = 'scale(' + s + ')';
    phone.style.marginBottom = (868 * (s - 1)) + 'px';
  }
  window.addEventListener('resize', fit);
  fit();
  show(location.hash.slice(1) || 'SetupSide');
})();
"""

html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Reaching Home · clickable prototype</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@500;600;700&family=Inter:wght@400;500;600&family=Noto+Naskh+Arabic:wght@500;600&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<div class="layout">
  <aside class="panel">
    <h1>Reaching Home: clickable prototype</h1>
    <p class="sub">Draft UI, not final. Tap through it inside the phone. Father: record a story scene by scene and send it. Child: tap Mithu, watch Baba's story, get Mithu's gift.</p>
    <a class="start" href="#SetupSide">Start from the beginning</a>
    {"".join(nav)}
    <p class="sub" style="font-size:12px">Buttons for screens not designed yet show "Not designed yet". Works offline; fonts load when online.</p>
  </aside>
  <div class="phone">
    <div class="viewport">
{chr(10).join(sections)}
      <div class="toast" id="toast" role="status" aria-live="polite"></div>
    </div>
  </div>
</div>
<script>{JS}</script>
</body>
</html>
"""
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf8").write(html)
print("wrote", OUT, len(html), "bytes,", len(SCREENS), "screens")
