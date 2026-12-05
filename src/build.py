# python3 build.py  → ../site/index.html, ../site/voir/<slug>/index.html, 404, sitemap, robots, vercel.json
import os, json, html
from urllib.parse import quote
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import BRAND, WA, SITE, THEMES
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")
E = html.escape
GSAP = '<script src="/p/vendor/gsap.min.js" defer></script>\n<script src="/p/vendor/ScrollTrigger.min.js" defer></script>'
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400;12..96,500;12..96,600&family=Instrument+Serif:ital@0;1&family=Aref+Ruqaa&display=swap" rel="stylesheet">'
STAR = '<svg viewBox="0 0 64 64" aria-hidden="true"><path fill="#2338b8" d="M32 4l7 10 12-3-3 12 10 7-10 7 3 12-12-3-7 10-7-10-12 3 3-12-10-7 10-7-3-12 12 3z"/><circle cx="32" cy="32" r="8" fill="#f4e6d4"/></svg>'
FAV = "data:image/svg+xml," + quote('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#c8693f"/><path d="M14 64V34a18 18 0 0 1 36 0v30z" fill="#24110a"/><path d="M20 64V35a12 12 0 0 1 24 0v29z" fill="#2338b8"/></svg>')
WAI = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7a2.8 2.8 0 0 0 1.8-1.3 2.3 2.3 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg>'

def wa(msg): return f"https://wa.me/{WA}?text={quote(msg)}"
WA_MAIN = wa("Bonjour, j'ai vu les thèmes pour riads. Je voudrais un site pour mon riad : ")
def wa_theme(name): return wa(f"Bonjour, le thème « {name} » m'intéresse pour mon riad. Nom du riad : ")

def head(title, desc, path, extra=""):
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{SITE}{path}"><meta property="og:image" content="{SITE}/p/og.jpg"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#c8693f">
<link rel="icon" href="{FAV}">
{FONTS}
{extra}
</head>"""

def plaque(n, name, ar):
    return f'<span class="plaque"><b>N° {n}</b><span class="nm">{E(name)}</span><span class="ar" lang="ar">{ar}</span></span>'

def index():
    cyc = "".join(f'<img src="/p/shots/{s}-m.webp" alt="" width="640" height="1385" data-n="{s[:2]}" data-name="{E(n)}" data-ar="{a}" data-href="/voir/{s}/"{"" if i==0 else " loading=\"lazy\""}>' for i,(s,n,a,d,t) in enumerate(THEMES))
    doors = "".join(f"""
<a class="door" href="/voir/{s}/" aria-label="Ouvrir le thème {E(n)}">
  {plaque(s[:2], n, a)}
  <div class="arch"><div class="arch__in"><img src="/p/shots/{s}-m.webp" alt="Aperçu mobile du thème {E(n)}" width="640" height="1385" loading="lazy"><span class="leaf l" aria-hidden="true"><img src="/assets/hf/door-{s[:2]}-s.webp" alt="" width="720" height="964" loading="lazy"></span><span class="leaf r" aria-hidden="true"><img src="/assets/hf/door-{s[:2]}-s.webp" alt="" width="720" height="964" loading="lazy"></span></div></div>
  <span class="door__go">Entrer →</span>
  <div class="door__floor"></div>
  <h3>{E(n)}</h3>
  <p>{E(d)}</p>
  <div class="tags">{''.join(f'<span>{E(x)}</span>' for x in t)}</div>
</a>""" for s,n,a,d,t in THEMES)
    ld = {"@context":"https://schema.org","@type":"ProfessionalService","name":f"{BRAND} — sites pour riads","areaServed":"Marrakech","url":SITE,"description":"Création de sites web pour riads, maisons d'hôtes et auberges à Marrakech, avec réservation directe sur WhatsApp."}
    return head(f"{BRAND} · Dix portes — sites pour riads à Marrakech",
        "Dix thèmes de sites pour riads à Marrakech. Ouvrez une porte, le site s'affiche en direct : photos, chambres, prix et réservation WhatsApp.", "/",
        f'<link rel="stylesheet" href="/p/site.css">\n{GSAP}\n<script src="/p/site.js" defer></script>\n<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>') + f"""
