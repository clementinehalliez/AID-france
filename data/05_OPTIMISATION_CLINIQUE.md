# Optimisation clinique AID — France
Version 1.0 provisoire — 27/11/2026. Aide à la décision pour professionnels. Périmètre : OP5, 780G, Control-IQ 7.7, CamAPS FX hybride ; complément Liberty OPT-17. Les conseils de bolus repas des systèmes hybrides ne s’appliquent pas systématiquement à Liberty. Ne pas extrapoler aux versions ultérieures. Les propositions de réglage sont conditionnelles, non des prescriptions automatiques.

## 0. Lecture initiale et sécurité
- Vérifier version, capteur, insuline compatible, temps en automatisé, interruptions, perfusion, concordance capillaire si doute, contexte (activité, maladie, médicaments, repas).
- Examiner AGP et journées individuelles : TIR 0,70–1,80 g/L, TBR <0,70 et <0,54, TAR >1,80 et >2,50, CV, DQT, bolus, glucides, corrections, délivrance automatique et limites lorsqu'affichées. Repères adultes usuels : TIR >70 %, TBR <4 % et <1 % respectivement, CV ≤36 % ; individualiser notamment grossesse et fragilité. Priorité aux hypoglycémies.
- Comparer des journées similaires ; distinguer événement isolé et profil reproductible. Vérifier les réglages de secours même s'ils ne pilotent pas directement l'algorithme.
- Hyperglycémie persistante, notamment >2,50 g/L malgré correction : confirmer au lecteur, mesurer les cétones, vérifier et remplacer le dispositif de perfusion suspect, correction par injection selon protocole individuel si défaut suspecté. Ne pas multiplier les bolus via un site défaillant. L'injection externe peut être inconnue de l'algorithme : gérer le retour en boucle selon le manuel et le protocole de secours, sans interrompre l'apport basal nécessaire. Vomissements, douleur abdominale, polypnée, altération clinique ou cétose importante : évaluation urgente. Ne pas attendre l'adaptation algorithmique. [P tableau 12 et recommandations de formation ; O p.174 ; F]

## 1. Matrice des leviers directs (rappel)
| Système | Administration automatisée | Bolus utilisateur | À ne pas modifier dans le seul but d'intensifier le basal automatique |
|---|---|---|---|
| OP5 | Cible | Ratio, sensibilité, durée d'action, seuil de correction | Basal programmé après initialisation, basal maximal, durée d'action |
| 780G | Cible Auto basal ; AIT pour corrections | Ratio, AIT | Basal manuel, basal maximal manuel, sensibilité manuelle |
| Control-IQ 7.7 | Basal programmé, facteur de correction | Ratio, facteur | Durée d'action et cible imposées en boucle, limite basale manuelle |
| CamAPS FX | Cible personnalisée, Boost/Ease-off | Ratio, sensibilité, durée, cible bolus | Basal manuel, durée programmable |
Effets indirects via doses réelles possibles, non quantifiés. AIT SmartGuard : effet propre sur Auto basal non établi. [R, O tableau 2, T tableaux 2–3]

