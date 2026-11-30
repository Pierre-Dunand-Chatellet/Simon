# Simon

![Aperçu du projet](apercu.png)

Le jeu Simon en Python : l'ordinateur montre une suite de couleurs, il faut la
répéter, et la suite s'allonge d'une couleur à chaque manche réussie. La suite est
rangée dans une file (`file.py`) : on la relit en la défilant puis en la
renfilant, sans la perdre.

On joue à la souris ou au clavier (touches B, R, J, V). Chaque couleur a sa note.

**Qui a écrit quoi :** la classe `File` et le jeu en console (`ajout`, `vider`,
`affich_seq`, `tour_de_jeu`, `jeu`) sont de moi. L'interface graphique (classe
`AppliSimon` et ce qui la précède) a été écrite par une IA (Claude) et reprend la
même logique de file.

## Lancer

```bash
python simon.py
```

`file.py` doit rester dans le même dossier. Tkinter est fourni avec Python.
Windows seulement : le son passe par `winsound` et l'interface utilise la police
Bahnschrift.

---

Pierre Dunand-Chatellet — [tous mes projets](https://dunandchatellet.fr/projets.html)
