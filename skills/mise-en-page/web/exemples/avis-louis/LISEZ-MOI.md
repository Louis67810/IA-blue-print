# Les quiz de Louis

Louis juge des images ou des animations (oui / non / ça dépend, avec le pourquoi), copie ses réponses et les colle dans une conversation. C'est la méthode qui a le mieux transcrit son goût.

| Quiz | Page | Réponses |
|---|---|---|
| 1, pièces de la DA | `ton-avis.html` | `reponses-1.txt`, intégrées |
| 2, heros, couleurs, icônes | `quiz2/quiz-2.html` | `quiz2/reponses-2.txt`, intégrées |
| 3, animations (22 écrans) | `quiz3/quiz-3.html` | **attendues** |

Les réponses en cours sont gardées par le navigateur de l'ordinateur où il répond : elles ne passent pas d'un PC à l'autre. Finir le quiz sur le même PC, puis copier.

## Quand Louis colle ses réponses au quiz 3
Le texte commence par « Mes réponses (quiz 3, animations, 15/12) ». Une ligne par situation, avec une réponse par variante (A, B, C, D).
1. L'enregistrer tel quel dans `quiz3/reponses-3.txt`.
2. Regarder chaque variante citée dans `quiz3/quiz-3.html` (code : `quiz3/scenes.py`) avant de conclure : comparer le oui et le non d'une même situation, c'est la différence entre eux qui explique son choix.
3. Réécrire `illustrateur/web/ANIMATIONS.md` : les choix retenus, **avec leur nuance et leur contre-exemple**, les refus, ses mots exacts. Ce ne sont pas des lois. Retirer alors la mention « premiers essais ».
4. Les remarques sur le dessin, pas sur le mouvement (tags verts et violets, interrupteurs colorés…) vont dans `brief-illustration/references/regles.md` (R55 surtout), avec une ligne dans `journal-des-retours.md`.
5. Corriger `../site-sillage/` selon ses choix, `python construit.py`, et regarder la page à plusieurs instants (`film_page.py`).

`decisions/ajouter.py` ne lit que les quiz 1 et 2 (une réponse par image), pas celui-ci.
Refaire la page du quiz : `python -X utf8 page.py` dans `quiz3/`.
