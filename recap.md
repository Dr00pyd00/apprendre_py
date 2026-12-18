# Recap Python — cours et notions

Ce fichier grandit à chaque notion vue en session. Il sert à **relire avant de
pratiquer**, pas à remplacer la pratique : une notion n'est acquise que si tu
peux la réexpliquer avec tes mots et la réécrire de zéro, sans aide.

Convention : chaque terme anglais, abréviation ou flag est donné en entier,
puis traduit. Exemple : `-m` = **module** (module).

---

## 0. Méthode de travail

1. **J'essaie d'abord, avec une limite de temps** (15 à 20 min) : je lis
   l'erreur en entier, j'ajoute des `print`, je teste dans le REPL, je lis
   `help()`.
2. **Indices par paliers** : une question pour orienter → où regarder → le
   mécanisme en jeu. La solution complète seulement si je la demande.
3. **Quand je demande de l'aide**, je dis ce que j'ai essayé et ce que je
   crois.
4. **En fin de notion**, j'écris un petit truc de zéro, sans aide et sans doc
   ouverte.

**Objectif** : devenir forte en Python, avec des bases solides et de vrais
réflexes. Linux en parallèle, dans les exemples.

---

## 1. Plan d'apprentissage

| # | Sujet | État |
|---|-------|------|
| 1 | Exceptions en profondeur (`else`, `finally`, `raise from`, attraper ou laisser remonter) + context managers | à faire |
| 2 | Typing avancé (Literal, TypedDict, TypeVar, Protocol, ABC, overload) | à faire |
| 3 | Portée LEGB et closures | à faire |
| 4 | Objets : `is` / `==`, `__hash__`, `@property`, `@staticmethod`, Enum, copies, composition / héritage | à faire |
| 5 | Async sous le capot | à faire |
| 6 | Outils du quotidien : logging, datetime et fuseaux, re, ruff | à faire |
| 7 | Plus tard : multiprocessing, imports circulaires, packaging, profiling | à faire |

---

## 2. Outil : `help()`

### Le concept

`help()` est une **fonction intégrée** (built-in function) : elle est toujours
disponible, sans import. Elle affiche la documentation de n'importe quel
objet Python : un type, une fonction, une méthode, un module.

### Pourquoi c'est important

C'est la documentation **officielle et exacte pour ta version de Python**,
disponible hors ligne, en deux secondes, sans IA. C'est le premier réflexe
quand tu bloques sur « ça prend quels arguments ? » ou « ça renvoie quoi ? ».

### D'où vient le texte affiché

Des **docstrings** (documentation strings, « chaînes de documentation ») :
la chaîne écrite juste sous un `def` ou une `class`. `help()` les lit, plus la
signature de la fonction. Donc tes propres fonctions ont aussi une aide si tu
leur écris une docstring.

### Utilisation

Dans le REPL (Read-Eval-Print Loop, « boucle lire-évaluer-afficher »), lancé
avec `uv run python` :

```python
help(str)          # tout le type str et ses méthodes
help(str.split)    # une seule méthode
help(len)          # une fonction intégrée
import pathlib
help(pathlib.Path) # une classe d'un module
help()             # mode interactif : on tape des noms, "quit" pour sortir
```

L'affichage s'ouvre dans un **pager** (« pagineur ») : le programme Linux
`less`. Les touches à connaître :

| Touche | Action |
|--------|--------|
| `Espace` / `b` | page suivante / page précédente (b = back, arrière) |
| `/mot` | chercher « mot », puis `n` (next, suivant) pour l'occurrence suivante |
| `q` | quitter (q = quit, quitter) |

C'est le même `less` que pour `man` (manual, manuel) sous Linux : apprendre
l'un, c'est apprendre l'autre.

### Depuis le terminal, sans ouvrir le REPL

```bash
uv run python -m pydoc str.split
```

- `uv run` : lance une commande dans l'environnement du projet géré par uv.
- `python` : l'interpréteur.
- `-m` = **module** (module) : exécute un module de la bibliothèque standard
  comme un programme.
- `pydoc` = **Python documentation** (documentation Python) : le module que
  `help()` utilise en interne.
- `str.split` : l'objet dont on veut l'aide.

### Lire une signature

```
split(self, /, sep=None, maxsplit=-1)
```

- `sep=None` : paramètre avec valeur par défaut.
- `/` : tout ce qui est **avant** est positionnel uniquement (on ne peut pas
  écrire `self=...`).
- Tu verras aussi `*` : tout ce qui est **après** doit être passé par nom.

---

## 3. Itérables et itérateurs

### Le concept

- Un **itérable** (iterable, « itérable ») est un objet capable de
  **fabriquer un itérateur**. Il a une méthode `__iter__`. Exemples : list,
  str, dict, set, fichier.
- Un **itérateur** (iterator, « itérateur ») est l'objet qui **garde la
  position** et donne l'élément suivant. Il a une méthode `__next__`, et son
  `__iter__` se renvoie lui-même.

L'itérateur est comme un curseur : il avance, il ne recule jamais. Quand il
arrive au bout, `__next__` lève `StopIteration`, et il est **épuisé**.

