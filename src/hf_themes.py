"""Ajoute les visuels Higgsfield dans les 10 thèmes (idempotent).
Usage : python3 -I src/hf_themes.py   (depuis la racine du repo)
Chaque thème reçoit sa propre évolution ; rien n'est appliqué si le média manque."""
import re, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TH = os.path.join(ROOT, 'site', 'themes'); HF = os.path.join(ROOT, 'site', 'assets', 'hf')
A = '../../assets/hf/'
MARK = '<!--hf-->'

# Préversion : médias encore hébergés chez Higgsfield (src/hf_remote.json, nom -> URL).
# Une fois les fichiers copiés dans site/assets/hf, le local passe devant.
import json
RJ = os.path.join(ROOT, 'src', 'hf_remote.json')
REMOTE = json.load(open(RJ)) if os.path.exists(RJ) else {}
def local(f): return os.path.exists(os.path.join(HF, f))
def has(f): return local(f) or f in REMOTE
def url(f): return A + f if local(f) else REMOTE[f]

def vid(name, cls='', mode='loop', poster=''):
    p = f' poster="{A}{poster}"' if poster else ''
    pre = 'auto' if mode == 'scrub' else 'metadata'
    return (f'<video class="hfv {cls}".strip() muted playsinline loop preload="{pre}"{p} data-{mode} aria-hidden="true">'
            f'<source src="{url(name)}" type="video/mp4"></video>').replace('".strip()', '"')

def after_img(s, pat, html):
    """insère html juste après le premier <img ...> qui contient pat"""
    m = re.search(r'<img\b[^>]*' + re.escape(pat) + r'[^>]*>', s)
    if not m: raise SystemExit(f'img introuvable : {pat}')
    return s[:m.end()] + html + s[m.end():]

def swap_src(s, pat, new):
    """remplace src/srcset du premier <img> qui contient pat par l'image Higgsfield"""
    m = re.search(r'<img\b[^>]*' + re.escape(pat) + r'[^>]*>', s)
    if not m: raise SystemExit(f'img introuvable : {pat}')
    tag = re.sub(r'\ssrcset="[^"]*"', '', m.group(0)); tag = re.sub(r'\ssrc="[^"]*"', f' src="{url(new)}"', tag, 1)
    return s[:m.start()] + tag + s[m.end():]

def after_section(s, cls, html):
    m = re.search(r'<section class="' + re.escape(cls) + r'"', s)
    e = s.index('</section>', m.start()) + len('</section>')
    return s[:e] + html + s[e:]

CSS = """<style id="hf-css">.hfv{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;pointer-events:none}
.hf-band{position:relative;height:min(86svh,820px);overflow:hidden;background:#0d0705;color:#f4e6d4;display:grid;align-items:end}
.hf-band .hfv{opacity:.92}.hf-band::after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgb(10 5 3 / .75),transparent 45%)}
.hf-band .cap{position:relative;z-index:2;padding:0 max(20px,6vw) 7vh;max-width:900px}
.hf-band .cap p{margin:0;font-size:clamp(1rem,.6vw + .9rem,1.2rem);opacity:.85}
.hf-band .cap h2{margin:.2em 0 0;font-size:clamp(2rem,4vw + .5rem,4.4rem);line-height:1}
@media (prefers-reduced-motion:reduce){.hfv[data-loop]{display:none}}</style>"""
JS = """<script id="hf-js">(()=>{const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const vs=[...document.querySelectorAll('video.hfv')];
vs.forEach(v=>{const p=v.parentElement;if(getComputedStyle(p).position==='static')p.style.position='relative'});
const io=new IntersectionObserver(es=>es.forEach(e=>{const v=e.target;if(e.isIntersecting){if(!RM)v.play().catch(()=>{})}else v.pause()}),{rootMargin:'150px'});
vs.filter(v=>v.hasAttribute('data-loop')).forEach(v=>io.observe(v));
vs.filter(v=>v.hasAttribute('data-scrub')).forEach(v=>{const sec=v.closest('section')||v.parentElement;let d=0,t=0,c=0,raf;
 v.addEventListener('loadedmetadata',()=>{d=v.duration;v.pause()});if(v.readyState>=1){d=v.duration}
 const upd=()=>{const r=sec.getBoundingClientRect(),h=Math.max(1,r.height-innerHeight*.4);t=Math.min(1,Math.max(0,-r.top/h));cancelAnimationFrame(raf);raf=requestAnimationFrame(tk)};
 const tk=()=>{c+=(t-c)*.2;if(Math.abs(t-c)<.002)c=t;if(d&&!v.seeking)v.currentTime=Math.min(d-.05,c*d);if(c!==t)raf=requestAnimationFrame(tk)};
 if(RM)return;addEventListener('scroll',upd,{passive:true});upd()});
})();</script>"""

PLAN = {
 '01-seuil':   lambda s: after_img(s, 'class="s-derb"', vid('seuil.mp4', 's-derb', 'scrub')) if has('seuil.mp4') else s,
 '02-lanternes': lambda s: (after_img(after_img(s, 'class="ly lit"', vid('lanternes.mp4','ly lit')), 'class="ly dim"', vid('lanternes.mp4','ly dim'))) if has('lanternes.mp4') else s,
 '03-vapeur':  lambda s: after_img(s, 'assets/hammam.webp', vid('vapeur.mp4')) if has('vapeur.mp4') else s,
 '04-mosaique': lambda s: after_img(s, 'assets/zellige.webp', vid('mosaique.mp4')) if has('mosaique.mp4') else (swap_src(s, 'assets/zellige.webp', 'mosaique.webp') if has('mosaique.webp') else s),
 '05-horizon': lambda s: after_img(s, 'assets/atlas.webp', vid('horizon.mp4')) if has('horizon.mp4') else (swap_src(s, 'assets/atlas.webp', 'horizon.webp') if has('horizon.webp') else s),
 '06-affiche': lambda s: after_img(s, 'class="duo"', vid('affiche.mp4','duo')) if has('affiche.mp4') else (swap_src(s, 'class="duo"', 'affiche.webp') if has('affiche.webp') else s),
 '07-nouara':  lambda s: after_img(s, 'class="full"', vid('nouara.mp4','full')) if has('nouara.mp4') else (swap_src(s, 'class="full"', 'nouara.webp') if has('nouara.webp') else s),
 '08-lentille': lambda s: swap_src(s, 'assets/patio.webp" srcset', 'lentille.webp') if has('lentille.webp') else s,
 '09-plan':    lambda s: after_section(s, 'hero', f'<section class="hf-band" aria-label="Du plan au riad">{vid("plan.mp4","","scrub")}<div class="cap"><p>Relevé n° 14 · du trait au tadelakt</p><h2>Le plan devient la maison.</h2></div></section>') if has('plan.mp4') else s,
 '10-cinema':  lambda s: after_section(s, 'reel', f'<section class="hf-band" aria-label="Bande-annonce">{vid("cinema.mp4")}<div class="cap"><p>Bande-annonce · 10 secondes</p><h2>Du derb à la terrasse, <i>sans couper.</i></h2></div></section>') if has('cinema.mp4') else s,
}

for t, f in PLAN.items():
    p = os.path.join(TH, t, 'index.html'); s = open(p, encoding='utf-8').read()
    if MARK in s: print(t, 'déjà fait'); continue
    n = f(s)
    if n == s: print(t, 'média absent, ignoré'); continue
    n = n.replace('</head>', CSS + '</head>', 1).replace('</body>', JS + MARK + '</body>', 1)
    open(p, 'w', encoding='utf-8').write(n); print(t, 'ok')
