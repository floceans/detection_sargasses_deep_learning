---
marp: true

footer: 'IENM3 : Configuration des postes de travail'
paginate: true
---

<style>
 
 
h1 {
 color: SteelBlue;
 } 
 
h2 {
 color: SteelBlue ; 
 } 
 
h3 {
 color: Black ; 
 } 
 
img[alt~="center"] {
  display: block;
  margin: 0 auto;
}

</style>

![Logo Météo-France](./Images/logo_mf.png)

<br/>

Configuration des postes de travail
==

<br/>

---
L'éditeur de code
--

1. Télécharger VS Code: https://code.visualstudio.com/download
2. Installer VS Code
3. Lancer VS Code

---
Configuration SSH (1/5)
--
1. Configurer la connexion ssh dans VS Code:
  a. Barre de recherche → Commande d’affichage et d'exécution → Remote-SSH: ouvrir le fichier de configuration SSH → choisir un fichier config (souvent unique)
  b. Copier-coller la configuration suivante:
```bash
Host bastion
  HostName 136.156.130.27
  User user_fp_<i>

Host ewc-instance
  HostName 192.168.1.<machine>
  User user_fp_<i>
  ProxyJump bastion
```

---
Configuration SSH (2/5)
--
3. Remplacer `<i>` et `<machine>` grâce au tableau suivant:

| Nom | `<i>` | `<machine>` |
|---|---|---|
| BECK Stéphane | 1 | 156 |
| COLLOMB-DELABROUSSE Sébastien | 2 | 156 |
| DUPONT Léa | 3 | 58 |
| GOMILA Eléa | 4 | 58 |
| JACQUES Lisa | 5 | 215 |
| KIHAL Edgar | 6 | 215 |

---
Configuration SSH (3/5)
--
3. Remplacer `<i>` et `<machine>` grâce au tableau suivant:

| Nom | `<i>` | `<machine>` |
|---|---|---|
| LAFOUGE Marie | 7 | 127 |
| LESPILETTE Thomas | 8 | 127 |
| PUY Florent | 9 | 101 |
| ROUSSEL Marine | 10 | 101 |
| SAINT-GENES Joris | 11 | 101 |

---
Configuration SSH (4/5)
--
3. Remplacer `<i>` et `<machine>` grâce au tableau suivant:

| Nom | `<i>` | `<machine>` |
|---|---|---|
| DE PARSCAU Aloïs | 12 | 156 |
| LOZAC'H Christophe | 13 | 58 |
| ORTI Thomas | 14 | 215 |
| PIBOULE Léonard | 15 | 127 |

---
Configuration SSH (5/5)
--

4. Cliquer sur le bouton vert (en bas à gauche de VS Code).
5. "_Connecter la fenêtre actuelle à l’hôte_"
6. "_ewc-instance_"
7. Accepter l'ajout de l'empreinte digitale.
8. Choisir _Linux_ comme plateforme

**Mot de passe: `ienm3_2026_<i>` ou `<i>` est identique à celui de votre user.**

---
Créer un token d'accès git
--

1. Se connecter à git: https://git.meteo.fr/
2. Cliquer sur son profil (en haut à gauche) et cliquer sur _Preferences_ puis _Personnal access token_ 
3. Ajouter un nouveau token _Add new token_:
  1. _Token name_: ienm3
  2. Sélectionner tous les scopes
  3. _Create token_
4. Copier le token dans un fichier sur votre ordinateur.

---
Cloner le repo git
--

1. Se placer dans votre home:
  `cd`
2. Cloner le repo de cours, **avec le token comme mdp !**
  `git clone https://git.meteo.fr/dsm-labia/formations/ienm3`
3. Construire son environnement `Docker`:
  `cd ienm3 && runai build`
4. Lancer un script python pour s'assurer que tout fonctionne:
  ```bash
  [user_fp_<i>@<nom_machine> ~]$ runai python hello_world.py
  ...
  Torch version:  2.3.1
  Hello World!
  ```
