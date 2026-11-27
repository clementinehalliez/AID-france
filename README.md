# AID Référence – France (prototype V4)

## Publication gratuite
1. Relire les trois Markdown dans `data/` avant toute publication publique. Le corpus est provisoire ; vérifier les droits et retirer les références internes si nécessaire.
2. Créer un dépôt public GitHub (par exemple `aid-reference-france`), branche `main`.
3. Décompresser l'archive et transférer son contenu à la racine du dépôt, y compris `.github/workflows/pages.yml` (dossier caché). GitHub Desktop ou git permettent de transférer ce dossier.
4. Settings → Pages → Build and deployment → Source : GitHub Actions. Lancer le workflow Publish Pages dans Actions si nécessaire.
5. Ouvrir l'adresse indiquée par le déploiement. Sur téléphone, utiliser le menu du navigateur pour ajouter à l'écran d'accueil. Le mode hors connexion nécessite une première visite connectée et la fin de la mise en cache.

## Test local
`python -m http.server 8000` dans ce dossier puis ouvrir http://localhost:8000. Ne pas ouvrir index.html directement depuis le disque.

## Maintenance
Modifier les Markdown dans data/ ; le workflow reconstruit index.json automatiquement. Pour reconstruire localement : `pip install mistune==3.1.3` puis `python build.py`. Conserver les titres de parties `## Partie N — ...` du référentiel compilé. Les identifiants de sections dépendent de leur ordre : une insertion peut déplacer les favoris/liens existants. Ne pas publier de données patient. Les liens externes ne sont pas disponibles hors connexion. Le moteur est lexical, pas une IA, et ne vérifie pas les réponses. Les fiches PNG originales n'étaient pas disponibles : les encadrés reprennent les sections Markdown sans réécriture clinique. FAQ dédiée, filtres comparatifs avancés et signalement d'erreurs à développer. Liens fabricants non vérifiés en ligne dans cette étape. Tests syntaxiques et génération réalisés ; test navigateur et déploiement à effectuer.

## V2
Les fiches de consultation sont transcrites des cinq PNG dans `data/fiches.md`, avec une présentation responsive et un comparatif filtrable. Les référentiels détaillés restent séparés : toute correction médicale doit être reportée dans les deux documents concernés. Contenu provisoire, pas de nouvel audit médical. Les schémas graphiques originaux ne sont pas encore reproduits. Exécuter `python build.py` après modification (automatique via GitHub Actions).

## V3
Corpus actualisé : Safe Meal Bolus, CamAPS Liberty et OPT-17. Fiches rapides actualisées séparément. Les identifiants positionnels peuvent déplacer des favoris existants.

## V4
Fiche Liberty complète (9 encadrés), rose corail #D46A78, schémas SVG et graphiques préliminaires, recherche et lien depuis CamAPS. Les mentions du violet dans le logiciel fabricant sont conservées. Les comparatifs historiques concernent le mode hybride ; le complément Liberty compare les modes. Les chiffres de congrès ne sont pas validés. La fiche et le référentiel restent à synchroniser lors des corrections.
