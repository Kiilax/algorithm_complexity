Evaluation de la performance de la recherche d'entier dans un tableau en python
================

# Objectif

Mesurer les temps d'exécution de la recherche d'un entier dans un tableau d'entiers en python

# Mesure préalable

## Conditions expérimentales

- __Algorithme__ : recherche séquentielle
- __Nombre de tests__ : 20
- __Tailles__ : aléatoire dans [1000,10000]
- __Script__ : `$ python3 mesures.py`
- __Données expérimentales__ : [mesures.csv](mesures.csv)

## Résultat

![mesure1](./figs/mesures1.png)

## Analyse

- La plupart des temps d'exécution sont à 0.20 secondes, sans évolution en fonction de a taille.
- Deux temps d'exécution sont à 0.30 secondes, sans raison apparente. Il s'agit certainement d'artefacts.

- __Conclusion__ : les tailles sont trop petites pour mesurer quoi que ce soit.

## Hypothèse

Augmenter la taille du tableau permettra de mesurer de vrais temps d'exécution