<body>
<a class="skip" href="#main">Aller au contenu</a>
<header class="top">
  <a class="logo" href="/">{STAR}<span>{BRAND} <small>· Riads</small></span></a>
  <nav aria-label="Principal"><a href="#derb">Les dix portes</a><a href="#calcul">Commissions</a><a href="#inclus">Ce qui est inclus</a><a href="#faq">Questions</a></nav>
  <a class="btn btn--blue" href="{WA_MAIN}" target="_blank" rel="noopener">{WAI}Parler de mon riad</a>
</header>
<main id="main">
<section class="hero" aria-labelledby="hero-title">
  <div class="hero__pin">
    <div class="film" aria-hidden="true">
      <img class="film__poster" src="/assets/hf/derb-0.webp" alt="" width="1280" height="720" fetchpriority="high">
      <video class="film__v" muted playsinline preload="auto" poster="/assets/hf/derb-0.webp"><source src="/assets/hf/derb.mp4" type="video/mp4"></video>
    </div>
    <div class="film__scrim" aria-hidden="true"></div>
    <div class="wrap hero__in">
      <div class="hero__copy">
        <div class="kicker">Sites pour riads · Marrakech</div>
        <h1 id="hero-title"><span class="l"><span>Dix portes.</span></span><span class="l"><span>Derrière chacune,</span></span><span class="l"><span><em>votre riad</em> en ligne.</span></span></h1>
        <p class="hero__sub">Des sites faits pour les riads, maisons d'hôtes et auberges de la médina : vos vraies photos, vos chambres, vos prix, et la réservation directe sur WhatsApp. Ouvrez une porte, le site s'affiche en entier.</p>
        <div class="hero__cta"><a class="btn btn--blue" href="#derb">Ouvrir les portes ↓</a><a class="btn btn--line" href="{WA_MAIN}" target="_blank" rel="noopener">{WAI}WhatsApp</a></div>
      </div>
    </div>
    <div class="hero__end wrap" aria-hidden="true"><p>Le voyageur pousse la porte.<br><em>Votre site fait le reste.</em></p></div>
    <div class="wrap hero__meta" aria-hidden="true"><span>31,63° N · 7,99° O</span><span>Défiler pour pousser la porte</span></div>
  </div>
</section>

<section class="derb" id="derb" aria-labelledby="derb-title">
  <div class="derb__pin">
    <div class="derb__track">
      <div class="derb__intro">
        <div class="kicker" style="color:#f0b47f">Le derb · 10 thèmes</div>
        <h2 id="derb-title">Choisissez <em>une porte</em>, entrez dans le site.</h2>
        <p>Chaque porte ouvre un site complet et animé, testé sur téléphone et ordinateur. Les démos montrent « Riad Nouara », un riad fictif : votre site reprendra vos photos, vos chambres et vos prix.</p>
      </div>
      {doors}
      <div class="derb__outro">
        <h2>Une porte <em>vous parle</em> ?</h2>
        <p style="color:var(--cream-mut);margin:18px 0 26px">Envoyez-nous son numéro et le nom de votre riad. On vous montre ce qu'elle donne avec vos photos.</p>
        <a class="btn btn--blue" href="{WA_MAIN}" target="_blank" rel="noopener">{WAI}Envoyer sur WhatsApp</a>
      </div>
    </div>
    <div class="derb__bar" aria-hidden="true"><i></i></div>
  </div>
</section>

