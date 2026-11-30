from file import *
from random import randint
import os
import threading
import time
import tkinter as tk
import winsound                  # module Windows, inclus dans Python


def ajout(f):
    couleur = ("bleu", "rouge", "jaune", "vert")
    indice = randint(0, 3)
    f.enfiler(couleur[indice])
    return f

def vider(f):
    while not f.estvide():
        f.defiler()
          
def affichage(c):
    if c == "bleu":
        print("\033[34mBleu\033[0m")
    elif c == "rouge":
        print("\033[31mRouge\033[0m")
    elif c == "vert":
        print("\033[32mVert\033[0m")
    elif c == "jaune":
        print("\033[33mJaune\033[0m")

def affich_seq(f):
    stock = File()
    ajout(f)
    while not f.estvide():
        c = f.defiler()
        affichage(c)
        time.sleep(0.5)
        stock.enfiler(c)
    while not stock.estvide():
        f.enfiler(stock.defiler())
    for i in range(10):
            print("")
          
def saisie_joueur():
    c = str(input("Entrez la couleur (b, r, v, j) : "))
    if c == "b":
        return "bleu"
    elif c == "r":
        return "rouge"
    elif c == "v":
        return "vert"
    elif c == "j":
        return "jaune"
    return ""

def tour_de_jeu(f):
    affich_seq(f)
    stock = File()
    reussi = True
    while not f.estvide():
        c_joueur = saisie_joueur()
        c_seq = f.defiler()
        if c_joueur == c_seq:
            stock.enfiler(c_seq)
        else:
            vider(f)
            reussi = False
    while not stock.estvide():
        f.enfiler(stock.defiler())
    return reussi

def jeu():
    z = File()
    score = 0
    en_jeu = True
    while en_jeu:
        if tour_de_jeu(z):
            time.sleep(1)
            score += 1
        else:
            print("Perdu ! Fin de partie.")
            print("Vous avez ",score," point(s)")
            en_jeu = False


# --- Interface graphique ----------------------------------------------------

FOND, NOIR, BLANC, DOUX = "#eceff3", "#111111", "#ffffff", "#444a55"
BLEU, ROUGE_TEXTE = "#1f6feb", "#b3261e"
TITRE = ("Bahnschrift", 26, "bold")
CORPS = ("Bahnschrift", 12)
GRAS = ("Bahnschrift", 12, "bold")
# couleur : (normale, allumée, touche du clavier) ; même touches que saisie_joueur
PAVES = {"bleu": ("#1f6feb", "#a6c8ff", "b"), "rouge": ("#e5352b", "#ffb0aa", "r"),
         "jaune": ("#f5c400", "#fff3a0", "j"), "vert": ("#1e9e55", "#9debbd", "v")}
SONS = {"vert": 415, "rouge": 310, "jaune": 252, "bleu": 209}   # hertz, une note par couleur
SON_DEFAITE = (110, 700)                                         # hertz, millisecondes


def jouer_son(frequence, duree):
    # Beep bloque jusqu'à la fin de la note : joué à part pour ne pas figer la fenêtre
    threading.Thread(target=winsound.Beep, args=(frequence, duree), daemon=True).start()


def mettre_icone(fenetre):
    """Icône de la fenêtre : icone.png à côté du programme, ignorée si elle manque."""
    chemin = os.path.join(os.path.dirname(os.path.abspath(__file__)), "icone.png")
    if os.path.exists(chemin):
        fenetre.icone = tk.PhotoImage(file=chemin)      # garder une référence, sinon l'image disparaît
        fenetre.iconphoto(True, fenetre.icone)


def rectangle_arrondi(canvas, x1, y1, x2, y2, r, **options):
    points = [x1+r, y1, x2-r, y1, x2, y1, x2, y1+r, x2, y2-r, x2, y2,
              x2-r, y2, x1+r, y2, x1, y2, x1, y2-r, x1, y1+r, x1, y1]
    return canvas.create_polygon(points, smooth=True, **options)


class Bouton(tk.Canvas):
    """Bouton dessiné : ombre pleine, s'enfonce au clic, marche au clavier."""

    def __init__(self, parent, texte, commande, plein=False, largeur=130):
        super().__init__(parent, width=largeur + 6, height=50, bg=parent["bg"],
                         highlightthickness=0, takefocus=1, cursor="hand2")
        self.texte, self.commande, self.plein, self.largeur = texte, commande, plein, largeur
        self.enfonce = self.a_le_focus = False
        self.bind("<ButtonPress-1>", lambda e: self.enfoncer(True))
        self.bind("<ButtonRelease-1>", self.relacher)
        self.bind("<Return>", lambda e: self.commande())
        self.bind("<space>", lambda e: self.commande())
        self.bind("<FocusIn>", lambda e: self.marquer_focus(True))
        self.bind("<FocusOut>", lambda e: self.marquer_focus(False))
        self.dessiner()

    def dessiner(self):
        self.delete("all")
        l, d = self.largeur, (4 if self.enfonce else 0)
        if not self.enfonce:
            rectangle_arrondi(self, 6, 6, l + 4, 48, 10, fill=NOIR)
        rectangle_arrondi(self, 2 + d, 2 + d, l + d, 44 + d, 10, fill=NOIR if self.plein else BLANC,
                          outline=BLEU if self.a_le_focus else NOIR, width=3)
        self.create_text(l / 2 + 1 + d, 23 + d, text=self.texte, font=GRAS,
                         fill=BLANC if self.plein else NOIR)

    def enfoncer(self, etat):
        self.enfonce = etat
        self.dessiner()

    def relacher(self, event):
        if self.enfonce:
            self.enfoncer(False)
            if 0 <= event.x <= self.largeur + 6 and 0 <= event.y <= 50:
                self.commande()

    def marquer_focus(self, etat):
        self.a_le_focus = etat
        self.dessiner()


