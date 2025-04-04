# P41 : Performances et optimisation

## Objectifs pédagogiques

-   Comprendre la complexité algorithmique.
-   Savoir mesurer des performances applicatives en boîte noire.
-   Savoir analyser des performances applicatives en regard de complexités théoriques.

## Objectifs de réalisation

1. Comparer les performances applicatives

-   temps d'exécution et consommation mémoire
-   de au moins trois tris différents
-   dans au moins trois langages différents
-   sur trois types de données différents (aléatoire, pire et meilleurs cas)
-   décompte des opérations élémentaires

Option : renoncer à utiliser une IA (copilot ou autre), et ne faire que 3 tric en C.

2. Explorer une hypothèse

## Evaluation

### Générateur de données de test.

-   [ ] Génère un fichier d'entiers aléatoires selon une taille donnée en entrée.
-   [ ] Génère des fichiers d'entiers qui correspondent aux meilleurs cas de complexité des algorithmes.
-   [x] Génère des fichiers d'entiers qui correspondent aux pires cas de complexité des algorithmes.

### Comparaison des tris et langages

-   [ ] Au moins trois tris dans trois langages sont codés et fonctionnels ou 1 tri en C sans IA.
-   [ ] Au moins quatre tris dans quatre langages sont codés et fonctionnels ou 2 tris en C sans IA..
-   [x] Au moins cinq tris dans cinq langages sont codé et fonctionnel ou 3 tris en C sans IA..
-   [x] Les calculs de complexité sont correctement effectués.

### Mesures de complexité

-   [ ] Au moins trois tris ont une version qui compte le nombre d'opérations élémentaires
-   [ ] Au moins trois tris ont une visualition graphique du nombre d'opérations élémentaires
-   [x] Pour au moins trois tris, il y a une visualisation de la convergence quadratique (~n^2) ou linéarithmique (~nLog(n))

### Description du protocole expérimental de la comparaison des tris

-   [ ] Le protocole expérimental de la comparaison des tris est clairement et pleinement décrit
-   [ ] Les paramètres expérimentaux ne sont pas trop petits : tous les phénomènes et épi-phénomènes sont visibles.
-   [ ] Les paramètres expérimentaux ne sont pas trop grands : il n'y a pas d'expériences superflues.

### Résultats de la comparaison

-   [ ] L'analyse des résultats est pertinente.
-   [ ] Les limites sont exhaustives et pertinentes.
-   [ ] La conclusion tient en une phrase pertinente.

### Vérification d'une hypothèse

-   [ ] L'hypothèse est de difficulté \*\*\*.
-   [x] L'hypothèse est de difficulté au moins \*\*.
-   [ ] Le protocole expérimental est exhaustif et pertinent.
-   [ ] Les visualisations sont exhaustives et pertinentes.
-   [ ] Les limites et conclusions sont exhaustives et pertinentes.
-   [ ] Les conclusions se confrontent à la théorie.

### Conclusion générale

-   [ ] La conclusion générale est succincte, pertinente, et prend de la hauteur.

### Reproductibilité

-   [ ] Les codes sont propres et commentés, et en lien direct depuis le rendu.
-   [ ] Les codes sont testés systématiquement et les résultats des tests sont consultables.
-   [ ] Les commandes pour reproduire toutes les expérimentations sont indiquées dans le code et le rendu.
-   [ ] Un make unique permet de compiler tous les codes.
-   [ ] Une commande unique permet de reproduire toutes les expérimentations et visualisations.

### Qualité des représentations graphiques

-   [ ] Les graphiques ne comportent aucun artefact sans justification.
-   [ ] Les axes et unités sont bien renseignés.
-   [ ] Les graphiques comportent : titre, auteurs et source.
-   [ ] Les graphiques n'induisent pas en erreur un lecteur rapide (qui ne lit pas les axes).

## Rendu

### Générateur de données

Commande pour compiler et exécuter les tests :

```bash
./compile.bash
python3 benchmarker.py
python3 hypothese.py
Rscript graphOperations.R
Rscript graphHyp.R
Rscript langage_comp.R
```

### Comparaison des tris et langages

Tris :

-   Insertion
-   Rapide
-   fusion

Langages :

