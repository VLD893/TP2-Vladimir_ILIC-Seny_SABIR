# TP 2 – Pression atmosphérique et altitude

**Vladimir ILIC et Seny SABIR**  
BUT 1 Réseaux et Télécommunications · SAÉ 105 · Traitement des données

## Comment évolue la pression atmosphérique quand l’altitude augmente ?

On utilise les 350 relevés du ballon-sonde de l’IUT d’avril 2024. Chaque point du graphique associe une altitude en mètres à la pression en hectopascals mesurée au même instant.

![Pression en fonction de l’altitude](pression_altitude.png)

De 105,9 m à 31 087,7 m, la pression passe de 1 009,2 à 11,6 hPa. Elle diminue de 98,9 % entre le premier relevé et le sommet. La baisse est plus rapide près du sol.

[Lire le compte rendu](Compte_rendu_pression.pdf)

## Lancer le script

Dans un terminal ouvert dans le dossier du projet, avec Python 3 installé, exécuter les commandes suivantes.

```bash
python -m pip install matplotlib
python pression_altitude.py
```

Si Matplotlib est déjà installé, seule la deuxième commande est nécessaire. Sous Linux, on peut remplacer `python` par `python3`.

Le [script Python](pression_altitude.py) lit le [fichier CSV](Donnees.csv) fourni sur Plubel. Il récupère la 4e colonne pour l’altitude et la 9e pour la pression. Il affiche les résultats dans le terminal, enregistre le graphique dans le même dossier puis l’affiche à l’écran.
