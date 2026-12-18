# Journal du proto Ankou

Chaque séance de polish ajoute une entrée en haut : date, recherche faite (avec sources), changement fait, résultat du banc de test (`tools/qa.py`).

## Règles de travail
- Focus **moveset hors combat** (marche, course, transitions, relief, saut, réception, demi-tour, arrêt…). Ne pas toucher aux attaques ni au coup de tête.
- Petits pas : 1 ou 2 améliorations par séance, vérifiées. Si le banc régresse sur la locomotion, on annule.
- Code : jamais de commentaire `//` en fin de ligne suivi de code ; utiliser `/* … */`.
- Granit : lourd, inertie, impacts au sol. Course nerveuse façon Mario.

## 18/12/2026, 5 h 30 — Saut (anticipation, apex, réception lourde, coyote, mémoire d'appui)

**Recherche** — sujet : le saut d'un perso lourd mais réactif.
- Celeste (Maddy Thorson) : coyote time, mémoire d'appui (jump buffer), demi-gravité au sommet quand on tient le bouton. Article : [Celeste & Forgiveness](https://maddymakesgames.com/articles/celeste_and_forgiveness/) ; fil résumé : [GameSpot](https://www.gamespot.com/articles/celeste-dev-explains-how-they-made-their-game-feel/1100-6474775/). Valeurs du code source public (de mémoire, non revérifiées ici) : grâce 0,1 s, saut variable 0,2 s.
- Kyle Pittman, GDC 2016 « Building a Better Jump » : régler le saut par hauteur et durée jusqu'au sommet, pas par vitesse/gravité ; gravité plus forte à la descente et au relâché. [Fil reddit du talk](https://red.127.pp.ua/r/gamedev/comments/4dnfgc/my_gdc16_talk_building_a_better_jump_is_now). Formules : g = 2H/t², v0 = 2H/t ([cheatsheet](https://medium.com/@brazmogu/physics-for-game-dev-a-platformer-physics-cheatsheet-f34b09064558) — attention, son récapitulatif g = H/2t² est faux). Exemple chiffré : saut tenu 110 px / tapé 30 px, sommet en 0,35 s, gravité rapide au relâché ([gist](https://gist.github.com/Geokureli/ad91c450a356ef4b7597641e8bae741a)).
- Anticipation : en jeu c'est un compromis designer/animateur — trop courte = sans poids, trop longue = mou ; la réception (follow-through) doit rendre la main avant la fin. [12 principes en jeu vidéo](https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games).

