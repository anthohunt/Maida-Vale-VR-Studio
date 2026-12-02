# Revue 02/12 — Maida-Vale-VR-Studio : terminé

- Branche : https://github.com/anthohunt/Maida-Vale-VR-Studio/tree/revue-0212
- Run CI (vert, commit b2bc99d) : https://github.com/anthohunt/Maida-Vale-VR-Studio/actions/runs/46905722607
- Audit complet : [docs/audit-0212.md](audit-0212.md) (33 critiques : 10 hautes, 11 moyennes, 12 basses)
- `main` n'a pas été touchée. Aucun réglage GitHub ni service en ligne n'a été modifié.

## Ce qui a été fait

1. **Fusion de `refonte` dans `revue-0212`.** La branche `refonte` d'Anthony avait déjà réécrit le README : accroche, démo filmée dans le casque, schéma d'architecture, publications, état du projet, version FR. Elle corrigeait la majorité des critiques mais n'avait jamais été fusionnée. Elle est fusionnée telle quelle, sans réécriture.
2. **README EN et FR.** J'ai ajouté :
   - une barre de liens (les deux articles et la fiche du projet) ;
   - un avertissement en tête : « le code source est privé » ;
   - la période (2022–2023, tirée de la légende de la démo et de l'année des articles) ;
   - une section Licence (« tous droits réservés »).
3. **Tests et CI.** `tests/test_showcase.py` contient 14 tests pytest :
   - les liens locaux et les images existent ;
   - chaque image a un texte alternatif ;
   - chaque README a un seul H1 et un lien vers l'autre langue ;
   - EN et FR ont la même structure et les mêmes liens externes ;
   - les SVG sont bien formés et ont un titre ;
   - les fichiers publiés ne contiennent ni e-mail, ni IP, ni chemin local, ni clé, ni nom de constructeur interdit.

   Le workflow `.github/workflows/ci.yml` lance ces tests. Il est vert.
4. **Audit.** Il est commité dans `docs/audit-0212.md`. Le README ne le cite pas.

## Statut de chaque critique de l'audit

| # | Sév. | Critique | Statut |
|---|---|---|---|
| 1 | Haute | `.claude/settings.json` public (bypassPermissions, liste blanche totale) | **à valider par Anthony** : fichier de session de cette revue, je l'ai laissé pour ne pas casser l'orchestration. Geste : ne pas le fusionner dans `main` (`git checkout main -- .claude` ou l'exclure du merge), puis supprimer la branche `revue-0212` après fusion. |
| 2 | Haute | E-mail en dur dans settings.json et comme auteur des commits | **à valider par Anthony** : cette adresse est déjà publique sur ingevision.cloud. Elle disparaît avec le geste du n° 1. Les auteurs des commits ne sont pas changés, car je ne réécris pas l'historique. |
| 3 | Haute | La bonne version du README dort sur `refonte` | **fait** sur `revue-0212` ; la fusion dans `main` est **à valider par Anthony** |
| 4 | Haute | Aucun visuel ni démo | **fait** : `docs/demo.webp`, une vraie capture dans le casque (Quest 2, 2022), et `docs/architecture.svg` |
| 5 | Haute | Contradiction client/serveur | **fait** : le schéma et le texte distinguent le client Quest, le serveur Unity et Reaper |
| 6 | Haute | Audio, relecture et OSC promis sans preuve | **fait** : l'audio passe par Reaper et JackTrip, l'OSC sert aux données d'avatar |
| 7 | Haute | Rien n'est vérifiable | **fait en partie** : démo, schéma et deux articles sont liés. Le code reste privé. Publier un extrait de code est **à valider par Anthony**. |
| 8 | Haute | La description GitHub ne correspond pas au README | **fait** : la première phrase du README reprend la description |
| 9 | Haute | Le nom « Maida Vale » n'est pas expliqué | **fait** : « Studio 4 at BBC Maida Vale » |
| 10 | Haute | La fiche du site affiche « Code : Public » | **à valider par Anthony** (geste de production n° 1) |
| 11 | Moyenne | Formulations hésitantes (« or… or… ») | **fait** |
| 12 | Moyenne | « Emotion detection » surévalué | **fait** : il ne reste que le suivi du visage et des yeux sur Quest Pro |
| 13 | Moyenne | Instruments survendus | **fait** : seule l'apparition d'un modèle de piano ou de guitare est décrite |
| 14 | Moyenne | Ni plateforme ni stack | **fait** : ligne Stack |
| 15 | Moyenne | Trois H1 | **fait**, et vérifié par un test |
| 16 | Moyenne | Liste de fichiers au lieu d'une architecture | **fait** : schéma et section « Using it » |
| 17 | Moyenne | Ni période ni statut | **fait** : 2022–2023 et « no longer developed » |
| 18 | Moyenne | Aucune publication | **fait** : JAES 2023 et AES 2023. Le BibTeX n'est **pas fait** : eprints.whiterose.ac.uk et aes.org sont bloqués par le réseau de la session, et je ne cite pas de références que je n'ai pas vérifiées. |
| 19 | Moyenne | og:image de la fiche = affiche d'un autre projet (Boucle) | **à valider par Anthony** (geste de production n° 2) |
| 20 | Moyenne | La fiche projet n'a aucun visuel | **à valider par Anthony** (geste de production n° 3) |
| 21 | Moyenne | La fiche recopie l'ancien README | **à valider par Anthony** (geste de production n° 4) |
| 22 | Moyenne | Topics incomplets | **à valider par Anthony** (voir les réglages proposés) |
| 23 | Basse | Fautes et anglicismes | **fait** : le texte fautif a été remplacé |
| 24 | Basse | TestDummyData présenté comme une fonctionnalité | **fait** : retiré |
| 25 | Basse | Phrases creuses | **fait** |
| 26 | Basse | Ordre de liste incohérent | **fait** : la liste a été supprimée |
| 27 | Basse | Pas de licence | **fait** : section Licence « all rights reserved ». Aucun fichier LICENSE n'est ajouté : il n'y a pas de code à licencier. |
| 28 | Basse | Issues activées, aucune release | **à valider par Anthony** : désactiver les issues. La release « showcase » n'est **pas faite** : il n'y a rien à livrer. |
| 29 | Basse | Branches et messages de commit en français | Mes commits sont en anglais. Supprimer `refonte` et `revue-0212` après fusion est **à valider par Anthony**. |
| 30 | Basse | Identité d'auteur incohérente dans l'historique | **non fait** : il faudrait réécrire l'historique de `main`, ce qui est interdit |
| 31 | Basse | Dépôt de 6 Mo pour un fichier de 3 Ko | **à valider par Anthony** : la taille devient cohérente une fois `refonte` fusionnée dans `main` (les images de démo pèsent environ 0,7 Mo) |
| 32 | Basse | Dépôt non épinglé sur le profil | **à valider par Anthony** (réglage de profil) |
| 33 | Basse | L'image du site porte un texte français | **fait** : le README utilise `docs/demo.webp` (EN), pas cette image |

## Réglages GitHub proposés (non appliqués)

- **Description** : garder l'actuelle, elle est juste et alignée sur le README. « Musicians in separate rooms play together in VR, as avatars in a virtual Studio 4 of BBC Maida Vale, hearing its measured acoustics. »
- **Topics** : `virtual-reality`, `networked-music`, `unity`, `meta-quest`, `avatars`, `passthrough`, `ambisonics`, `binaural-audio`, `osc`, `showcase`
  ```
  gh api -X PUT repos/anthohunt/Maida-Vale-VR-Studio/topics -f "names[]=virtual-reality" -f "names[]=networked-music" -f "names[]=unity" -f "names[]=meta-quest" -f "names[]=avatars" -f "names[]=passthrough" -f "names[]=ambisonics" -f "names[]=binaural-audio" -f "names[]=osc" -f "names[]=showcase"
  ```
- **Site** : `https://ingevision.cloud/?lang=en&p=maida-vale` (inchangé)
- **Issues** : désactiver : `gh api -X PATCH repos/anthohunt/Maida-Vale-VR-Studio -F has_issues=false`
- **Profil** : épingler Maida-Vale-VR-Studio.

## Gestes de production à valider (ingevision.cloud et dépôt)

1. Fiche `?p=maida-vale`, bloc « At a glance » : remplacer « Code : Public, on GitHub » par « Code : private (showcase on GitHub) ».
2. Fiche `?p=maida-vale` : remplacer `og:image` (actuellement `fiches/boucle/assets/boucle-poster-en.jpg`) par `https://ingevision.cloud/img/maida-vale.webp`.
3. Fiche `?p=maida-vale` : afficher `img/maida-vale.webp`, ou la démo `docs/demo.webp` du dépôt.
4. Template `gm-maida-vale` : régénérer le texte à partir du nouveau README (il contient encore « This project represents the client-side… »).
5. Dépôt :
   - fusionner `revue-0212` dans `main` **sans** `.claude/settings.json` ;
   - supprimer ensuite les branches `refonte`, `revue-0212` et `claude/revue-maida-vale-vr-akezex`.
