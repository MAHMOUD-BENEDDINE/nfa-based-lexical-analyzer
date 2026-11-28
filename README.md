# Rapport de TP : Réalisation d'un analyseur lexical à l'aide d'un automate fini non déterministe (NFA)

## 1. Objectif du programme

L'objectif de ce TP est de concevoir et d'implémenter un analyseur lexical (*Lexical Analyzer*) en langage Python en utilisant un automate fini non déterministe (NFA), appelé également NFA (*Non-deterministic Finite Automaton*).

L'analyseur lexical constitue la première étape du processus de compilation. Son rôle est de lire un programme source et de le décomposer en unités lexicales appelées **tokens**.

Le programme a pour objectifs de :

- Construire un NFA capable de reconnaître différentes catégories lexicales.
- Utiliser les transitions epsilon (ε) pour relier plusieurs sous-automates.
- Reconnaître les mots-clés, les identificateurs et les nombres.
- Identifier les opérateurs arithmétiques et relationnels.
- Reconnaître les séparateurs et les opérateurs d'affectation.
- Identifier et ignorer les commentaires et les espaces blancs.
- Détecter les erreurs lexicales.
- Calculer les statistiques des tokens reconnus.

## 2. Résumé et fonctionnement du code

Le programme est organisé en plusieurs parties qui permettent de construire, simuler et utiliser un automate fini non déterministe.

### A. Définition des constantes

```python
EPS = "ε"
START = "q0"

KEYWORDS = {"if", "else", "while", "int", "float"}
SEPARATORS = {";", ",", "(", ")", "{", "}"}
```

Cette partie définit les éléments fondamentaux de l'analyseur :

- `EPS` représente la transition epsilon (ε), qui permet de passer d'un état à un autre sans lire de caractère.
- `START` représente l'état initial de l'automate.
- `KEYWORDS` contient les mots réservés du langage.
- `SEPARATORS` contient les différents séparateurs reconnus.

### B. Fonction de transition δ (DELTA)

La fonction `DELTA` représente les transitions de l'automate.

Elle associe un état et un symbole à un ensemble d'états accessibles.

L'état initial `q0` possède plusieurs transitions epsilon vers les différents sous-automates :

- `q1` : reconnaissance des identificateurs.
- `q3` : reconnaissance des nombres entiers et réels.
- `q7` : reconnaissance des opérateurs `+`, `-` et `*`.
- `q9` : reconnaissance de `=` et `==`.
- `q12` : reconnaissance de `<`, `>`, `!`, `<=`, `>=` et `!=`.
- `q15` : reconnaissance de `/` et des commentaires `//`.
- `q18` : reconnaissance des séparateurs.
- `q20` : reconnaissance des espaces blancs.

Chaque sous-automate possède ses propres états et transitions.

### C. Définition des états finaux (FINAL)

La variable `FINAL` définit les états finaux de l'automate et les catégories de tokens qu'ils reconnaissent.

| État final | Token reconnu |
|---|---|
| q2 | IDENTIFIER |
| q4 | INTEGER |
| q6 | REAL |
| q8 | OPERATOR |
| q10 | ASSIGNMENT |
| q11 | OPERATOR |
| q13 | OPERATOR |
| q14 | OPERATOR |
| q16 | OPERATOR |
| q17 | COMMENT |
| q19 | SEPARATOR |
| q21 | WHITESPACE |

Lorsqu'un état final est atteint, le programme identifie le lexème correspondant et détermine son type.

### D. Fonction symbols_of(c)

Cette fonction détermine les catégories auxquelles appartient chaque caractère lu.

Par exemple :

- Une lettre appartient à la catégorie `letter`.
- Un chiffre appartient à la catégorie `digit`.
- Un espace appartient à la catégorie `space`.
- Un point-virgule appartient à la catégorie `sep`.

Elle permet ainsi à l'automate de traiter les caractères selon leur catégorie.

### E. Fonction epsilon_closure(states)

Cette fonction calcule la fermeture epsilon d'un ensemble d'états.

La fermeture epsilon représente l'ensemble des états accessibles à partir d'un état donné en utilisant uniquement des transitions ε, sans consommer de caractère.

Elle utilise une pile (`stack`) pour parcourir les états accessibles jusqu'à ce qu'il n'existe plus de nouvelles transitions epsilon.

### F. Fonction move(states, c)

Cette fonction calcule les états accessibles après la lecture d'un caractère.

Elle réalise deux opérations :

1. Calcule les transitions possibles à partir des états courants avec le caractère lu.
2. Calcule ensuite la fermeture epsilon des nouveaux états.

Elle permet donc de simuler le déplacement de l'automate pendant la lecture du programme.

### G. Fonction longest_match(text, pos)

Cette fonction applique le principe du **plus long lexème reconnu (Longest Match)**.

Elle démarre la simulation de l'automate depuis l'état initial et avance caractère par caractère.

À chaque étape, elle vérifie si un état final est atteint et mémorise le dernier état final rencontré.

Lorsque la simulation ne peut plus continuer, elle retourne la position finale du lexème reconnu ainsi que son type.

