# 08 — Bolus et corrections en AID
Version 1.2 provisoire — 30/11/2026. France. Synthèse des audits précédents et du référentiel interne ; références externes non revérifiées lors de cette synchronisation. Ne pas confondre possibilité technique et recommandation clinique.

## 1. Comparatif en mode automatisé
| Fonction | OP5 | 780G | CIQ 7.7 | CamAPS FX/YpsoPump | Liberty |
|---|---|---|---|---|---|
| Bolus repas | Oui | Oui | Oui | Oui | Facultatif |
| Correction à la demande sans glucides | Oui | Oui | Oui | Oui | Oui, guide français vérifié |
| Dose libre en U | Oui | Non | Oui | Non confirmé | Non confirmé |
| Bolus prolongé | Non | Non | 2 h | Non | Non |
| Autocorrection distincte du basal | Non | Oui | Oui | Non | Non documentée |
| Réduction prédictive spécifique du bolus repas | Non documentée | Safe Meal Bolus | Non documentée | Non documentée | Non documentée |

## 2. Omnipod 5
SmartBolus utilise ratio, sensibilité, cible, seuil, IOB et durée d’action programmée ; correction inverse selon réglage. Bolus libre possible en automatique, dans les limites de sécurité et du bolus maximal ; ne pas considérer la dose libre comme une correction validée par le calculateur. Chemin rapporté : Accueil > Bolus > Bolus total > unités > confirmation > démarrage (libellés à vérifier selon version). Bolus prolongé réservé au manuel. Les bolus délivrés contribuent à l’IOB et à la DQT, donc potentiellement à l’adaptation lors du changement de Pod ; effet propre de l’absence de déclaration de glucides non démontré. Source : guide français, chapitre 16 ; référentiel partie 2.