<section class="calc" id="calcul" aria-labelledby="calc-title">
  <video class="bgv calc__v" muted playsinline loop preload="none" poster="/assets/hf/ombre-0.webp" data-src="/assets/hf/ombre.mp4" aria-hidden="true"></video>
  <div class="wrap calc__grid">
    <div class="rise">
      <div class="kicker">Pourquoi un site à vous</div>
      <h2 id="calc-title">Ce que les plateformes <em>gardent</em> sur vos nuits.</h2>
      <p class="calc__lead">Chaque réservation passée par une plateforme laisse une commission. Un site à votre nom ne remplace pas ces plateformes : il permet aux voyageurs qui vous ont déjà trouvés de réserver chez vous, en direct.</p>
    </div>
    <form id="calc" class="rise" onsubmit="return false">
      <div class="field"><label for="prix">Prix moyen d'une nuit <output id="o-prix"></output></label><input type="range" id="prix" name="prix" min="400" max="4000" step="50" value="1200"></div>
      <div class="field"><label for="nuits">Nuits vendues par mois via plateformes <output id="o-nuits"></output></label><input type="range" id="nuits" name="nuits" min="10" max="300" step="5" value="60"></div>
      <div class="field"><label for="com">Taux de commission <output id="o-com"></output></label><input type="range" id="com" name="com" min="10" max="25" step="1" value="15"></div>
      <div class="field"><label for="direct">Part qui pourrait réserver en direct <output id="o-direct"></output></label><input type="range" id="direct" name="direct" min="5" max="60" step="5" value="25"></div>
      <div class="result" aria-live="polite"><span class="result__n" id="r-an"></span><p>de commissions par an. En direct, <strong id="r-gain"></strong> resteraient chez vous.</p></div>
      <p class="small">Estimation indicative. Le taux réel dépend de votre contrat avec chaque plateforme.</p>
    </form>
  </div>
</section>

<section class="inc" id="inclus" aria-labelledby="inc-title">
  <div class="wrap">
    <div class="kicker rise">Ce qui est inclus</div>
    <h2 id="inc-title" class="rise">Tout ce qu'un voyageur cherche <em>avant de réserver</em>.</h2>
    <div class="rows">
      <div class="row rise"><span class="num">01</span><h3>Vos vraies photos</h3><p>Triées, recadrées et allégées pour charger vite. Patio, chambres, terrasse, salles d'eau : jamais d'images de banque.</p></div>
      <div class="row rise"><span class="num">02</span><h3>Chambres et prix</h3><p>Nom, type de lit, capacité et prix « dès » pour chaque chambre, réunis dans un seul fichier facile à modifier.</p></div>
      <div class="row rise"><span class="num">03</span><h3>Réservation directe</h3><p>Bouton WhatsApp avec un message déjà rédigé, appel en un geste, e-mail. Le voyageur vous écrit, sans intermédiaire.</p></div>
      <div class="row rise"><span class="num">04</span><h3>Plan d'accès</h3><p>Carte Google Maps et repères à pied depuis Jemaa el-Fna, pour les voyageurs qui se perdent dans les derbs.</p></div>
      <div class="row rise"><span class="num">05</span><h3>Téléphone d'abord</h3><p>Chaque thème est vérifié en largeur téléphone, tablette et ordinateur, avec une barre de réservation toujours visible sur mobile.</p></div>
      <div class="row rise"><span class="num">06</span><h3>Plusieurs pages si besoin</h3><p>Le thème Seuil existe déjà en version multi-pages (Laravel) : accueil, chambres, hammam, terrasse, galerie, accès, contact.</p></div>
      <div class="row rise"><span class="num">07</span><h3>Mise en ligne</h3><p>Hébergement, nom de domaine à votre nom et fiche Google pour être trouvé quand on cherche « riad Mouassine » ou « riad médina ».</p></div>
    </div>
  </div>
</section>