Cette méthode permet notamment de distinguer `=` de `==`, ou `<` de `<=`.

### H. Fonction lexical_analysis(source_code)

Cette fonction représente le cœur de l'analyseur lexical.

Elle effectue les opérations suivantes :

1. Initialise les listes `tokens` et `errors`.
2. Parcourt le code source à partir de sa position initiale.
3. Appelle `longest_match()` pour reconnaître le prochain lexème.
4. Détecte les erreurs lorsqu'aucun token ne peut être reconnu.
5. Transforme les identificateurs correspondant aux mots réservés en `KEYWORD`.
6. Ignore les commentaires et les espaces blancs.
7. Enregistre les tokens avec leur type, leur lexème et leur numéro de ligne.
8. Calcule les statistiques à l'aide de `Counter`.

La fonction retourne trois résultats :

- `tokens` : les unités lexicales reconnues.
- `errors` : les erreurs lexicales détectées.
- `statistics` : le nombre de tokens de chaque catégorie.

## 3. Exemple du programme testé

Le programme utilise le code source suivant :

```c
int x = 10; // initialize x
float y = 2.5;
int it = hghghg
if (x >= 10) {
    x = x + 1;
}
```

Cet exemple contient plusieurs éléments du langage :

- Des mots-clés : `int`, `float`, `if`.
- Des identificateurs : `x`, `y`, `it`, `hghghg`.
- Des nombres entiers : `10`, `1`.
- Un nombre réel : `2.5`.
- Des opérateurs : `=`, `>=`, `+`.
- Des séparateurs : `;`, `(`, `)`, `{`, `}`.
- Un commentaire : `// initialize x`.

## 4. Résultat d'exécution (Output)

### A. Tokens reconnus

```text
TOKENS:
('KEYWORD', 'int', 1)
('IDENTIFIER', 'x', 1)
('ASSIGNMENT', '=', 1)
('INTEGER', '10', 1)
('SEPARATOR', ';', 1)
('KEYWORD', 'float', 2)
('IDENTIFIER', 'y', 2)
('ASSIGNMENT', '=', 2)
('REAL', '2.5', 2)
('SEPARATOR', ';', 2)
('KEYWORD', 'int', 3)
('IDENTIFIER', 'it', 3)
('ASSIGNMENT', '=', 3)
('IDENTIFIER', 'hghghg', 3)
('KEYWORD', 'if', 4)
('SEPARATOR', '(', 4)
('IDENTIFIER', 'x', 4)
('OPERATOR', '>=', 4)
('INTEGER', '10', 4)
('SEPARATOR', ')', 4)
('SEPARATOR', '{', 4)
('IDENTIFIER', 'x', 5)
('ASSIGNMENT', '=', 5)
('IDENTIFIER', 'x', 5)
('OPERATOR', '+', 5)
('INTEGER', '1', 5)
('SEPARATOR', ';', 5)
('SEPARATOR', '}', 6)
```

### B. Erreurs lexicales

```text
LEXICAL ERRORS:
No lexical errors.
```

Aucune erreur lexicale n'est détectée, car tous les caractères du programme correspondent aux règles de reconnaissance définies dans l'automate.

### C. Statistiques des tokens

```text
TOKEN STATISTICS:
Total tokens: 28
ASSIGNMENT: 4
IDENTIFIER: 7
INTEGER: 3
KEYWORD: 4
OPERATOR: 2
REAL: 1
SEPARATOR: 7
```

## 5. Interprétation des résultats

Après l'exécution, l'analyseur lexical a reconnu correctement les 28 tokens du programme source.

Les résultats montrent que :

- Les mots-clés sont correctement identifiés.
- Les identificateurs sont reconnus par le sous-automate correspondant.
- Les nombres entiers et réels sont distingués.
- Les opérateurs simples et composés sont reconnus.
- Les séparateurs sont correctement identifiés.
- Le commentaire et les espaces blancs sont ignorés.
- Aucune erreur lexicale n'est détectée.

L'utilisation de la méthode du plus long lexème permet de reconnaître correctement les opérateurs composés comme `>=` et de les distinguer des opérateurs simples.

Il faut également préciser que l'analyseur vérifie uniquement la validité lexicale des identificateurs. Il ne vérifie pas si une variable a été déclarée auparavant. Cette vérification appartient à l'analyse sémantique.

## 6. Conclusion

Ce TP nous a permis de comprendre et de mettre en pratique le fonctionnement d'un automate fini non déterministe (NFA) dans le domaine de la compilation.

Nous avons réalisé un analyseur lexical en Python capable de reconnaître différentes catégories de tokens grâce aux transitions de l'automate et aux transitions epsilon (ε).

L'utilisation de la fermeture epsilon, de la fonction de transition et de la méthode du plus long lexème nous a permis de simuler le comportement d'un NFA et de construire un analyseur lexical fonctionnel.

Ce travail constitue une étape fondamentale dans la compréhension du fonctionnement d'un compilateur et prépare aux étapes suivantes : l'analyse syntaxique et l'analyse sémantique.
