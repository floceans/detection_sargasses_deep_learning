# ienm3


## Getting started

Avant toute chose, commencez par cloner ce repo dans votre `/home`:
```bash
git clone https://git.meteo.fr/dsm-labia/formations/ienm3.git
```

Pour réaliser les TPs de ce cours, vous allez travailler dans un environnement Docker. Cela passe par la construction d'une image, une sorte de recette de cuisine pour connaitre toutes les dépendances du projet. Dans notre cas, cela va permettre d'installer, entre autres, toutes les librairies python qui vont être utilisées pendant le cours.

```
runai build
```

Une fois la commande ci-dessus terminée, executez le script `hello_world.py`:
```bash
runai python hello_world.py

# Réponse attendue
Torch version:  2.3.1
Hello World!
```