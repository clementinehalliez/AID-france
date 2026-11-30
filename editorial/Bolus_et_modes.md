# V13 — propositions éditoriales : bolus et modes
Document de travail, non compilé. Sources : référentiel v1.4 et 08 v1.2 ; les réserves de ces documents s'appliquent.

# Omnipod 5
## Bolus et corrections
| Élément | Description |
|---|---|
| Bolus repas | Glucides / ratio I/G. Une correction peut s'ajouter selon glucose, cible et sensibilité. |
| Correction hors repas | Glucose réel, sans glucides. Correction théorique = (glucose − cible) / sensibilité, uniquement si le seuil « Corriger si supérieur à » est franchi. |
| IOB | L'IOB repas réduit la correction ; l'IOB correction peut également réduire le bolus repas. La durée programmable intervient dans le calcul de l'IOB des bolus. |
| Dose libre | Saisie directe en U possible ; la dose n'est pas recalculée par SmartBolus. Prolongé uniquement en manuel. |
| Automatisation | Microbolus toutes les 5 min ; pas d'autocorrection distincte. Les bolus délivrés contribuent à la DQT et à l'adaptation au changement de Pod. |
| Optimisation | Examiner ratio, sensibilité, seuil, correction inverse, IOB et tendance avant de modifier les réglages. |

**Exemple pédagogique.** 30 g, ratio 10 g/U : 3 U. Glucose 2,10, cible 1,10, sensibilité 0,50 g/L/U : correction théorique 2 U si seuil franchi. Avec 0,5 U d'IOB repas et 0,5 U d'IOB correction, illustration simplifiée : 4 U avant ajustements de tendance et sécurités. SmartBolus peut ajuster jusqu'à +30 % ou −100 % selon tendance capteur. Ne pas utiliser cet exemple pour remplacer la suggestion réelle.

**Sans annonce de glucides :** les doses délivrées restent comptabilisées. Un effet propre de la non-déclaration sur l'apprentissage n'est pas démontré.

## Modes spécifiques
| | Standard | Activité |
|---|---|---|
| Cible automatisée | 1,10–1,50 g/L | 1,50 g/L |
| Délivrance | Microbolus adaptés | Réponse atténuée |
| Cible du calculateur | Programmée | Inchangée |
| Durée | — | 1–24 h, pas 1 h |
Activer 1–2 h avant effort avec baisse attendue ; réactiver après changement de Pod si nécessaire. Surveiller les hypoglycémies retardées.

# MiniMed 780G
## Bolus et corrections
| Élément | Description |
|---|---|
| Bolus repas | Glucides / ratio I/G comme composante théorique ; ajustements SmartGuard, notamment Safe Meal Bolus. |
| Correction hors repas | Possible sans glucides ; pas de correction recommandée si glucose <1,20 g/L, correction nulle après IOB ou Auto basal jugé suffisant. |
| IOB | AIT intervient dans les corrections ; la sensibilité manuelle ne pilote pas directement SmartGuard. |
| Dose libre | Non disponible en SmartGuard ; respecter la dose proposée. Pas de bolus carré/duo. |
| Autocorrections | Jusqu'à toutes les 5 min selon conditions ; cible 1,20 g/L, distincte de la cible Auto basal. |
| Optimisation | Comparer dose théorique, proposition et délivrance. Ajuster ratio si déficit prandial démontré ; AIT si corrections inadéquates. |
**Safe Meal Bolus.** 50 g avec ratio 10 g/U donnent une composante théorique de 5 U. La sécurité prédictive peut réduire la dose, jusqu'à zéro, selon le risque d'hypoglycémie à 4 h. Ne pas assimiler 5 U à la proposition réelle. Ne pas saisir de faux glucides.

## Modes spécifiques
| | SmartGuard standard | Objectif temporaire |
|---|---|---|
| Cible Auto basal | 1,00 / 1,10 / 1,20 g/L | 1,50 g/L |
| Auto basal toutes les 5 min | Maintenu | Maintenu |
| Autocorrections | Possibles si activées | Désactivées |
| Durée | — | 30 min–24 h |
Schéma à deux colonnes : conserver Auto basal en vert dans les deux colonnes ; autocorrections en rouge barré uniquement sous objectif temporaire. Anticiper 1–2 h si baisse attendue.

# Control-IQ 7.7
## Bolus et corrections
| Élément | Description |
|---|---|
| Bolus repas | Glucides / ratio ; éventuelle correction et ajustements du calculateur. |
| Correction hors repas | Cible imposée 1,10 g/L, facteur de correction et IOB. |
| IOB | Durée imposée 5 h en boucle. Tenir compte de l'insuline automatisée. |
| Dose libre | Saisie et remplacement de proposition possibles ; prolongé jusqu'à 2 h en boucle. |
| Autocorrection | Prédiction à 30 min ≥1,80 g/L et autres conditions ; 60 % de correction calculée, maximum 6 U, au plus une fois par heure. Absente en Sommeil. |
| Optimisation | Le facteur agit sur calculateur et automatisation ; le basal du profil est la référence de modulation. |
**Exemple pédagogique.** Glucose 2,10, cible 1,10, facteur 0,50 : correction théorique 2 U avant IOB. Pour une autocorrection dont la correction calculée après ajustements serait 2 U, 60 % correspondent à 1,2 U. La prédiction déclenche l'éligibilité, elle ne suffit pas à déterminer la dose.

