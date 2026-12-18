# Journal du proto Ankou

Chaque séance de polish ajoute une entrée en haut : date, recherche faite (avec sources), changement fait, résultat du banc de test (`tools/qa.py`).

## Règles de travail
- Focus **moveset hors combat** (marche, course, transitions, relief, saut, réception, demi-tour, arrêt…). Ne pas toucher aux attaques ni au coup de tête.
- Petits pas : 1 ou 2 améliorations par séance, vérifiées. Si le banc régresse sur la locomotion, on annule.
- Code : jamais de commentaire `//` en fin de ligne suivi de code ; utiliser `/* … */`.
- Granit : lourd, inertie, impacts au sol. Course nerveuse façon Mario.

## 18/12/2026, 8 h 45 — Passe caméra (séance manuelle, à la demande de Jérémy)

**Constat** : sur téléphone en portrait, l'objectif « 200 mm » (7° vertical) ne laissait que ≈ 3 m de large autour du perso ; caméra centrée sur le perso (rien devant en course), suivi vertical aussi raide que l'horizontal, recentrage seulement à l'arrêt.

**Changé** (`web/index.html`, `camUpd`)
- Cadrage selon le format : on garde au moins 5,4 m de large autour du perso ; en portrait l'objectif s'ouvre (7° → ≈ 11°), la distance se calcule, la caméra monte (inclinaison 0,5 → 0,8 rad). Paysage presque inchangé. La molette règle un zoom relatif.
- Regard vers l'avant : la cible devance le perso dans le sens du déplacement (jusqu'à 1,7 m en course, × 1,25 en portrait), lissée.
- Suivi : horizontal λ 7, vertical λ 3,5 (marches et bosses ne secouent plus l'image).
- Recentrage façon Mario Odyssey : seulement la composante latérale, proportionnel à la vitesse, jamais de demi-tour de caméra quand on court vers elle ; l'inclinaison revient seule à sa valeur 3 s après un glisser.
- Verrouillage inchangé (inclinaison + 0,05).

**Pistes caméra** : anticipation verticale en saut et dans les escaliers, collision avec le décor, cadrage serré à l'arrêt prolongé, petit roulis dans les virages en course.

## 18/12/2026, 7 h 30 — Arrêt de course (freinage court, buste qui continue)

**Recherche** — sujet : l'arrêt après une course (backlog « départ et arrêt dédiés »).
- Super Mario 64 (code décompilé, wiki Ukikipedia) : stick lâché, la vitesse baisse de 1 par image (30 i/s) sur sol plat, cible 0 ; au-dessus de 16 (la moitié de la vitesse max de 32) Mario passe dans une action dédiée **Braking**, en dessous **Decelerating**. Décélération linéaire, pas exponentielle. [Walking](https://ukikipedia.net/wiki/Walking)
- Animation de transition (Valve/Source) : les transitions se règlent en multiples de 6 images ; 6 à 12 images pour ce qui doit être réactif, **18 à 24 images pour un arrêt**, parce que le perso porte sa vitesse dans l'arrêt et que les images en plus « vendent le poids » ; on peut ajouter 6 à 12 images de follow-through **interruptible**. [Designing animation for speed](https://gamedeveloper.com/art/opinion-designing-animation-for-speed)
- Erreurs courantes : ne pas couper un arrêt avant la fin de son écrasement ; un stick qui passe par le centre ne doit pas déclencher un faux arrêt ; pas de déplacement de racine pendant l'idle (sinon les pieds glissent). [Common mistakes in game animation](https://www.gamedeveloper.com/programming/common-mistakes-in-game-animation)
- Daniel Holden : vitesse lissée par ressort critique, et un peu de glisse vaut mieux qu'une pose cassée ; marche ≈ 1,75 m/s, course ≈ 4 m/s en capture. [Code vs data driven displacement](https://theorangeduck.com/page/code-vs-data-driven-displacement)
- Constat sur le proto avant changement : stick lâché à 5,2 m/s, la vitesse décroissait en exponentielle (λ 4,5) : 1,03 s et 1,11 m pour s'arrêter, jambes qui pédalent au ralenti, aucun moment d'arrêt lisible ; le pied d'appui glissait de 2,1 cm/image (le cycle repasse en marche, l'appui s'allonge pendant que le corps avance encore).

**Changé** (`web/index.html`)
- Nouvel **arrêt de course** : stick lâché à plus de 2,8 m/s (comme le seuil de dérapage) → freinage **linéaire** à 13 m/s² : 0,40 s (24 images) et 1,0 m depuis la pleine course. En marche rien ne change (0,62 s, granit lourd).
- Pendant le freinage, la **cadence tient** (85 % de la vitesse de départ) et la foulée raccourcit ; le cycle reste « course » puis redescend en douceur (vitesse de cycle qui retombe en exp(−5 t)). Résultat : plus de pied qui glisse à l'arrêt (2,1 → 0,5 cm, la valeur normale de course).
- Au moment où il se plante (vitesse ≤ 0,2 m/s) : **buste qui continue** vers l'avant (ressort sous-amorti k 140, c 11 : ≈ 7,4° en avant puis 1,3° en arrière, posé en ≈ 0,5 s), bassin qui tasse (5,5 cm, via la réception existante), appui sourd, poussière aux deux pieds, petite secousse. Tout est dosé selon la vitesse de départ.
- Interruptible : stick repoussé → on repart ; saut, attaque, verrouillage, chute → l'arrêt s'efface. Le buste penché en arrière pendant le freinage vient du terme d'accélération existant.
- Affichage du mode : « arrêt ». Outil `STOP_TEST(joy)` (durée, distance, angle du buste) pour la prochaine séance.
- Banc : 6 scénarios `arret_course`, `arret_marche`, `arret_relance`, `arret_saut`, `arret_esc`, `arret_rampe`.
- Capture : `captures/2026-12-18-arret-course.png` (course, freinage, pied planté, buste qui continue, posé).

**Banc** (lignes existantes identiques à la séance précédente à ±0,3 près, bruit du banc ; scénarios d'arrêt mesurés avant le changement : `arret_course` glisse 2,1 cm ; `arret_relance` glisse 2,1 cm, saccade 1,2 ; `arret_saut` glisse 1,3 cm ; `arret_esc` saccade 21,8, genou 7,6 cm ; `arret_rampe` saccade 13,7, genou 5,6 cm)
```
scénario                  flèche              bras               sol             genou            glisse           saccade            recule
idle                          ok                ok                ok                ok                ok                ok                ok
marche                        ok                ok                ok                ok      0.3cm@1.97                 ok                ok
course                        ok                ok                ok                ok      0.5cm@0.47       1.2  @2.6                  ok
transitions                   ok                ok                ok                ok      2.8cm@2.57       6.9  @1.45                 ok
virage_course                 ok      0.2cm@2.15                 ok                ok      0.6cm@1.25       2.0  @2.6                  ok
fauche                        ok      8.5cm@0.05                 ok                ok                ok     16.0  @0.58                 ok
combo                         ok     10.3cm@0.43                 ok                ok                ok    125.1  @1.57                 ok
combo_marche                  ok      9.8cm@0.93                 ok                ok      0.3cm@1.97      69.9  @1.08                 ok
combo_course                  ok     11.3cm@1.43                 ok                ok      0.5cm@0.47     137.2  @2.12                 ok
esc_monte                     ok                ok                ok                ok      0.2cm@1.92      15.6  @1.8                  ok
esc_descend                   ok                ok                ok                ok      1.1cm@4.27      14.1  @2.4                  ok
esc_course                    ok                ok      3.4cm@0.83      20.2cm@2.22       0.5cm@0.47      43.1  @2.3                  ok
rampe_marche                  ok                ok                ok                ok      0.2cm@1.97       6.9  @3.25                 ok
rampe_course                  ok                ok      1.9cm@2.57      19.0cm@2.47       0.5cm@0.47      13.7  @0.97                 ok
rochers_marche                ok                ok                ok                ok      0.4cm@5.85       7.8  @2.5                  ok
rochers_course                ok                ok                ok      5.0cm@1.93       0.5cm@0.47      14.2  @0.7                  ok
devers                        ok                ok                ok                ok      0.3cm@4.3        9.7  @2.48                 ok
chute                         ok                ok      2.4cm@1.3                  ok      0.2cm@2.5       13.0  @1.43                 ok
mur                           ok                ok     19.8cm@0.23       9.9cm@1.2                  ok     36.6  @1.08                 ok
saut                          ok                ok                ok                ok                ok      2.3  @0.77                 ok
saut_court                    ok                ok                ok                ok                ok                ok                ok
saut_course                   ok                ok      2.3cm@1.78       0.2cm@2.13       0.5cm@0.47       8.0  @1.08                 ok
saut_marche                   ok                ok                ok                ok                ok      8.6  @1.08                 ok
saut_rebond                   ok                ok                ok                ok                ok     21.3  @0.85                 ok
saut_marche_esc                ok                ok                ok                ok      0.2cm@2.45      14.6  @0.68                 ok
saut_coyote                   ok                ok                ok                ok      0.4cm@2.93      18.0  @1.13                 ok
demitour_course                ok      1.1cm@1.43                 ok                ok      0.5cm@0.47       0.8  @1.9                  ok
demitour_marche                ok                ok                ok                ok      0.6cm@1.97       9.5  @1.22       0.7m/s@1.22 
demitour_lache                ok      0.9cm@1.48                 ok                ok      0.5cm@0.47                 ok                ok
demitour_saut                 ok      0.5cm@1.38                 ok      3.1cm@2.25       0.5cm@0.47      14.6  @2.08                 ok
demitour_esc                  ok      0.1cm@1.33       5.2cm@1.63      19.5cm@2.03       0.7cm@1.78      32.4  @2.13                 ok
arret_course                  ok                ok                ok                ok      0.5cm@0.47       8.9  @1.58                 ok
arret_marche                  ok                ok                ok                ok                ok                ok                ok
arret_relance                 ok                ok                ok                ok      0.5cm@0.47       2.0  @1.37                 ok
arret_saut                    ok                ok                ok                ok      0.5cm@0.47       2.2  @2.07                 ok
arret_esc                     ok                ok      3.4cm@0.83       7.6cm@0.63       0.5cm@0.47      23.2  @1.13                 ok
arret_rampe                   ok                ok      0.3cm@0.67       5.6cm@0.63       0.5cm@0.47      13.7  @0.97                 ok
tete                          ok      2.2cm@1.83                 ok                ok                ok     74.1  @0.68                 ok
tete_marche                   ok      5.8cm@0.92                 ok                ok                ok     95.4  @1.03                 ok
tete_course                   ok      2.7cm@2.83                 ok                ok      0.5cm@2.98     128.0  @2.85                 ok
```

## 18/12/2026, 6 h 30 — Demi-tour à pleine course (dérapage puis pivot)

**Recherche** — sujet : le demi-tour en course d'un perso lourd mais nerveux.
- Super Mario 64 (code décompilé, wiki Ukikipedia) : le dérapage « Turning Around » se déclenche quand le stick est tiré en arrière et que la vitesse est ≥ 16, soit la moitié de la vitesse max de 32 ; sa durée dépend de la vitesse au départ ; depuis le dérapage, A donne le side flip (vitesse avant 8, vitesse verticale 62, orienté vers le stick). Hors dérapage, le corps ne tourne que de 11,25° par image (30 i/s), le freinage normal est de 1 par image. [Turning Around](https://ukikipedia.net/wiki/Special:MobileDiff/17027...18182) · [Walking](https://ukikipedia.net/wiki/Walking) · [Side Flip](https://ukikipedia.net/wiki/Side_Flip). De mémoire du code (non revérifié ici) : seuil d'angle ≈ 100°, freinage 2 par image en dérapage (≈ 0,5 s depuis la vitesse max).
- Animation de transition : le demi-tour est le moment où le perso « décide » ; un perso affirmé tourne sans regarder d'abord ; la force de la poussée du stick peut doser la transition ; il faut peu d'images pour rester réactif. [Growing game animation — transitions & player input](https://www.gamedeveloper.com/art/opinion-growing-game-animation---transitions-player-input)
- Constat sur le proto avant changement : à 5,2 m/s, la direction de déplacement s'inversait instantanément et le corps pivotait de 180° en ~5 images en gardant toute sa vitesse → 4,7 m/s de déplacement à reculons et un à-coup de rotation de tout le corps (saccade 13 sur bassin/buste/bras). Aucun poids.

**Changé** (`web/index.html`)
- Nouveau **dérapage** : si on tire le stick à plus de 110° de la direction du corps à plus de 2,8 m/s (≈ la moitié de la course, comme Mario), l'Ankou continue tout droit en freinant à 18 m/s² (≈ 0,24 s depuis 5,2 m/s) : buste en arrière, jambe de tête tendue devant (talon qui racle), jambe arrière pliée, bassin 10 cm plus bas, poussière aux pieds toutes les 45 ms, raclement (bruit filtré passe-bande 900 → 300 Hz), petite secousse caméra.
- Puis **pivot** de 0,18 s en courbe douce (pas d'à-coup), appui sourd + poussière, et relance à 2 m/s vers la nouvelle direction (l'accélération normale prend le relais). Total ≈ 0,42 s : plus court que Mario 64 pour garder la course nerveuse, assez long pour lire la masse.
- Stick lâché pendant le dérapage = freinage jusqu'à l'arrêt, sans pivot. Stick revenu vers l'avant = on annule. Saut pendant le dérapage = saut normal (le dérapage s'efface). Pas de dérapage en marche, en verrouillage, en l'air ou en attaque.
- Pieds non verrouillés pendant le dérapage (ils glissent, c'est voulu) ; la cadence de pas est ralentie de 80 %.
- Affichage du mode : « dérapage », « demi-tour ».
- Banc : 5 scénarios `demitour_course`, `demitour_marche`, `demitour_lache`, `demitour_saut`, `demitour_esc` ; nouvelle mesure et colonne **recule** (vitesse de déplacement à reculons du corps, m/s) dans `tools/qa.py`.
- Captures : `captures/2026-12-18-demitour-derapage.png`, `captures/2026-12-18-demitour-pivot.png`.

**Banc** (lignes existantes identiques à la séance précédente ; même scénario sans dérapage, mesuré avant : `demitour_course` saccade 13,2 et recule 4,7 m/s ; `demitour_esc` saccade 48,6, genou 20,4 cm, recule 4,7 m/s ; `demitour_saut` saccade 20,3, pied sous le sol 7,5 cm)
```
scénario                  flèche              bras               sol             genou            glisse           saccade            recule
idle                          ok                ok                ok                ok                ok                ok                ok
marche                        ok                ok                ok                ok      0.3cm@1.97                 ok                ok
course                        ok                ok                ok                ok      0.5cm@0.47       1.2  @2.6                  ok
transitions                   ok                ok                ok                ok      2.8cm@2.57       6.9  @1.45                 ok
virage_course                 ok      0.2cm@2.15                 ok                ok      0.6cm@1.25       2.0  @2.6                  ok
fauche                        ok      8.5cm@0.05                 ok                ok                ok     16.0  @0.58                 ok
combo                         ok     10.3cm@0.43                 ok                ok                ok    125.0  @1.57                 ok
combo_marche                  ok      9.8cm@0.93                 ok                ok      0.3cm@1.97      69.9  @1.08                 ok
combo_course                  ok     11.3cm@1.43                 ok                ok      0.5cm@0.47     137.2  @2.12                 ok
esc_monte                     ok                ok                ok                ok      0.2cm@1.92      15.6  @1.8                  ok
esc_descend                   ok                ok                ok                ok      1.1cm@4.27      14.1  @2.4                  ok
esc_course                    ok                ok      3.6cm@0.83      20.2cm@2.22       0.5cm@0.47      43.1  @2.3                  ok
rampe_marche                  ok                ok                ok                ok      0.2cm@1.97       6.9  @3.25                 ok
rampe_course                  ok                ok      1.9cm@2.57      19.0cm@2.47       0.5cm@0.47      13.7  @0.97                 ok
rochers_marche                ok                ok                ok                ok      0.4cm@5.85       7.8  @2.5                  ok
rochers_course                ok                ok                ok      5.0cm@1.93       0.5cm@0.47      14.2  @0.7                  ok
devers                        ok                ok                ok                ok      0.3cm@4.3        9.7  @2.48                 ok
chute                         ok                ok      2.4cm@1.3                  ok      0.2cm@2.5       13.0  @1.43                 ok
mur                           ok                ok     19.9cm@0.23       9.9cm@1.2                  ok     36.6  @1.08                 ok
saut                          ok                ok                ok                ok                ok      2.3  @0.77                 ok
saut_court                    ok                ok                ok                ok                ok                ok                ok
saut_course                   ok                ok      2.3cm@1.78       0.2cm@2.13       0.5cm@0.47       8.0  @1.08                 ok
saut_marche                   ok                ok                ok                ok                ok      8.6  @1.08                 ok
saut_rebond                   ok                ok                ok                ok                ok     21.3  @0.85                 ok
saut_marche_esc                ok                ok                ok                ok      0.2cm@2.45      14.6  @0.68                 ok
saut_coyote                   ok                ok                ok                ok      0.4cm@2.93      18.0  @1.13                 ok
demitour_course                ok      1.2cm@1.43                 ok                ok      0.5cm@0.47       0.8  @1.9                  ok
demitour_marche                ok                ok                ok                ok      0.6cm@1.97       9.5  @1.22       0.7m/s@1.22 
demitour_lache                ok      1.0cm@1.45                 ok                ok      0.5cm@0.47                 ok                ok
demitour_saut                 ok      0.5cm@1.38                 ok      3.1cm@2.25       0.5cm@0.47      14.6  @2.08                 ok
demitour_esc                  ok      0.1cm@1.33       5.2cm@1.63      19.5cm@2.03       0.7cm@1.78      32.4  @2.13                 ok
tete                          ok      2.2cm@1.83                 ok                ok                ok     74.1  @0.68                 ok
tete_marche                   ok      5.8cm@0.92                 ok                ok                ok     95.4  @1.03                 ok
tete_course                   ok      2.7cm@2.83                 ok                ok      0.5cm@2.98     128.0  @2.85                 ok
```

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
- Virage serré qui penche (à pleine course, sans aller jusqu'au dérapage)
- Départ (impulsion) dédié : premier pas qui pousse, buste en avant (l'arrêt est fait)
- Arrêt : la pose du pied planté reste celle du cycle (à 0,38 s la jambe arrière est encore en l'air) ; essayer une vraie pose « pied de tête planté devant, jambe arrière qui ramène » et un pas de rattrapage si le pied libre est loin
- Arrêt : petite saccade (8,9, mollet droit) au moment où il se plante ; saccade 23 dans l'escalier pendant la course (déjà 22 avant)
- Arrêt : régler à l'œil sur téléphone (seuil 2,8 m/s, 13 m/s², buste 7°) ; arrêt intermédiaire depuis la marche rapide ?
- Arrêt : la flèche pourrait partir en avant par inertie puis revenir (même ressort que le buste)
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
- Demi-tour : side flip (saut pendant le dérapage = saut arrière vrillé, plus haut, vers le stick) comme Mario 64
- Demi-tour : régler la pose à l'œil (talon qui racle plus visible, pied de tête au sol) ; le bras gauche frôle le buste de 1,2 cm quand le buste part en arrière
- Demi-tour dans l'escalier : pied 5 cm sous le sol à la relance (1,63 s) et genou à l'envers 19,5 cm (déjà présent en course dans l'escalier)
- Demi-tour en marche : petite saccade (9,5) et 0,7 m/s à reculons pendant 1 image — ralentir un peu le pivot en marche (granit)
- Demi-tour : traces de raclement au sol (décalcomanie qui s'efface) et flèche qui part en avant par inertie puis revient