## 2. Situations cliniques
### OPT-01 — Hyperglycémie nocturne
Vérifier repas/bolus tardifs, tendance avant coucher, corrections, limites de délivrance, temps automatique, perfusion. Si hausse reproductible sans cause externe : OP5 cible nocturne plus basse si possible ; 780G cible plus basse, AIT seulement si corrections insuffisantes ; Control-IQ profil basal et facteur, vérifier mode Sommeil (pas d'autocorrection) ; CamAPS cible nocturne. Ne pas intensifier si hypoglycémies concomitantes. [R, O, T]
### OPT-02 — Hyperglycémie à jeun / phénomène de l'aube
Distinguer glycémie déjà élevée au coucher et hausse tardive sans apport. Examiner horaire, délivrance et bolus actifs. Même leviers qu'OPT-01, en privilégiant le segment pertinent quand programmable. SmartGuard : cible non segmentée ; apprécier le risque sur le reste de la journée. [R]
### OPT-03 — Hyperglycémie postprandiale précoce
Vérifier annonce, glucides, ratio (g/U), timing, bolus réduit par calculateur, absorption. Prébolus généralement 10–20 min si adapté à la glycémie, à l'insuline et au repas ; éviter si hypoglycémie imminente. Si sous-dosage reproductible, diminuer le ratio g/U ; consensus P propose parfois 10–20 % d'intensification, non systématique. OP5 : examiner correction inverse si bolus réduit avant repas ; 780G : examiner garde-fous du bolus ; Control-IQ et CamAPS : analyser ratio et bolus réellement délivré. [P tableau 12, O tableau 2, R]
**Spécificité 780G — Safe Meal Bolus :** le bolus repas peut être réduit (jusqu’à 0 U) par une sécurité prédictive de risque d’hypoglycémie sur 4 h ; un ratio plus agressif n’entraîne pas nécessairement une hausse proportionnelle de la dose proposée. Comparer dose théorique et dose effectivement délivrée, tendance et IOB avant toute intensification. Aucune comparaison des ratios horaires entre eux n’est démontrée. Source : manuel SG2 pp.196–201 et [FAQ Medtronic](https://www.medtronic-diabetes.com/en-IE/help-center/faqs/my-bolus-amount-seems-lower-i-was-expecting-when-using-smartguardtm-feature).
### OPT-04 — Hyperglycémie postprandiale tardive
Rechercher repas gras/protéiné, sous-estimation, gastroparesie, bolus tardif, perfusion. Control-IQ 7.7 : bolus prolongé possible (max 2 h en boucle) si approprié ; CamAPS : fonction repas à absorption lente, différente d'un bolus prolongé prédéterminé. OP5 et 780G : ne pas extrapoler les fonctions de bolus prolongé manuel à la boucle. Prudence avec supplément tardif car l'algorithme a pu augmenter l'insuline. [P tableau 12, R]
### OPT-05 — Hyperglycémie persistante
Appliquer section 0 avant tout réglage. Examiner durée, réponse aux corrections, cétones, canule/cathéter, insuline, capteur. Boost ou baisse de cible ne remplace pas le traitement d'un défaut de perfusion. [P, O, F]
### OPT-06 — Hypoglycémie nocturne
Rechercher bolus dîner/correction tardive, activité antérieure, compression du capteur, alcool. OP5/CamAPS : cible nocturne plus haute si excès automatisé ; 780G : cible plus haute si indiqué, AIT plus longue si corrections responsables ; Control-IQ : réduire basal du segment si excès basal identifié, facteur moins agressif si corrections en cause. [R, T]
### OPT-07 — Hypoglycémie postprandiale
Vérifier ratio trop agressif, surestimation glucides, repas incomplet, activité, bolus tardif superposé à l'insuline automatique. Augmenter g/U si excès prandial démontré. Ne pas relever systématiquement la cible pour compenser un ratio inadéquat. [P, R]
### OPT-08 — Hypoglycémie après correction
Identifier correction utilisateur vs automatique, IOB affichée et injection externe. OP5 : revoir sensibilité/durée pour bolus utilisateur ; 780G : AIT plus longue si excès de corrections établi ; Control-IQ : facteur moins agressif ; CamAPS : revoir sensibilité/durée/cible du calculateur pour corrections utilisateur. Ne pas assimiler IOB affichée entre systèmes. [R, O, T]
### OPT-09 — Activité physique
Si baisse attendue, anticiper de 1–2 h : OP5 Activité (1,50), 780G objectif temporaire (1,50, autocorrections désactivées), Control-IQ Exercice (1,40–1,60, autocorrections possibles), CamAPS Ease-off et/ou cible plus haute. Examiner IOB prandiale, horaire et type d'effort ; réduction individualisée du bolus si effort proche du repas. Ne pas relever systématiquement la cible pour un effort qui augmente le glucose. Adapter durée après effort et surveiller hypoglycémie retardée. [E sections spécifiques, P tableau 12, F]
### OPT-10 — Variabilité importante
Prioriser TBR, puis identifier alternance hypo/resucrage/hyper/correction, repas irréguliers, déconnexions, activité, capteur. Corriger le mécanisme dominant avant de modifier plusieurs réglages. Pour une hypo simple sous AID avec délivrance réduite, P propose initialement 5–10 g et réévaluation à 15 min ; adapter si effort, bolus excessif, hypo sévère ou protocole individuel. Hypo sévère : glucagon/urgence selon situation, pas de prise orale si trouble de conscience. [P tableau 12, F]
### OPT-11 — Bolus manuels sans déclaration de glucides
Distinguer dose saisie manuellement et bolus calculé ; vérifier doses réelles, timing, IOB, estimation des repas. OP5 : effet propre de l'absence de glucides sur apprentissage non établi ; CamAPS : données repas utilisées par modèle, effet quantitatif inconnu ; 780G : effet propre sur Auto basal non établi ; Control-IQ : pas de conclusion sur effet propre d'apprentissage. Favoriser annonce correcte et calculateur adapté ; ne pas inventer de glucides pour forcer une correction. [R, P]
### OPT-12 — Bolus oublié ou tardif
Risque de cumul avec délivrance automatique. P tableau 12 propose d'envisager demi-bolus si 30–60 min après début du repas, puis correction recommandée par système seul au-delà de 60 min ; ce n'est pas une règle universelle, vérifier glucose, tendance, IOB, repas et consignes propres au dispositif. Ne pas appliquer rétroactivement un bolus complet sans analyse. [P]
### OPT-13 — Corrections manuelles excessives
Examiner fréquence, intervalle, IOB, corrections automatiques, injections externes. Éviter cumul et faux glucides ; vérifier si défaut de perfusion ou ratio insuffisant. Ajuster le calculateur seulement si son inadéquation est démontrée (OPT-08). [P, R]
### OPT-14 — Besoins rapidement évolutifs (maladie, corticoïdes, etc.)
Vérifier cétones et perfusion, identifier temporalité et risque de baisse rapide des besoins. CamAPS Boost peut être envisagé si approprié, jamais comme traitement de cétose ; autres leviers directs selon section 1. En cas de maladie/cétose, plan de secours individualisé et éventuel passage manuel selon protocole. Ne pas supposer que l'apprentissage compense immédiatement. [P, R]
### OPT-15 — Suspicion d'adaptation inadéquate
Examiner évolution DQT, changements de Pod/pompe, historique réel, temps en boucle, besoins et bolus. OP5 : adaptation à chaque changement de Pod ; 780G : historique insulinique ; Control-IQ : limites adaptées à DQT ; CamAPS : modèle adaptatif. Ne pas réinitialiser sans indication fabricant et plan de réinitialisation sécurisé. Pas de délai universel ni de formule propriétaire validée. [R]
### OPT-16 — Sorties fréquentes / mode dégradé
Identifier motif exact et durée, signal capteur, Bluetooth, alarmes, limites, matériel, calibrations si applicables. Suivre procédure du manuel de la version ; vérifier basal de secours et disponibilité du matériel. Ne pas traiter une perte de connectivité par intensification des réglages. [R]

### OPT-17 — CamAPS Liberty : optimisation et choix du mode
[FABRICANT] Manuel RevAU pp. 68–69 : en Auto mode Liberty, les repas et collations ne nécessitent pas de bolus ; si Auto mode OFF, reprendre les bolus habituels. Ne pas interpréter une absence de bolus comme un oubli en Liberty (OPT-11/12 concernent l'hybride).
- Vérifier mode réel, temps Auto/Liberty, TIR/TBR, excursions postprandiales, nombre de bolus, perfusion, poids et cible ; évaluer aussi la charge thérapeutique.
- Hyperglycémies postprandiales répétées : analyser repas, cible et délivrance ; discuter bolus préprandial ponctuel si disponible et approprié, ou retour hybride. Éviter les corrections tardives empiriques. Ne pas modifier le ratio ou la durée programmable pour intensifier directement Liberty.
- Hypoglycémie : fonction Ajouter un repas > Traitement contre l'hypoglycémie si disponible ; activité : Ease-off anticipé ; besoins accrus : Boost si disponible, après vérification de la perfusion. Voir référentiel partie 5 §§ 6–7 et 13.
- Hyperglycémie persistante : appliquer section 0, ne pas attendre l'adaptation ni utiliser Boost pour compenser une perfusion défaillante.
- [DEDUCTION] Choisir Liberty en fonction des contraintes et des résultats réels : fatigue du comptage, bolus omis, charge mentale ; hybride si contrôle optimal et priorité à la performance. Liberty non recommandé <13 ans et grossesse (notice). Les chiffres observationnels 2026 de la fiche 06 ne sont pas vérifiés sur la communication originale ; ne pas les utiliser comme objectif individuel.

## 3. Réévaluation
Documenter hypothèse, intervention, date, métriques avant/après, contexte comparable, événements hypo et hyper. Modifier peu de paramètres à la fois si sécurité compatible. Réévaluation rapprochée si hypoglycémie ou risque de cétose ; sinon plusieurs jours comparables, éventuellement 1–2 semaines selon contexte. Le délai de suivi n'est pas un délai d'action algorithmique. Aucun pourcentage universel d'ajustement n'est retenu.

## 4. Sources et statut
- P : Phillip et al., Consensus Recommendations for the Use of Automated Insulin Delivery Technologies in Clinical Practice, Endocr Rev 2023;44:254–280, [DOI](https://doi.org/10.1210/endrev/bnac022), tableau 12 p.270 et recommandations de formation. Fichier ConsensusfortheuseofACL2023.pdf.
- E : Moser et al., EASD/ISPAD position statement on physical activity and AID, Diabetologia 2025, [DOI](https://doi.org/10.1007/s00125-024-06308-z), recommandations générales et sections spécifiques. Fichier s00125-024-06308-z.pdf.
- F : Renard et al., Actualisation de la prise de position des experts français sur l'insulinothérapie automatisée en boucle fermée, Med Mal Metab 2024;18:343–393, [DOI](https://doi.org/10.1016/j.mmm.2024.04.002), passages activité physique et éducation à la sécurité. Fichier mmm_526_0.pdf.
- O : Berget et al., Clinical Diabetes 2022, [DOI](https://doi.org/10.2337/cd21-0083), tableau 2 et p.174. Fichier diaclincd210083.pdf.
- T : Chico et al., Diabetes Ther 2024, [article](https://pmc.ncbi.nlm.nih.gov/articles/PMC10786785/). Fichier 13300_2023_Article_1486.pdf.
- R : référentiels locaux 00 à 04, avec références fabricant paginées. Les propositions spécifiques sont des déductions cliniques à partir des mécanismes documentés, pas des essais comparatifs validant chaque intervention.
Statut provisoire : lecture ciblée des consensus et des fiches, pas de nouvel audit intégral des manuels, rapports de téléchargement ou versions récentes. Pas de recherche externe nouvelle : publications originales disponibles dans le projet. Grossesse, pédiatrie, périopératoire et protocoles chiffrés de cétose nécessitent des fiches dédiées ; non couverts ici.


Complément du 27/11/2026 : OPT-17 ajouté ; source primaire RevAU pp. 68–69 et référentiel partie 5 § 13. Les orientations sont des déductions cliniques, non des recommandations comparatives validées.
