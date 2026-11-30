<img src="logo.svg" width="96" alt="Logo : un disque à quatre pavés B, R, J, V">

# Simon

![Aperçu du projet](apercu.png)

Le jeu Simon en Python : l'ordinateur montre une suite de couleurs, je dois la
répéter, et la suite s'allonge d'une couleur à chaque manche réussie. Je l'ai fait
en Terminale NSI, pendant le chapitre sur les piles et les files, pour me servir
d'une file dans un vrai programme.

## Comment ça marche

La suite de couleurs est rangée dans une **file** (`file.py`) : le premier
élément entré est le premier sorti, comme une file d'attente. C'est exactement
l'ordre du jeu : la première couleur montrée est la première à rejouer.

```
enfiler →  [ bleu | rouge | rouge | vert ]  → défiler
            dernière                première
```

- `ajout(f)` tire une couleur au hasard et l'enfile à la fin.
- Pour **montrer** la suite, il faut la lire sans la perdre : on défile chaque
  couleur, on l'affiche, et on l'enfile dans une deuxième file, `stock`. À la
  fin, on renfile tout depuis `stock` : la file d'origine est intacte.
- Pendant le tour du joueur, chaque couleur jouée est comparée à
  `f.defiler()`. Si c'est la bonne, elle part dans `stock` ; sinon la partie
  s'arrête et `vider(f)` efface la file. Si toute la suite est réussie, on la
  remet en place depuis `stock`, le score augmente et on ajoute une couleur.

La classe `File` n'utilise que `enfiler`, `defiler` et `estvide` : le jeu ne
regarde jamais à l'intérieur de la liste.

## Mode d'emploi

- **Nouvelle partie** lance une suite d'une couleur.
- Regardez les pavés s'allumer, chacun avec sa note : vert (aigu), rouge,
  jaune, bleu (grave). Quand vous jouez, la note dure aussi longtemps que
  quand la suite est montrée.
- Rejouez la suite en cliquant sur les pavés, ou au clavier avec **B**, **R**,
  **J**, **V**. La ligne sous les pavés compte où vous en êtes (« À vous : 2 sur
  4 »).
- Une erreur : un son grave, la bonne couleur est indiquée et le score final
  s'affiche.

## Captures

| Au lancement | Une défaite |
| --- | --- |
| ![Au lancement](captures/depart.png) | ![Défaite](captures/perdu.png) |

## Ce que j'ai appris

Une file ne se parcourt pas comme une liste : on ne peut voir que le premier
élément, et le regarder l'enlève. Pour relire la suite sans la détruire, il faut
une file de stockage et la remettre en place après. C'est ce va-et-vient entre
deux files qui fait tourner tout le jeu.

## Qui a écrit quoi

La classe `File` et le jeu en console (`ajout`, `vider`, `affich_seq`,
`tour_de_jeu`, `jeu`) sont de moi. L'interface graphique (classe `AppliSimon` et
ce qui la précède) et les sons ont été écrits par une IA (Claude) et reprennent
la même logique de file. Le logo est dessiné par moi et mis en SVG par l'IA ;
`icone.png` en est la version pour la fenêtre.

## Lancer

```bash
python simon.py
```

`file.py` doit rester dans le même dossier, et `icone.png` aussi pour l'icône
de la fenêtre. Tkinter est fourni avec Python.
Windows seulement : le son passe par `winsound` et l'interface utilise la police
Bahnschrift.

---

Pierre Dunand-Chatellet — [tous mes projets](https://dunandchatellet.fr/projets.html)
