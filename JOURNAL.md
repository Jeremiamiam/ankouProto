# Journal du proto Ankou

Chaque séance de polish ajoute une entrée en haut : date, recherche faite (avec sources), changement fait, résultat du banc de test (`tools/qa.py`).

## Règles de travail
- Focus **moveset hors combat** (marche, course, transitions, relief, saut, réception, demi-tour, arrêt…). Ne pas toucher aux attaques ni au coup de tête.
- Petits pas : 1 ou 2 améliorations par séance, vérifiées. Si le banc régresse sur la locomotion, on annule.
- Code : jamais de commentaire `//` en fin de ligne suivi de code ; utiliser `/* … */`.
- Granit : lourd, inertie, impacts au sol. Course nerveuse façon Mario.

## Base (18/12/2026, 4 h)
Banc vert sur marche, course, virages, escalier (montée/descente), rampe 20°/30°, rochers, dévers, chute, mur. Restes connus : à-coup en course dans la descente d'escalier (≈43), la flèche n'a pas de collision avec le décor, attaques non adaptées au relief.

## Pistes (backlog moveset)
- Saut avec anticipation, apex, réception lourde ; coyote time, buffer d'entrée
- Demi-tour à pleine course (dérapage, pivot), virage serré qui penche
- Départ (impulsion) et arrêt (pied planté, buste qui continue) dédiés
- Idle vivant : respiration de pierre, micro-ajustements, variations après quelques secondes
- Enjamber / escalader un rebord de 30 à 60 cm
- Glissade sur pente raide, sol glissant
- Équilibre sur poutre / crête étroite
- Sons de pas selon le sol, poussière selon la vitesse
- Caméra : regard anticipé dans la direction de course, cadrage en pente