## Modes spécifiques
| Action (glucose prédit à 30 min) | Standard | Sommeil | Exercice |
|---|---|---|---|
| Suspension | ≤0,70 | ≤0,70 | ≤0,80 |
| Réduction | ≤1,125 | ≤1,125 | ≤1,40 |
| Augmentation | ≥1,60 | ≥1,20 | ≥1,60 |
| Autocorrection possible | ≥1,80 | Non | ≥1,80 |
Sommeil planifiable ou manuel ; retour progressif au standard 30–60 min. Exercice : minuterie 30 min–8 h ou activation sans minuterie. Vérifier le statut après effort. Ne pas extrapoler à IQ+.

# CamAPS FX hybride
## Bolus et corrections
| Élément | Description |
|---|---|
| Bolus repas | Glucides / ratio ; glucose capteur non intégré par défaut, sélection possible. |
| Correction hors repas | Confirmer glucose réel, laisser glucides vides ; facteur, cible du calculateur et IOB. |
| IOB | Déduite de la correction, pas du repas ; durée programmable 2–8 h distincte du modèle interne. |
| Dose libre | Saisie directe et modification en U non confirmées sur interface française. |
| Repas complexes | Ajouter un repas à absorption lente : couverture progressive sur 3–4 h selon hausse du glucose, pas un bolus prolongé prédéterminé. |
| Optimisation | Ratio et sensibilité pour calculateur ; cible personnalisée et modes pour automatisation. |
**Exemple pédagogique.** 40 g, ratio 10 : 4 U de composante repas. Pour une correction théorique de 2 U avec 0,5 U d'IOB, composante correction 1,5 U avant autres sécurités. Ne pas soustraire l'IOB du repas seul.

## Modes spécifiques — Boost et Ease-off
| | Standard | Boost | Ease-off |
|---|---|---|---|
| Cible interne | Personnalisée | Conservée | Légèrement relevée |
| Réponse | Adaptative | Intensifiée | Plus prudente |
| Durée maximale | — | 12 h | 24 h |
| Indication | Routine | Besoins temporairement accrus | Besoins temporairement réduits |
**Boost.** Envisager si besoins accrus transitoires (p. ex. corticothérapie) après vérification de la perfusion. Ne remplace jamais le traitement d'une cétose ou d'un défaut d'administration. Les protections hypoglycémiques restent actives. Pas de coefficient fixe de majoration retenu dans le référentiel validable. Situations décrites p. 44 : maladie, douleurs, stress, hormones, stéroïdes, bolus tardif ou oublié, glucides difficiles à estimer. En grossesse, possibilité de programmer le démarrage avant le réveil et pendant le petit-déjeuner, notamment lors de la hausse des besoins vers 16–20 SA.

**Ease-off.** Anticiper de 60–90 min selon fabricant en cas d'effort avec baisse attendue ; consensus 1–2 h. Adapter la durée au risque retardé. Ne pas activer systématiquement pour un effort hyperglycémiant. Autres situations décrites pp. 47–48 : activité inhabituelle, chaleur, alcool, fluctuations hormonales, vomissements ou diarrhée (sans négliger cétones et maintien du basal), premier trimestre, accouchement et premières heures post-partum.

**Activation.** Accueil > Boost/Ease-off > durée > Suivant > Confirmer ou Plus tard. Désactiver Blocage si actif. Arrêt anticipé : icône « Annuler » à droite du bandeau actif ou planifié, puis « Confirmer » (manuel pp. 46, 50).

**Usage prolongé.** Au-delà de 9 h, avertissement fabricant : Boost, risque de TBR >4 % sous 0,70 g/L (0,63 en grossesse) ; Ease-off, risque de TAR >1,80 g/L dépassant 30 %. Ce ne sont pas les durées maximales. Surveiller le glucose. Si usage récurrent, examiner cible et routine ; effet quantitatif sur apprentissage non établi dans le référentiel. Le fabricant indique que certaines activités quotidiennes régulières peuvent être prises en compte par l’algorithme (p. 47) ; cela ne démontre pas une pondération particulière des données recueillies sous Boost ou Ease-off.

# CamAPS Liberty
## Bolus et corrections
| Élément | Description |
|---|---|
| Bolus repas | Facultatif en Auto mode Liberty. Si choisi, 10–15 min avant repas, dose individualisée éventuellement réduite. |
| Correction hors repas | Possible selon guide français. Éviter association simultanée avec Boost. |
| IOB | Ne pas extrapoler une formule spécifique Liberty non publiée. |
| Dose libre | Non confirmée. |
| Repas complexes | Déclaration absorption lente facultative ; signaler traitement des hypoglycémies. |
| Optimisation | Évaluer TIR/TBR, excursions et charge thérapeutique ; discuter hybride si résultats insuffisants. |
Pas de bolus oublié au sens hybride lorsque le repas n'est pas annoncé en Liberty. Éviter les bolus tardifs. Auto mode OFF : reprendre les bolus habituels. Modes Boost/Ease-off disponibles selon guide français, vérifier version ; ne pas extrapoler de coefficients propres à Liberty.

# Repères transversaux
| Situation | Conduite |
|---|---|
| Bolus tardif en hybride | Consensus : envisager demi-bolus à 30–60 min ; au-delà, correction proposée seule si appropriée. Individualiser selon tendance, repas et IOB. |
| Repas complexes | CIQ prolongé ≤2 h ; CamAPS absorption lente ; OP5/780G pas de prolongé en boucle. |
| Hyperglycémie persistante | Confirmer au lecteur, cétones, perfusion, remplacement du dispositif suspect et secours selon protocole. |
| Injection externe | IOB non connue de la boucle ; consensus envisage 2–4 h hors AID avec basal fiable, sans délai universel de reprise. |
Sources repliables : 08 §§2–8 ; référentiel parties 2–5 ; Phillip et al. doi:10.1210/endrev/bnac022 ; Moser et al. doi:10.1007/s00125-024-06308-z. Les références et versions non confirmées restent signalées.