### Détail SmartBolus — guide français pp. 276–277, 287–288 relu
- Repas : glucides réels / ratio I/G, avec éventuelle correction calculée à partir du glucose actuel, de la cible et de la sensibilité ; correction seulement si glucose strictement supérieur au seuil. Le calcul final tient compte des sécurités, de l’IOB et, si glucose capteur sélectionné, de sa tendance.
- Correction hors repas : glucose réel sans glucides ; composante théorique (glucose − cible)/facteur si seuil franchi, puis ajustements IOB et tendance. Formule pédagogique, pas formule propriétaire complète.
- IOB : IOB repas soustraite uniquement des corrections ; IOB de correction soustraite des composantes repas et correction selon les règles du calculateur. Déduction seulement si glucose actuel connu ; l’algorithme calcule aussi une IOB à partir du basal. DIA programmable utilisée pour IOB des bolus précédents.
- Tendance capteur : jusqu’à +30 % ou −100 % par rapport à la suggestion avec glucose seul, selon hausse/baisse rapide (formulation fabricant p.276). Réduction possible même si correction inverse désactivée. Correction inverse activée : réduit la composante repas si glucose sous cible. Pas de suggestion si glucose inférieur au minimum pour les calculs. Arrondis bolus vers le bas et IOB vers le haut, à 0,05 U.
- Dose libre : saisie directe en U, ne pas présumer une déduction automatique de l’IOB sur cette dose ; respecter limites et ne pas contourner les sécurités. Bolus prolongé uniquement en manuel, 30 min–8 h selon référentiel.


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
Guide français vérifié le 30/11 : bolus repas facultatif, correction manuelle possible, éviter bolus tardifs ; prébolus 10–15 min si choisi, dose potentiellement inférieure à celle du mode hybride, à individualiser. Ne pas associer Boost et correction manuelle simultanément. En Auto mode OFF, reprendre les bolus habituels. Saisie libre en unités non confirmée. Ne pas extrapoler à la grossesse. [Guide fabricant](https://a.storyblok.com/f/287658439214273/x/7981a07917/brochure_conseils_patient_bro_liberty_patient_fr-fr_v01_vf.pdf) consulté le 30/11/2026.

### Synthèse pratique des demandes utilisateur (référentiel interne, pas de nouvel audit exhaustif des autres notices)
| Système | Repas | Correction sans glucides | Dose libre / prolongée en boucle |
|---|---|---|---|
| 780G | Glucides réels, ratio, glucose/IOB et Safe Meal Bolus ; comparer proposé/délivré | Glucose réel si demandé, dose proposée seulement ; IOB et AIT | Non / non |
| CIQ 7.7 | Glucides/ratio, éventuelle correction par facteur, IOB selon calculateur | Cible imposée 1,10, facteur et IOB | Oui / 2 h |
| CamAPS FX | Glucides/ratio ; glucose capteur sélectionnable ; IOB déduite de la correction et non du repas | Glucose réel, facteur/cible du calculateur, IOB | Libre non confirmé / non ; absorption lente distincte |
| Liberty | Facultatif (guide français) | Possible selon guide français | Libre non confirmé / prolongé non documenté |

**Repas oubliés/tardifs.** Consensus [Phillip et al., tableau 12](https://doi.org/10.1210/endrev/bnac022) : prébolus habituel 10–20 min si approprié ; envisager demi-bolus à 30–60 min après début du repas puis correction proposée seule au-delà de 60 min. Individualiser selon glucose, tendance, IOB et repas ; pas de fraction standard imposée avant 30 min, pas de rattrapage complet systématique. Non transposable automatiquement à Liberty. Voir OPT-12.

**Repas complexes.** Voir OPT-04 (et non OPT-03 seul) : anticiper selon profil, reconnaître l’absorption tardive des repas gras/protéinés ; CIQ 7.7 prolongé ≤2 h si pertinent ; CamAPS FX repas à absorption lente, différent d’une dose prolongée prédéterminée ; OP5/780G pas de prolongé en boucle. Pas de supplément universel en pourcentage ; si repas fractionné, adapter aux glucides réellement consommés et vérifier IOB avant tout complément.


## 7. Sécurité et limites
Correction demandée ≠ bolus libre ≠ autocorrection. Ne pas contourner une proposition nulle sans analyse de l’IOB et de la tendance. En hyperglycémie persistante, vérifier perfusion, glycémie capillaire et cétones ; injection de secours selon protocole si défaut suspecté, tenir compte de l’insuline externe inconnue de l’algorithme. Voir 05_OPTIMISATION_CLINIQUE.md et 07_GROSSESSE_ET_AID.md. Les formules propriétaires complètes, certains chemins de menus et les restrictions de versions restent à vérifier.

## 8. Références complémentaires à reconfirmer
- [Control-IQ : étude observationnelle des réglages](https://pmc.ncbi.nlm.nih.gov/articles/PMC10698772/).
- [Control-IQ+ : optimisation](https://pmc.ncbi.nlm.nih.gov/articles/PMC13071255/).
- [SmartGuard Bolus, documentation américaine](https://www.minimed.com/en-us/support/product-support/780g/smartguard-bolus) : complément, ne remplace pas notice française.
- Manuels français originaux du projet et références locales du référentiel.

Sécurité v1.1 : après injection de secours externe, voir OPT-05 : consensus international 2–4 h hors automatisation sous insulinothérapie basale fiable, délai non universel et reprise conditionnée par notice, insuline résiduelle et évolution clinique.


### Complément Liberty — guide français vérifié
Guide de bon usage français mylife : bolus repas facultatif, si choisi 10–15 min avant repas, dose éventuellement réduite et individualisée ; éviter les bolus tardifs. Corrections manuelles possibles ; ne pas associer simultanément Boost et correction manuelle. Repas à absorption lente facultatif ; signaler le traitement des hypoglycémies. Dose libre en U non établie. Source : https://a.storyblok.com/f/287658439214273/x/7981a07917/brochure_conseils_patient_bro_liberty_patient_fr-fr_v01_vf.pdf .