-   Compilé : [Lien vers le C](./C/src/)
-   Compilé/interprété :
    -   [Lien vers Java](./java/)
    -   [Lien vers le C#](./csharp/)
    -   [Lien vers typescript](./typescript/src/)
-   Interprété : [Lien vers Python](./python/)

#### Description du protocole expérimental

-   Nombre d'expériences par tri/langage : ~20
-   Plage des paramètres : 100 000 - 1 000 000 (sauf pour le tri par insertion qui est de 1 000 - 100 000)
-   Méthode de fixation des paramètres : aléatoire
-   Description de la machine de test :
    -   OS : Linux (WSL)
    -   Processeur : AMD Radeon RX 7700 XT
    -   RAM : 16 Go
    -   Disque dur : SSD 1TB

#### Résultats

[Lien vers le fichier de données](./mesures/)

[Lien vers les graphiques](./graphs/)

##### Temps d'exécution & Consommation mémoire

![Comparaison des complexités du tri par insertion](./graphs/complexite/i_sort_comparison_89570.png)

On voit bien que le ce qui est compilé est plus rapide que le compilé/interprété et que l'interprété (python enlevé car tellement grand qu'il écrase les autres courbes).

#### Limites et conclusion de la comparaison des tris et langages

Pour la plupart des résultats nous avons obtenu ce à quoi nous nous attendions. Des fois les données sont faussées pour les langages semi-interprétés à cause du garbage collector.
Evidement que le c expole les autres langages dans nos tests. Il est un langage compilé et il est donc directement converti en langage machine. Le C# et le Java sont des langages semi-interprétés, ils sont compilés en bytecode et ensuite interprétés par la JVM ou le CLR. Ils sont donc plus lents que le C. Le Python est un langage interprété, il est donc plus lent que les autres langages. Il est aussi plus lent que le C# et le Java car il n'est pas typé.

Identifier les limites de l'analyse.

Conclure en une seule phrase.

### Hypothèse

Choisir une hypothèse dans la liste suivante et la vérifier par une expérimentation, ou bien concevoir sa propre hypothèse et la faire valider par son enseignant. Supprimer du README les hypothèses non fouillées.
Le nombre d'étoiles indique la difficulté.

_Attention_ : certaines hypothèses peuvent être fausses.

-   Il existe des optimisations du tri rapide pour avoir une complexité optimale sur les tableaux constants et strictement décroissants (\*\*).

#### Description du protocole expérimental

Nous avons chercher quelles étaient les optimisations du tri rapide pour avoir une complexité optimale sur les tableaux constants, croissants et décroissants. Nous savons de base qu'un quick sort est très rapide sur les tableaux à valeurs aléatoires (O(nlogn) pour le temps et O(logn) pour l'espace), mais il est très lent sur les tableaux triés selon le pivot choisi et extremement lent sur les tableaux à valeurs constantes (O(n^2) pour le temps).

Pour les tableaux triès (croissants et décroissants), il y a deux méthodes d'optimisation :

-   Choisir un pivot aléatoire (random pivot) : on choisit un pivot aléatoire dans le tableau à chaque itération. Cela permet de réduire la probabilité d'avoir des partitions déséquilibrées.
-   Mélanger le tableau avant de le trier (shuffle) : on mélange le tableau avant de le trier ce qui permet aussi de réduire la probabilité d'avoir des partitions déséquilibrées.

Nous avons choisi la deuxième méthode car ces deux méthodes ont les meme chance de produire une complexité temporelle O(nlogn).

Pour les tableaux constants, il y a une optimisation très efficace : la mise en place du 3 way partitioning. Cette méthode consiste à diviser le tableau en trois parties : les éléments inférieurs au pivot, les éléments égaux au pivot et les éléments supérieurs au pivot. Cela permet de réduire le nombre de comparaisons et d'échanges à effectuer ce qui fait qu'un tableau de valeurs toutes identiques fini avec une complexité temporelle O(n) et O(nlogn) pour des valeurs semi-identiques.

#### Résultats

![Comparaison des performances des quicksorts](./graphs/hypothese/quicksort_algorithms_performance.png)

### Conclusion générale

Pour conclure, la meilleure optimisation possible pour le quicksort est la combinaison d'un mélange du tableau avant de le trier (ou de prendre le pivot aléatoirement) et du 3 way partitioning. Cela permet d'avoir comme pire cas O(nlogn) et un meilleur cas O(n).