class AppliSimon:

    def __init__(self):
        self.f = File()
        self.stock = File()
        self.score = 0
        self.partie = 0               # change à chaque partie : coupe l'ancienne séquence
        self.a_vous = False
        fen = self.fenetre = tk.Tk()
        fen.title("Simon")
        mettre_icone(fen)
        fen.configure(bg=FOND, padx=28, pady=20)
        fen.resizable(False, False)

        haut = tk.Frame(fen, bg=FOND)
        haut.pack(fill="x")
        tk.Label(haut, text="Simon", font=TITRE, bg=FOND, fg=NOIR).pack(side="left")
        self.score_txt = tk.Label(haut, text="Score 0", font=("Bahnschrift", 16, "bold"),
                                  bg=FOND, fg=NOIR)
        self.score_txt.pack(side="right")

        self.paves = tk.Canvas(fen, width=344, height=344, bg=FOND, highlightthickness=0,
                               cursor="hand2")
        self.paves.pack(pady=(14, 0))
        for i, (nom, (couleur, _, touche)) in enumerate(PAVES.items()):
            x, y = (i % 2) * 174 + 2, (i // 2) * 174 + 2
            rectangle_arrondi(self.paves, x + 6, y + 6, x + 166, y + 166, 18, fill=NOIR)
            rectangle_arrondi(self.paves, x, y, x + 160, y + 160, 18, fill=couleur,
                              outline=NOIR, width=3, tags=(nom, nom + "_face"))
            self.paves.create_text(x + 24, y + 24, text=touche.upper(), font=("Bahnschrift", 14, "bold"),
                                   fill=NOIR, tags=(nom,))
            self.paves.tag_bind(nom, "<Button-1>", lambda e, n=nom: self.appui(n))
        fen.bind("<Key>", self.touche)

        self.info = tk.Label(fen, text="Répétez la suite de couleurs (clic ou touches B R J V).",
                             font=CORPS, bg=FOND, fg=DOUX, wraplength=344, justify="left",
                             height=2, anchor="nw")
        self.info.pack(fill="x", pady=(14, 8))
        Bouton(fen, "Nouvelle partie", self.nouvelle_partie, plein=True, largeur=338).pack(anchor="w")

    def message(self, texte, erreur=False):
        self.info.config(text=texte, fg=ROUGE_TEXTE if erreur else DOUX)

    def allumer(self, nom, duree):
        normale, allumee, _ = PAVES[nom]
        self.paves.itemconfig(nom + "_face", fill=allumee)
        jouer_son(SONS[nom], duree)
        self.fenetre.after(duree, lambda: self.paves.itemconfig(nom + "_face", fill=normale))

    def nouvelle_partie(self):
        self.partie += 1
        vider(self.f)
        vider(self.stock)
        self.score = 0
        self.score_txt.config(text="Score 0")
        self.tour(self.partie)

    def tour(self, partie):
        if partie != self.partie:
            return
        self.a_vous = False
        ajout(self.f)
        sequence = []                 # relecture de la file sans la perdre, comme affich_seq
        while not self.f.estvide():
            c = self.f.defiler()
            sequence.append(c)
            self.stock.enfiler(c)
        while not self.stock.estvide():
            self.f.enfiler(self.stock.defiler())
        self.message("Regardez bien…")
        self.montrer(sequence, 0, partie)

    def montrer(self, sequence, i, partie):
        if partie != self.partie:
            return
        if i == len(sequence):
            self.a_vous = True
            self.total, self.faits = len(sequence), 0
            self.message(f"À vous : 0 sur {self.total}")
            return
        self.allumer(sequence[i], 420)
        self.fenetre.after(620, self.montrer, sequence, i + 1, partie)

    def touche(self, event):
        for nom, (_, _, lettre) in PAVES.items():
            if event.char.lower() == lettre:
                self.appui(nom)

    def appui(self, nom):
        if not self.a_vous:
            return
        self.allumer(nom, 420)        # même durée que quand la suite est montrée
        attendu = self.f.defiler()
        if nom != attendu:
            vider(self.f)
            vider(self.stock)
            self.a_vous = False
            self.message(f"Perdu, c'était {attendu}. Score final : {self.score}", erreur=True)
            self.fenetre.after(440, jouer_son, *SON_DEFAITE)   # après la note du pavé appuyé
            return
        self.stock.enfiler(attendu)
        self.faits += 1
        if not self.f.estvide():
            self.message(f"À vous : {self.faits} sur {self.total}")
            return
        while not self.stock.estvide():
            self.f.enfiler(self.stock.defiler())
        self.a_vous = False
        self.score += 1
        self.score_txt.config(text=f"Score {self.score}")
        self.message("Bravo ! Une couleur de plus…")
        self.fenetre.after(900, self.tour, self.partie)


AppliSimon().fenetre.mainloop()