# Dix portes — portfolio des thèmes riad

Site statique (HTML/CSS/JS + GSAP local) qui présente les 10 thèmes v2 « Riad Nouara ».

- `site/` : ce qui est déployé sur Vercel (racine du projet Vercel = `site`).
  - `index.html` portfolio · `voir/<thème>/` visionneuse (ordinateur / téléphone, flèches ← →) · `themes/<thème>/` thème brut · `assets/` photos des thèmes · `p/` CSS/JS/captures du portfolio.
- `src/data.py` : marque, numéro WhatsApp, URL, liste des thèmes. Puis `python3 -I src/build.py`.
- `tools/shots.mjs` : recapture les 10 thèmes (après modification d'un thème).