**Changé** (`web/index.html`)
- Nouveau **saut** : touche **K** ou bouton **SAUT** (bleu). Anticipation 0,07 s (4 images : le bassin s'accroupit de 11 cm), décollage à 6,6 m/s.
- Hauteur variable : ≈ 1 m en tenant, ≈ 0,33 m en tapant (gravité × 2,6 au relâché). Demi-gravité au sommet si on tient (|vy| < 1,6), chute × 1,5 : temps en l'air ≈ 0,68 s tenu, 0,23 s tapé.
- **Coyote time** 0,1 s (on peut encore sauter juste après avoir quitté un rebord) et **mémoire d'appui** 0,15 s (appui juste avant de toucher le sol = rebond). Vérifiés à la main : rebond OK jusqu'à 6 images avant le sol ; coyote OK 2 images après le début de la chute, refusé à 13.
- Contrôle aérien réduit (accélération × 0,35, virage 3 au lieu de 8). Plus d'élan forcé de 2,2 m/s pour un saut sur place (celui-ci reste pour les chutes de rebord).
- Pose en l'air : genou de tête monté, jambe arrière repliée ; à la descente les jambes se déplient vers le sol (blocage à 50 % pour ne pas passer sous le sol à la réception). Réception reprise de la chute existante (écrasement, poussière, secousse), à 75 % de l'intensité d'une chute.
- Caméra : en saut, elle ne suit qu'un tiers de la hauteur (le sol reste cadré, lecture de la hauteur par l'ombre) ; elle suit entièrement si on retombe plus bas que le point de départ.
- Plus de bruit de pas en l'air.
- Banc : 7 scénarios `saut`, `saut_court`, `saut_course`, `saut_marche`, `saut_rebond`, `saut_marche_esc`, `saut_coyote` ; `tools/qa.py` affiche maintenant une colonne **genou** (genou à l'envers), qui existait dans le rapport mais n'était pas affichée.
- Capture : `captures/2026-12-18-saut-apex.png`.

**Banc** (toutes les lignes hors saut sont identiques à la base ; la colonne genou révèle des cas qui existaient déjà)
```
scénario                  flèche              bras               sol             genou            glisse           saccade
idle                          ok                ok                ok                ok                ok                ok
marche                        ok                ok                ok                ok      0.3cm@1.97                 ok
course                        ok                ok                ok                ok      0.5cm@0.47       1.2  @2.6  
transitions                   ok                ok                ok                ok      2.8cm@2.57       6.9  @1.45 
virage_course                 ok      0.2cm@2.15                 ok                ok      0.6cm@1.25       2.0  @2.6  
fauche                        ok      8.5cm@0.05                 ok                ok                ok     16.0  @0.58 
combo                         ok     10.3cm@0.43                 ok                ok                ok    125.0  @1.57 
combo_marche                  ok      9.8cm@0.93                 ok                ok      0.3cm@1.97      69.9  @1.08 
combo_course                  ok     11.3cm@1.43                 ok                ok      0.5cm@0.47     137.2  @2.12 
esc_monte                     ok                ok                ok                ok      0.2cm@1.92      15.6  @1.8  
esc_descend                   ok                ok                ok                ok      1.1cm@4.27      14.1  @2.4  
esc_course                    ok                ok      3.7cm@0.83      20.2cm@2.22       0.5cm@0.47      43.1  @2.3  
rampe_marche                  ok                ok                ok                ok      0.2cm@1.97       6.9  @3.25 
rampe_course                  ok                ok      1.9cm@2.57      19.0cm@2.47       0.5cm@0.47      13.7  @0.97 
rochers_marche                ok                ok                ok                ok      0.4cm@5.85       7.8  @2.5  
rochers_course                ok                ok                ok      5.0cm@1.93       0.5cm@0.47      14.2  @0.7  
devers                        ok                ok                ok                ok      0.3cm@4.3        9.7  @2.48 
chute                         ok                ok      2.4cm@1.3                  ok      0.2cm@2.5       13.0  @1.43 
mur                           ok                ok     20.0cm@0.23       9.9cm@1.2                  ok     36.6  @1.08 
saut                          ok                ok                ok                ok                ok      2.3  @0.77 
saut_court                    ok                ok                ok                ok                ok                ok
saut_course                   ok                ok      2.3cm@1.78       0.2cm@2.13       0.5cm@0.47       8.0  @1.08 
saut_marche                   ok                ok                ok                ok                ok      8.6  @1.08 
saut_rebond                   ok                ok                ok                ok                ok     21.3  @0.85 
saut_marche_esc                ok                ok                ok                ok      0.2cm@2.45      14.6  @0.68 
saut_coyote                   ok                ok                ok                ok      0.4cm@2.93      18.0  @1.13 
tete                          ok      2.2cm@1.83                 ok                ok                ok     74.1  @0.68 
tete_marche                   ok      5.8cm@0.92                 ok                ok                ok     95.4  @1.03 
tete_course                   ok      2.7cm@2.83                 ok                ok      0.5cm@2.98     128.0  @2.85
```

## Base (18/12/2026, 4 h)
Banc vert sur marche, course, virages, escalier (montée/descente), rampe 20°/30°, rochers, dévers, chute, mur. Restes connus : à-coup en course dans la descente d'escalier (≈43), la flèche n'a pas de collision avec le décor, attaques non adaptées au relief.

## Pistes (backlog moveset)
- Demi-tour à pleine course (dérapage, pivot), virage serré qui penche
- Départ (impulsion) et arrêt (pied planté, buste qui continue) dédiés
- Idle vivant : respiration de pierre, micro-ajustements, variations après quelques secondes
- Enjamber / escalader un rebord de 30 à 60 cm
- Glissade sur pente raide, sol glissant
- Équilibre sur poutre / crête étroite
- Sons de pas selon le sol, poussière selon la vitesse
- Caméra : regard anticipé dans la direction de course, cadrage en pente
- Genou à l'envers déjà présent en course dans l'escalier (20 cm), la rampe (19 cm), les rochers (5 cm) et contre le mur (10 cm) — révélé par la nouvelle colonne du banc
- Saut : saccade de 18 à 21 au rebond immédiat et au saut coyote (décollage depuis l'écrasement de réception) ; lisser la sortie de LANDC au décollage
- Saut : vérifier au toucher sur téléphone (bouton SAUT à côté de TÊTE) ; régler hauteur et anticipation à l'œil, éventuellement curseurs dans Réglages
- Saut : la flèche ne réagit pas au saut (rebond de la flèche au décollage et à la réception)
- Sauter sur une marche haute ou un rocher : aujourd'hui le mur bloque à 30 cm au-dessus du corps en l'air ; tester la montée sur un rebord de 60 cm
- Saut + attaque en l'air : à décider (aujourd'hui l'arme et la tête sont possibles en l'air, non testé)