### Erreur à ne pas refaire

« Itérable = calcule tout d'avance, itérateur = calcule à la demande » est
**faux**. Ça, c'est une autre distinction :

- **eager** (« impatient ») : tout est calculé tout de suite (une liste) ;
- **lazy** (« paresseux ») : chaque valeur est calculée à la demande (un
  générateur, `range`, `map`).

`range(10)` est lazy **et** c'est un itérable, pas un itérateur : on peut
boucler dessus plusieurs fois.

### Ce que fait vraiment un `for`

```python
for x in obj:
    print(x)
```

équivaut à :

```python
it = iter(obj)            # appelle obj.__iter__()
while True:
    try:
        x = next(it)      # appelle it.__next__()
    except StopIteration:
        break
    print(x)
```

### Pourquoi deux boucles se comportent différemment

```python
nombres = [1, 2, 3]
for n in nombres: ...     # iter() fabrique un curseur neuf
for n in nombres: ...     # nouveau curseur neuf → ça remarche

it = iter(nombres)
for n in it: ...          # iter(it) renvoie it lui-même
for n in it: ...          # même curseur, déjà au bout → rien
```

La liste ne « revient » pas au début : chaque boucle repart d'un curseur neuf.

### Exemple Linux

Un fichier ouvert est un **itérateur** de lignes :

```python
with open("/etc/passwd") as f:
    for ligne in f:
        print(ligne.split(":")[0])   # nom de chaque utilisateur
    for ligne in f:
        print("jamais affiché")      # le fichier est déjà lu jusqu'au bout
```

`/etc/passwd` : fichier Linux qui liste les comptes du système, un par ligne,
champs séparés par `:`.

---

## 4. Générateurs et `yield`

### Le concept

Une fonction qui contient `yield` est une **fonction génératrice**. L'appeler
**n'exécute aucune ligne de son corps** : l'appel renvoie un **objet
générateur**, qui est un itérateur.

### Le déroulé

1. Appel → objet générateur, rien ne s'exécute.
2. Premier `next()` → le code tourne jusqu'au premier `yield`, renvoie la
   valeur, et **se met en pause**.
3. `next()` suivant → reprend juste après le `yield`, avec les variables
   locales intactes.
4. Fin de la fonction → `StopIteration`.

### Pourquoi c'est utile

Une seule valeur en mémoire à la fois : on peut traiter un fichier de 10 Go
ligne par ligne, ou une suite infinie.

```python
def lignes_non_vides(chemin):
    with open(chemin) as f:
        for ligne in f:
            ligne = ligne.strip()
            if ligne and not ligne.startswith("#"):
                yield ligne

gen = lignes_non_vides("/etc/login.defs")   # rien n'est lu encore
print(next(gen))                             # lit jusqu'à la 1re ligne utile
```

`/etc/login.defs` = **login definitions** (définitions de connexion) :
réglages des comptes utilisateurs (durée des mots de passe, etc.). Beaucoup de
lignes en `#`, qui sont des commentaires : bon terrain pour filtrer.

---

## 5. Décorateurs

### Le concept

```python
@mon_deco
def f(): ...
```

est exactement :

```python
def f(): ...
f = mon_deco(f)
```

Le décorateur reçoit la fonction et renvoie ce qui la **remplace**, en
général une fonction interne (le **wrapper**, « enveloppe ») qui appelle
l'originale.

### Quand ça s'exécute

Au moment où Python exécute la ligne `def`, donc en général **à l'import du
module**, une seule fois. Pas à chaque appel de `f`.

### `functools.wraps`

Sans lui, `f` devient le wrapper : `f.__name__` vaut `"wrapper"`, la
docstring est perdue. `@wraps(func)` copie sur le wrapper :

- `__name__` (nom), `__qualname__` (qualified name, « nom qualifié »),
  `__doc__` (docstring), `__module__` (module d'origine) ;
- et ajoute `__wrapped__`, qui pointe vers la fonction d'origine. Les outils
  qui lisent la signature (`inspect.signature`, `help()`) suivent ce lien.

```python
import functools
import time

def chrono(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        debut = time.perf_counter()
        resultat = func(*args, **kwargs)
        print(f"{func.__name__} : {time.perf_counter() - debut:.3f} s")
        return resultat
    return wrapper
```

- `*args` = **arguments** (arguments positionnels, rangés en tuple).
- `**kwargs` = **keyword arguments** (arguments nommés, rangés en dict).
- `perf_counter` = **performance counter** (compteur de performance) :
  horloge précise pour mesurer des durées.

---

## Glossaire anglais → français

| Anglais | Français |
|---------|----------|
| built-in | intégré |
| docstring (documentation string) | chaîne de documentation |
| eager | impatient (tout calculé d'avance) |
| iterable | itérable |
| iterator | itérateur |
| lazy | paresseux (calculé à la demande) |
| pager | pagineur |
| REPL (Read-Eval-Print Loop) | boucle lire-évaluer-afficher |
| wrapper | enveloppe |