<section class="method" id="methode" aria-labelledby="method-title">
  <div class="wrap">
    <div class="kicker rise" style="color:#f0b47f">Comment ça se passe</div>
    <h2 id="method-title" class="rise">De la porte choisie <em>au site en ligne</em>.</h2>
    <div class="steps">
      <div class="step rise"><h3>Vous choisissez</h3><p>Une porte parmi les dix, ou deux à mélanger. On en parle sur WhatsApp.</p></div>
      <div class="step rise"><h3>On rassemble</h3><p>Vos photos, la liste des chambres et leurs prix, vos services : hammam, petit-déjeuner, transferts.</p></div>
      <div class="step rise"><h3>On adapte</h3><p>Nom du riad, couleurs, textes écrits pour vos voyageurs. Vous validez sur un lien de prévisualisation.</p></div>
      <div class="step rise"><h3>En ligne</h3><p>Le site part sur votre domaine. Vous recevez les premiers messages de réservation directe.</p></div>
    </div>
  </div>
</section>

<section class="faq" id="faq" aria-labelledby="faq-title">
  <div class="wrap faq__grid">
    <div class="rise"><div class="kicker">Questions</div><h2 id="faq-title">Ce qu'on nous <em>demande</em> souvent.</h2></div>
    <div class="rise">
      <details><summary>Les prix et les textes des démos sont-ils réels ?</summary><p>Non. « Riad Nouara » est un riad de démonstration : noms, prix et numéros sont inventés. Votre site affichera vos propres informations.</p></details>
      <details><summary>Est-ce que ça remplace Booking ou Airbnb ?</summary><p>Non, ça les complète. Les voyageurs qui vous trouvent sur Google, sur Instagram ou qui reviennent réservent directement chez vous, sans commission.</p></details>
      <details><summary>Je pourrai changer mes prix moi-même ?</summary><p>Oui. Les chambres et les prix sont rassemblés dans un seul fichier de configuration. On peut aussi faire les changements pour vous.</p></details>
      <details><summary>Je peux mélanger deux thèmes ?</summary><p>Oui : par exemple l'ouverture de Seuil avec les chambres de Nouara. Dites-nous ce que vous aimez dans chaque porte.</p></details>
      <details><summary>Le site marche bien sur téléphone ?</summary><p>Chaque thème est contrôlé en largeur téléphone, tablette et ordinateur, et les animations se calment si l'appareil le demande.</p></details>
      <details><summary>Combien ça coûte ?</summary><p>Ça dépend du nombre de pages et de langues. Envoyez le nom de votre riad sur WhatsApp, on vous répond avec un devis précis.</p></details>
    </div>
  </div>
</section>

<section class="final" aria-labelledby="final-title">
  <video class="bgv final__v" muted playsinline loop preload="none" poster="/assets/hf/nuit-0.webp" data-src="/assets/hf/nuit.mp4" aria-hidden="true"></video>
  <div class="final__arch" aria-hidden="true"></div>
  <div class="wrap">
    <h2 id="final-title" class="rise">Quelle porte pour <em>votre riad</em> ?</h2>
    <p class="rise">Envoyez le numéro de la porte qui vous plaît et le nom de votre riad. On vous répond sur WhatsApp.</p>
    <a class="btn btn--blue rise" href="{WA_MAIN}" target="_blank" rel="noopener">{WAI}Écrire sur WhatsApp</a>
  </div>
