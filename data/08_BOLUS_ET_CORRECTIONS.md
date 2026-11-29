# 08 — Bolus et corrections en AID
Version 1.0 provisoire — 29/11/2026. France. Synthèse des audits précédents et du référentiel interne ; références externes non revérifiées lors de cette synchronisation. Ne pas confondre possibilité technique et recommandation clinique.

## 1. Comparatif en mode automatisé
| Fonction | OP5 | 780G | CIQ 7.7 | CamAPS FX/YpsoPump | Liberty |
|---|---|---|---|---|---|
| Bolus repas | Oui | Oui | Oui | Oui | Facultatif |
| Correction à la demande sans glucides | Oui | Oui | Oui | Oui | Oui, guide rapporté |
| Dose libre en U | Oui | Non | Oui | Non confirmé | Non confirmé |
| Bolus prolongé | Non | Non | 2 h | Non | Non |
| Autocorrection distincte du basal | Non | Oui | Oui | Non | Non documentée |
| Réduction prédictive spécifique du bolus repas | Non documentée | Safe Meal Bolus | Non documentée | Non documentée | Non documentée |

## 2. Omnipod 5
SmartBolus utilise ratio, sensibilité, cible, seuil, IOB et durée d’action programmée ; correction inverse selon réglage. Bolus libre possible en automatique, dans les limites de sécurité et du bolus maximal ; ne pas considérer la dose libre comme une correction validée par le calculateur. Chemin rapporté : Accueil > Bolus > Bolus total > unités > confirmation > démarrage (libellés à vérifier selon version). Bolus prolongé réservé au manuel. Les bolus délivrés contribuent à l’IOB et à la DQT, donc potentiellement à l’adaptation lors du changement de Pod ; effet propre de l’absence de déclaration de glucides non démontré. Source : guide français, chapitre 16 ; référentiel partie 2.

## 3. MiniMed 780G
Correction hors repas possible sans glucides, via bolus SmartGuard. Dose non librement modifiable. Pas de correction recommandée si glucose <1,20 g/L, correction nulle après IOB ou Auto basal jugé suffisant. Ne pas saisir de faux glucides pour imposer une dose. Safe Meal Bolus peut réduire le bolus jusqu’à zéro ; distinguer bolus calculé et délivré. Autocorrections distinctes possibles toutes les 5 min selon conditions ; cible 1,20 g/L ; inhibées sous cible temporaire. AIT agit sur calcul des corrections ; sensibilité manuelle non directement utilisée en SmartGuard. Source : SG2 pp.196–202, SG1 pp.151–156 ; référentiel partie 3.

## 4. Control-IQ 7.7
Bolus repas, correction sans glucides, remplacement de dose calculée et saisie libre possibles sous réserve des limites de sécurité. Bolus prolongé jusqu’à 2 h en boucle. Durée d’action imposée 5 h et cible calculateur 1,10 g/L. Autocorrection : prédiction à 30 min ≥1,80 g/L et autres conditions, 60 % de correction calculée, plafond 6 U, au plus une fois par heure ; pas en Sommeil, possible en Exercice. Délai de 60 min après bolus selon règles de début/fin/annulation ; prolongé : tenir compte de la fin programmée. Ce délai ne constitue pas une interdiction des corrections utilisateur.

### Basal et sensibilité
Le basal horaire du profil actif est la référence de modulation (suspension, réduction, maintien, augmentation). Le facteur de correction agit directement sur modulation et autocorrections. Le plafond automatique dépend notamment de la sensibilité, de la DQT estimée et de l’IOB ; ce n’est pas un multiple fixe du basal programmé. Ratio : calculateur, effet indirect via doses. Source : manuel français 7.7 pp.108, 289–296 ; référentiel partie 4.

### Versions ultérieures
7.8.1 : inscription LPPR rapportée, bolus smartphone avec application compatible ; déploiement à confirmer. IQ+ : basal temporaire en boucle et bolus prolongé jusqu’à 8 h rapportés dans documentation étrangère ; un basal temporaire à 0 % ne garantit pas une suspension de toute délivrance automatique. Disponibilité française non confirmée. Ne pas transposer ces fonctions à 7.7/7.8.1. Voir référentiel partie 4.

## 5. CamAPS FX hybride / YpsoPump
Bolus Assistant disponible en Auto mode. Glucose capteur non intégré par défaut au calcul repas ; sélection possible. Correction : renseigner glucose réel, laisser glucides vides, calculer et confirmer. IOB déduite de la correction et non de la composante repas. Durée programmable 2–8 h propre au calculateur, distincte du modèle adaptatif. Incrément YpsoPump 0,10 U. Suggestion maximale réglable 0,5–30 U, non assimilable à une limite matérielle. Pas de bolus prolongé/mixte dans l’assistant ; repas à absorption lente distinct. Saisie libre et modification directe de la dose proposée non confirmées pour interface française. Source : manuel français pp.51–53, 64–67 ; référentiel partie 5.

## 6. Liberty
Guide français rapporté : bolus repas facultatif, correction manuelle possible, éviter bolus tardifs ; prébolus 10–15 min si choisi, dose potentiellement inférieure à celle du mode hybride, à individualiser. Ne pas associer Boost et correction manuelle simultanément. En Auto mode OFF, reprendre les bolus habituels. Saisie libre en unités non confirmée. Ne pas extrapoler à la grossesse. [Guide fabricant](https://a.storyblok.com/f/287658439214273/x/7981a07917/brochure_conseils_patient_bro_liberty_patient_fr-fr_v01_vf.pdf) à reconfirmer.

## 7. Sécurité et limites
Correction demandée ≠ bolus libre ≠ autocorrection. Ne pas contourner une proposition nulle sans analyse de l’IOB et de la tendance. En hyperglycémie persistante, vérifier perfusion, glycémie capillaire et cétones ; injection de secours selon protocole si défaut suspecté, tenir compte de l’insuline externe inconnue de l’algorithme. Voir 05_OPTIMISATION_CLINIQUE.md et 07_GROSSESSE_ET_AID.md. Les formules propriétaires complètes, certains chemins de menus et les restrictions de versions restent à vérifier.

## 8. Références complémentaires à reconfirmer
- [Control-IQ : étude observationnelle des réglages](https://pmc.ncbi.nlm.nih.gov/articles/PMC10698772/).
- [Control-IQ+ : optimisation](https://pmc.ncbi.nlm.nih.gov/articles/PMC13071255/).
- [SmartGuard Bolus, documentation américaine](https://www.minimed.com/en-us/support/product-support/780g/smartguard-bolus) : complément, ne remplace pas notice française.
- Manuels français originaux du projet et références locales du référentiel.