</section>
</main>
<footer><div class="wrap"><span><strong>{BRAND}</strong> · Sites pour riads, maisons d'hôtes et auberges · Marrakech</span><span>Les démos présentent « Riad Nouara », un riad fictif.</span></div></footer>
<div class="mbar"><a class="btn btn--blue" href="{WA_MAIN}" target="_blank" rel="noopener">{WAI}Parler de mon riad</a></div>
</body>
</html>
"""

VCSS = """
:root{--night:#1d0d07;--plaster:#f4e6d4;--mut:#d9bfa6;--maj:#2338b8;--wall:#c8693f;
--arch:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 150' preserveAspectRatio='none'%3E%3Cpath d='M15.4 150V70A40 40 0 1 1 84.6 70V150Z'/%3E%3C/svg%3E")}
*{box-sizing:border-box}html,body{margin:0;height:100%}
body{background:var(--night);color:var(--plaster);font:500 15px/1.3 "Bricolage Grotesque",system-ui,sans-serif;display:flex;flex-direction:column;overflow:hidden}
a{color:inherit;text-decoration:none}:focus-visible{outline:3px solid #f0b47f;outline-offset:2px}
.bar{flex:0 0 auto;display:flex;align-items:center;gap:12px;padding:8px 14px;min-height:60px;border-bottom:1px solid rgb(244 230 212 / .12)}
.back{display:flex;align-items:center;gap:8px;padding:10px 12px;border-radius:999px;white-space:nowrap}.back:hover{background:rgb(244 230 212 / .08)}
.mid{flex:1;display:flex;align-items:center;justify-content:center;gap:10px;min-width:0}
.plaque{display:inline-flex;align-items:center;gap:9px;background:var(--maj);color:#fff;border-radius:6px;padding:5px 11px 6px;border:2px solid #fff;box-shadow:0 0 0 2px var(--maj);font-weight:600;white-space:nowrap}
.plaque .ar{font-family:"Aref Ruqaa",serif;font-size:17px;line-height:1}
.nav{width:44px;height:44px;display:grid;place-items:center;border-radius:50%;border:1px solid rgb(244 230 212 / .25);font-size:18px}.nav:hover{background:rgb(244 230 212 / .1)}
.right{display:flex;align-items:center;gap:8px}
.seg{display:flex;border:1px solid rgb(244 230 212 / .25);border-radius:999px;padding:3px}
.seg button{all:unset;cursor:pointer;padding:8px 14px;border-radius:999px;color:var(--mut)}
.seg button[aria-pressed=true]{background:var(--plaster);color:var(--night)}
.ghost{padding:10px 14px;border-radius:999px;border:1px solid rgb(244 230 212 / .25);white-space:nowrap}
.cta{display:inline-flex;align-items:center;gap:8px;background:var(--maj);color:#fff;padding:0 18px;min-height:44px;border-radius:999px;font-weight:600;white-space:nowrap}
.cta svg{width:18px;height:18px}
.stage{flex:1;position:relative;display:grid;place-items:center;background:radial-gradient(60% 80% at 50% 40%,#e39a68,var(--wall) 60%,#8e3a20);overflow:hidden}
.frame{width:100%;height:100%;border:0;background:#fff;display:block;transition:width .5s cubic-bezier(.2,.7,.1,1),height .5s,border-radius .5s}
.stage.phone .frame{width:390px;height:min(844px,calc(100% - 40px));border-radius:34px;box-shadow:0 0 0 10px #160904,0 40px 80px -20px rgb(0 0 0 / .6)}
.curtain{position:absolute;inset:0;background:var(--night);pointer-events:none;-webkit-mask:linear-gradient(#000 0 0),var(--arch) center/var(--s,0%) calc(var(--s,0%)*1.5) no-repeat;-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) exclude,var(--arch) center/var(--s,0%) calc(var(--s,0%)*1.5) no-repeat;animation:open 1.1s .15s cubic-bezier(.7,0,.2,1) forwards}
@property --s{syntax:'<percentage>';inherits:false;initial-value:0%}
@keyframes open{to{--s:320%}}
.hint{position:absolute;bottom:14px;left:50%;translate:-50% 0;background:rgb(29 13 7 / .8);padding:8px 14px;border-radius:999px;font-size:13px;color:var(--mut);pointer-events:none;animation:fade 4s 2s forwards}
@keyframes fade{to{opacity:0}}
@media (max-width:1000px){.seg,.ghost,.nm{display:none}}
@media (max-width:640px){.bar{gap:6px;padding:6px 8px}.back span{display:none}.cta b{display:none}.nav{width:40px;height:40px}.hint{display:none}.plaque .ar{display:none}}
@media (prefers-reduced-motion:reduce){.curtain{display:none}.frame{transition:none}}
"""

VJS = """
const st=document.querySelector('.stage');document.querySelectorAll('.seg button').forEach(b=>b.addEventListener('click',()=>{
document.querySelectorAll('.seg button').forEach(x=>x.setAttribute('aria-pressed',x===b));st.classList.toggle('phone',b.dataset.v==='phone')}));
addEventListener('keydown',e=>{if(e.target.closest('input,textarea'))return;if(e.key==='ArrowLeft')location.href=document.querySelector('[rel=prev]').href;if(e.key==='ArrowRight')location.href=document.querySelector('[rel=next]').href});
"""

def viewer(i):
    s,n,a,d,t = THEMES[i]
    ps, pn = THEMES[i-1], THEMES[(i+1)%len(THEMES)]
    return head(f"{n} · thème riad N° {s[:2]} — {BRAND}", f"Thème « {n} » pour site de riad à Marrakech : {d}", f"/voir/{s}/",
        f'<meta name="robots" content="index,follow"><style>{VCSS}</style>') + f"""
<body>
<header class="bar">
  <a class="back" href="/#derb">← <span>Les dix portes</span></a>
  <div class="mid">
    <a class="nav" rel="prev" href="/voir/{ps[0]}/" aria-label="Thème précédent : {E(ps[1])}">‹</a>
    <span class="plaque"><b>N° {s[:2]}</b><span>{E(n)}</span><span class="ar" lang="ar">{a}</span></span>
    <a class="nav" rel="next" href="/voir/{pn[0]}/" aria-label="Thème suivant : {E(pn[1])}">›</a>
  </div>
  <div class="right">
    <div class="seg" role="group" aria-label="Taille d'écran"><button type="button" data-v="desk" aria-pressed="true">Ordinateur</button><button type="button" data-v="phone" aria-pressed="false">Téléphone</button></div>
    <a class="ghost" href="/themes/{s}/" target="_blank" rel="noopener">Plein écran ↗</a>
    <a class="cta" href="{wa_theme(n)}" target="_blank" rel="noopener">{WAI}<b>Je veux ce site</b></a>
  </div>
</header>
<main class="stage">
  <iframe class="frame" src="/themes/{s}/" title="Thème {E(n)} en direct"></iframe>
  <div class="curtain" aria-hidden="true"></div>
  <div class="hint">Faites défiler le site · ← → pour changer de porte</div>
</main>
<script>{VJS}</script>
</body>
</html>
"""

def main():
    open(os.path.join(R,"index.html"),"w").write(index())
    for i,(s,*_) in enumerate(THEMES):
        d=os.path.join(R,"voir",s); os.makedirs(d,exist_ok=True)
        open(os.path.join(d,"index.html"),"w").write(viewer(i))
    open(os.path.join(R,"404.html"),"w").write(head(f"Porte introuvable — {BRAND}","Cette page n'existe pas.","/404") +
        '<body style="margin:0;min-height:100vh;display:grid;place-items:center;background:#24110a;color:#f4e6d4;font-family:Bricolage Grotesque,sans-serif;text-align:center;padding:16px"><div><p style="font:400 clamp(3rem,10vw,7rem)/1 Instrument Serif,serif;margin:0">Porte fermée.</p><p>Ce derb ne mène nulle part.</p><a href="/" style="display:inline-block;margin-top:12px;background:#2338b8;color:#fff;padding:14px 24px;border-radius:999px;text-decoration:none;font-weight:600">Revenir aux dix portes</a></div></body></html>')
    urls = ["/"] + [f"/voir/{s}/" for s,*_ in THEMES]
    open(os.path.join(R,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{SITE}{u}</loc></url>" for u in urls) + "</urlset>\n")
    open(os.path.join(R,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    json.dump({"cleanUrls":True,"trailingSlash":True,"headers":[{"source":"/(assets|p)/(.*)","headers":[{"key":"Cache-Control","value":"public, max-age=604800"}]}]},
              open(os.path.join(R,"vercel.json"),"w"), indent=2)
    print("ok")
main()
