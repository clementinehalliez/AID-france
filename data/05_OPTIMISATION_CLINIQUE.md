# Optimisation clinique AID — France
Version 1.4 provisoire — 30/11/2026. Aide à la décision pour professionnels. Périmètre : OP5, 780G, Control-IQ 7.7, CamAPS FX hybride ; complément Liberty OPT-17. Les conseils de bolus repas des systèmes hybrides ne s’appliquent pas systématiquement à Liberty. Ne pas extrapoler aux versions ultérieures. Les propositions de réglage sont conditionnelles, non des prescriptions automatiques.

## 0. Lecture initiale et sécurité
- Vérifier version, capteur, insuline compatible, temps en automatisé, interruptions, perfusion, concordance capillaire si doute, contexte (activité, maladie, médicaments, repas).
- Examiner AGP et journées individuelles : TIR 0,70–1,80 g/L, TBR <0,70 et <0,54, TAR >1,80 et >2,50, CV, DQT, bolus, glucides, corrections, délivrance automatique et limites lorsqu'affichées. Repères adultes usuels : TIR >70 %, TBR <4 % et <1 % respectivement, CV ≤36 %, TAR >1,80 <25 %, TAR >2,50 <5 % ; individualiser notamment grossesse et fragilité. Priorité aux hypoglycémies.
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
**Complément sécurité — cétonémie et injection externe (v1.3).** Mesurer les cétones dès suspicion de défaut de perfusion ou maladie, même sans hyperglycémie majeure, particulièrement en grossesse. Repères prudents (protocoles internationaux, à adapter localement) : <0,6 mmol/L habituellement normal ; 0,6–<1,5 : intervention selon protocole, hydratation si possible et contrôle glucose/cétones en 1–2 h ; 1,5–<3 : évaluation médicale urgente ; ≥3 : évaluation hospitalière urgente. Les symptômes d’acidocétose ou l’absence de réponse à l’insuline imposent une évaluation urgente quel que soit le chiffre. Le diagnostic d’acidocétose requiert l’évaluation de l’acidose. Les protocoles diffèrent légèrement sur les bornes ; aucune dose de secours universelle. Sources : [NHS](https://www.nhs.uk/conditions/diabetic-ketoacidosis/), [Gloucestershire NHS](https://www.gloshospitals.nhs.uk/your-visit/patient-information-leaflets/testing-for-ketones-sick-day-rules-in-type-1-diabetes/), [Frimley NHS](https://www.fhft.nhs.uk/patients-and-visitors/patient-information-library/diabetes-ketone-management-and-sick-day-rules).

[P tableau 12, PDF original relu] Après correction injectée hors pompe, le consensus propose de désactiver l’AID pendant 2–4 h pour limiter les erreurs d’IOB. Ce délai n’est pas une règle fabricant universelle ni une autorisation de reprendre automatiquement à 4 h. Maintenir une insulinothérapie basale fiable en mode manuel ou par relais prescrit ; noter dose/heure/type, contrôler glucose/cétones et reprendre selon notice, évolution et insuline résiduelle. L’IOB peut aussi surestimer l’insuline réellement absorbée si cathéter défaillant. Délais spécifiques fabricants non audités.

### OPT-06 — Hypoglycémie nocturne
Rechercher bolus dîner/correction tardive, activité antérieure, compression du capteur, alcool. OP5/CamAPS : cible nocturne plus haute si excès automatisé ; 780G : cible plus haute si indiqué, AIT plus longue si corrections responsables ; Control-IQ : réduire basal du segment si excès basal identifié, facteur moins agressif si corrections en cause. [R, T]
### OPT-07 — Hypoglycémie postprandiale
Vérifier ratio trop agressif, surestimation glucides, repas incomplet, activité, bolus tardif superposé à l'insuline automatique. Augmenter g/U si excès prandial démontré. Ne pas relever systématiquement la cible pour compenser un ratio inadéquat. [P, R]
### OPT-08 — Hypoglycémie après correction
Identifier correction utilisateur vs automatique, IOB affichée et injection externe. OP5 : revoir sensibilité/durée pour bolus utilisateur ; 780G : AIT plus longue si excès de corrections établi ; Control-IQ : facteur moins agressif ; CamAPS : revoir sensibilité/durée/cible du calculateur pour corrections utilisateur. Ne pas assimiler IOB affichée entre systèmes. [R, O, T]
### OPT-09 — Activité physique
Si baisse attendue, anticiper de 1–2 h : OP5 Activité (1,50), 780G objectif temporaire (1,50, autocorrections désactivées), Control-IQ Exercice (1,40–1,60, autocorrections possibles), CamAPS Ease-off et/ou cible plus haute. Examiner IOB prandiale, horaire et type d'effort ; réduction individualisée du bolus si effort proche du repas. Ne pas relever systématiquement la cible pour un effort qui augmente le glucose. Adapter durée après effort et surveiller hypoglycémie retardée. [E sections spécifiques, P tableau 12, F]
**Repères EASD/ISPAD (E, tableaux 2–3, PDF original relu).** Pour effort avec baisse attendue, cible haute 1–2 h avant ; si repas <2 h avant, envisager réduction du bolus 25–33 %. Si glucose au départ <0,90 g/L, envisager 10–20 g de glucides rapides ; pendant effort, si <1,26 g/L, 3–20 g selon flèche et contexte, contrôle toutes les 20–30 min. Ces quantités ne sont pas cumulatives ni systématiques. Si effort non planifié, activer cible haute au départ si baisse attendue ; besoins glucidiques parfois plus importants. Retour habituel aux réglages usuels après effort, prolongation jusqu’à 2 h envisageable si glucose bas/risque persistant, individualiser la nuit. En cas d’effort hyperglycémiant, ne pas appliquer automatiquement la cible haute ou la réduction prandiale. Hyperglycémie avec symptômes : vérifier perfusion et cétones ; différer l’effort en cas de cétose significative. [Moser et al.](https://doi.org/10.1007/s00125-024-06308-z).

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


## 5. Annexes cliniques par système — 79 synthèses — révision ciblée V13

Reprise du document de travail V9, à lire avec les sections 0–4 qui priment en cas de divergence. Validation bibliographique individuelle non exhaustive ; propositions conditionnelles, non prescriptions. Les références OPT renvoient aux sections transversales du présent document.

### Omnipod 5

#### OPT-01 — Hyperglycémie nocturne

- **Causes possibles :** Repas tardif, correction insuffisante ou délivrance limitée.
- **À vérifier :** Comparer coucher et nuit ; vérifier bolus, perfusion, temps en boucle et délivrance.
- **Ajustements prioritaires :** Abaisser la cible nocturne si possible.
- **Limites du réglage :** Basal programmé après initialisation et basal maximal : pas de levier direct du basal automatique.
- **Précautions :** Ne pas intensifier en présence d’hypoglycémies concomitantes.
- **Réévaluation :** Comparer les nuits similaires : TIR, TBR, glucose au coucher et délivrance automatique.

**Complément clinique 30/11/2026 :** Si cible déjà 1,10 g/L, analyser DQT, changements de Pod, mode limité, plafond et bolus du dîner ; ne pas augmenter le basal maximal manuel.

Source : OPT-01 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-02 — Hyperglycémie à jeun / phénomène de l'aube

- **Causes possibles :** Hausse tardive sans apport ou hyperglycémie déjà présente au coucher.
- **À vérifier :** Repérer le début de la hausse, les bolus actifs et la délivrance.
- **Ajustements prioritaires :** Abaisser la cible nocturne si possible.
- **Limites du réglage :** Basal programmé après initialisation et basal maximal : pas de levier direct du basal automatique.
- **Précautions :** Évaluer aussi le risque hypoglycémique diurne.
- **Réévaluation :** Comparer l’heure de début et l’amplitude de la hausse avant le réveil, ainsi que les hypoglycémies.

**Complément clinique 30/11/2026 :** Si cible minimale, analyser heure de hausse et délivrance réelle.

Source : OPT-02 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-03 — Hyperglycémie postprandiale précoce

- **Causes possibles :** Bolus tardif, glucides sous-estimés ou dose prandiale insuffisante.
- **À vérifier :** Comparer glucides, dose proposée, dose délivrée et tendance avant repas.
- **Ajustements prioritaires :** Si sous-dosage reproductible, diminuer g/U ; vérifier correction inverse.
- **Précautions :** Prébolus 10–20 min si adapté ; éviter si hypoglycémie imminente.
- **Réévaluation :** Comparer les excursions précoces, les doses réellement délivrées et les hypoglycémies après des repas similaires.

**Complément clinique 30/11/2026 :** Examiner correction inverse, IOB et ajustement de tendance SmartBolus.

Source : OPT-03 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-04 — Hyperglycémie postprandiale tardive

- **Causes possibles :** Repas gras/protéiné, absorption retardée, sous-estimation ou défaut de perfusion.
- **À vérifier :** Examiner la courbe tardive et l’insuline déjà administrée.
- **Ajustements prioritaires :** Analyser la couverture initiale du repas et individualiser la stratégie prandiale ; le bolus prolongé n’est disponible qu’en mode manuel.
- **Précautions :** Éviter un supplément tardif empirique : risque de cumul.
- **Réévaluation :** Comparer la durée des excursions tardives et les hypoglycémies secondaires après des repas similaires.

**Complément clinique 30/11/2026 :** Pas de bolus prolongé en automatisé.

Source : OPT-04 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-05 — Hyperglycémie persistante

- **Causes possibles :** Défaut de perfusion, insuline altérée ou besoins accrus.
- **À vérifier :** Confirmer au lecteur, mesurer les cétones, vérifier la canule et la réponse aux corrections.
- **Ajustements prioritaires :** Traiter en priorité le défaut de perfusion suspecté : remplacer le dispositif et corriger par injection selon le protocole individuel.
- **Limites du réglage :** Ne pas attendre une adaptation algorithmique.
- **Précautions :** Tenir compte de l’insuline injectée, inconnue de la boucle ; gérer la reprise selon le protocole sans interrompre l’apport basal nécessaire. Évaluation urgente si cétose importante, vomissements ou altération clinique.
- **Réévaluation :** Contrôler rapidement glucose capillaire et cétonémie selon le protocole de secours ; escalade urgente si aggravation.

**Complément clinique 30/11/2026 :** Si défaut de perfusion, l’IOB affichée peut surestimer l’insuline effectivement absorbée. Après injection externe, envisager selon consensus 2–4 h hors automatisation avec apport basal fiable ; délai non universel, selon notice et protocole. Voir section 0.

Source : OPT-05 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-06 — Hypoglycémie nocturne

- **Causes possibles :** Bolus tardif, activité antérieure, alcool ou compression du capteur.
- **À vérifier :** Identifier si l’excès vient du bolus ou de la délivrance automatique.
- **Ajustements prioritaires :** Relever la cible nocturne si excès automatisé.
- **Limites du réglage :** Basal programmé après initialisation et basal maximal : pas de levier direct du basal automatique.
- **Précautions :** Priorité à la prévention des hypoglycémies.
- **Réévaluation :** Contrôler rapidement la fréquence, la profondeur et la durée des hypoglycémies nocturnes.

**Complément clinique 30/11/2026 :** Confirmer au lecteur si suspicion d’artefact ou discordance clinique ; distinguer bolus du dîner, correction tardive et délivrance automatique.

Source : OPT-06 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-07 — Hypoglycémie postprandiale

- **Causes possibles :** Ratio trop agressif, repas incomplet, activité ou cumul insulinique.
- **À vérifier :** Comparer dose, glucides réellement consommés et délivrance automatique.
- **Ajustements prioritaires :** Augmenter g/U si excès prandial démontré.
- **Précautions :** Ne pas relever systématiquement la cible pour compenser un ratio inadéquat.
- **Réévaluation :** Contrôler le délai entre bolus et hypoglycémie, les resucrages et les excursions après repas similaires.

**Complément clinique 30/11/2026 :** Distinguer hypoglycémie précoce par bolus excessif et hypoglycémie après pic par cumul ; ne modifier le ratio que si excès prandial établi.

Source : OPT-07 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-08 — Hypoglycémie après correction

- **Causes possibles :** Correction excessive ou cumul avec insuline automatique ou injection externe.
- **À vérifier :** Identifier correction utilisateur ou automatique et IOB affichée.
- **Ajustements prioritaires :** Revoir sensibilité et durée d’action si correction utilisateur excessive.
- **Précautions :** Ne pas assimiler IOB et insuline réellement active après injection externe.
- **Réévaluation :** Examiner dose, IOB et délai correction-hypoglycémie ; réévaluer rapidement si récidive.

**Complément clinique 30/11/2026 :** Analyser sensibilité et durée d’action du calculateur, distinctes du contrôle automatique.

Source : OPT-08 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-09 — Activité physique

- **Causes possibles :** Effort avec baisse attendue du glucose et insuline prandiale active.
- **À vérifier :** Examiner type, horaire, durée et IOB avant effort.
- **Ajustements prioritaires :** Activer Activité (1,50 g/L) 1–2 h avant si baisse attendue.
- **Précautions :** Surveiller les hypoglycémies retardées ; ne pas relever systématiquement la cible si effort hyperglycémiant.
- **Réévaluation :** Comparer les profils pendant et après des efforts similaires, y compris les hypoglycémies retardées.

**Complément clinique 30/11/2026 :** Activité : cible 1,50 g/L ; cible du calculateur inchangée.

Source : OPT-09 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-10 — Variabilité importante

- **Causes possibles :** Alternance hypo, resucrage, hyper et corrections ; repas irréguliers ou interruptions.
- **À vérifier :** Prioriser TBR puis identifier le mécanisme dominant.
- **Ajustements prioritaires :** Corriger le mécanisme dominant avant de modifier plusieurs paramètres.
- **Précautions :** Hypoglycémie simple : adapter resucrage au contexte ; si trouble de conscience, pas de prise orale, glucagon/urgence selon situation.
- **Réévaluation :** Comparer CV, TIR, TBR et fréquence du mécanisme dominant.

**Complément clinique 30/11/2026 :** Prioriser TBR, puis analyser resucrages, bolus, corrections répétées, interruptions et CV (repère adulte ≤36 %).

Source : OPT-10 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-11 — Bolus manuels sans déclaration de glucides

- **Causes possibles :** Bolus saisi sans glucides déclarés.
- **À vérifier :** Comparer dose saisie, dose calculée, timing et IOB.
- **Ajustements prioritaires :** L’effet propre de l’absence de glucides sur l’apprentissage n’est pas établi. Favoriser annonce correcte et calculateur.
- **Précautions :** Ne pas saisir de faux glucides pour forcer une correction.
- **Réévaluation :** Comparer doses réellement administrées, excursions et recours au calculateur.

**Complément clinique 30/11/2026 :** Dose libre possible ; les doses délivrées contribuent à la DQT et à l’IOB, sans effet propre démontré de l’absence de glucides.

Source : OPT-11 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-12 — Bolus oublié ou tardif

- **Causes possibles :** Bolus oublié ou retardé avec délivrance automatique déjà augmentée.
- **À vérifier :** Vérifier délai depuis repas, tendance et IOB.
- **Ajustements prioritaires :** Selon le consensus international, envisager un demi-bolus à 30–60 min du repas ; au-delà, envisager la correction proposée par le système. Individualiser selon tendance et insuline active.
- **Limites du réglage :** Ne pas appliquer automatiquement une dose complète tardive.
- **Précautions :** Ne pas administrer rétroactivement un bolus complet sans analyse.
- **Réévaluation :** Examiner fréquence des oublis, délai des bolus et hypoglycémies liées au cumul.

**Complément clinique 30/11/2026 :** Examiner IOB et tendance SmartBolus avant rattrapage.

Source : OPT-12 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-13 — Corrections manuelles excessives

- **Causes possibles :** Corrections rapprochées, ratio insuffisant ou défaut de perfusion.
- **À vérifier :** Examiner fréquence, intervalle, IOB et injections externes.
- **Ajustements prioritaires :** Revoir sensibilité et durée d’action si correction utilisateur excessive.
- **Précautions :** Éviter cumul et faux glucides.
- **Réévaluation :** Comparer fréquence des corrections, doses cumulées et hypoglycémies secondaires.

**Complément clinique 30/11/2026 :** Distinguer correction calculée excessive et corrections répétées par le patient ; analyser IOB et délai d’action avant changement des réglages.

Source : OPT-13 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-14 — Besoins rapidement évolutifs (maladie, corticoïdes, etc.)

- **Causes possibles :** Besoins transitoirement accrus ou rapidement décroissants.
- **À vérifier :** Vérifier cétones, perfusion et temporalité des besoins.
- **Ajustements prioritaires :** Revoir la cible si indiqué, après vérification de la perfusion.
- **Limites du réglage :** Basal programmé après initialisation et basal maximal : pas de levier direct du basal automatique.
- **Précautions :** Plan de secours individualisé ; ne pas attendre une adaptation en cas de cétose.
- **Réévaluation :** Surveiller étroitement glucose, besoins et cétones si indiqué ; anticiper la baisse des besoins.

**Complément clinique 30/11/2026 :** Anticiper la diminution des besoins à la fin de la corticothérapie ; surveillance rapprochée et désintensification individualisée. Si hyperglycémie persistante, voir OPT-05.

Source : OPT-14 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-15 — Suspicion d'adaptation inadéquate

- **Causes possibles :** Historique insulinique ou besoins modifiés ; interruptions.
- **À vérifier :** Examiner DQT, changements de dispositif, bolus et temps en boucle.
- **Ajustements prioritaires :** Adaptation à chaque changement de Pod ; examiner DQT.
- **Limites du réglage :** Basal programmé après initialisation et basal maximal : pas de levier direct du basal automatique.
- **Précautions :** Ne pas réinitialiser sans indication fabricant et plan sécurisé.
- **Réévaluation :** Comparer besoins, doses délivrées, temps en boucle et résultats glycémiques sans supposer un délai universel.

**Complément clinique 30/11/2026 :** Analyser DQT, changements de Pod et délivrance automatique.

Source : OPT-15 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-16 — Sorties fréquentes / mode dégradé

- **Causes possibles :** Perte de signal, alarmes, limites ou problème matériel.
- **À vérifier :** Identifier motif exact et durée ; vérifier matériel et basal de secours.
- **Ajustements prioritaires :** Suivre la procédure du manuel de la version et vérifier les réglages de secours.
- **Précautions :** Ne pas intensifier les réglages pour résoudre une perte de connectivité.
- **Réévaluation :** Comparer fréquence, durée et motifs des interruptions après résolution de la cause.

**Complément clinique 30/11/2026 :** Mode limité après 20 min sans données ; minimum basal adaptatif/basal manuel, exception de suspension préalable. Voir référentiel partie 2.

Source : OPT-16 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

### MiniMed 780G

#### OPT-01 — Hyperglycémie nocturne

- **Causes possibles :** Repas tardif, correction insuffisante ou délivrance limitée.
- **À vérifier :** Comparer coucher et nuit ; vérifier bolus, perfusion, temps en boucle et délivrance.
- **Ajustements prioritaires :** Abaisser la cible ; raccourcir AIT uniquement si corrections insuffisantes.
- **Limites du réglage :** Basal manuel, basal maximal manuel et sensibilité manuelle : pas de levier direct du basal automatique.
- **Précautions :** Ne pas intensifier en présence d’hypoglycémies concomitantes.
- **Réévaluation :** Comparer les nuits similaires : TIR, TBR, glucose au coucher et délivrance automatique.

**Complément clinique 30/11/2026 :** Distinguer Auto basal et autocorrections ; AIT agit sur corrections, effet direct sur Auto basal non démontré.

Source : OPT-01 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-02 — Hyperglycémie à jeun / phénomène de l'aube

- **Causes possibles :** Hausse tardive sans apport ou hyperglycémie déjà présente au coucher.
- **À vérifier :** Repérer le début de la hausse, les bolus actifs et la délivrance.
- **Ajustements prioritaires :** Abaisser la cible ; raccourcir AIT uniquement si corrections insuffisantes.
- **Limites du réglage :** Basal manuel, basal maximal manuel et sensibilité manuelle : pas de levier direct du basal automatique.
- **Précautions :** Évaluer aussi le risque hypoglycémique diurne.
- **Réévaluation :** Comparer l’heure de début et l’amplitude de la hausse avant le réveil, ainsi que les hypoglycémies.

**Complément clinique 30/11/2026 :** Analyser Auto basal et autocorrections séparément.

Source : OPT-02 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-03 — Hyperglycémie postprandiale précoce

- **Causes possibles :** Bolus tardif, glucides sous-estimés ou dose prandiale insuffisante.
- **À vérifier :** Comparer glucides, dose proposée, dose délivrée et tendance avant repas.
- **Ajustements prioritaires :** Si sous-dosage reproductible, diminuer g/U après analyse du Safe Meal Bolus : réduction prédictive possible jusqu’à 0 U.
- **Limites du réglage :** Basal manuel, basal maximal manuel et sensibilité manuelle : pas de levier direct du basal automatique.
- **Précautions :** Prébolus 10–20 min si adapté ; éviter si hypoglycémie imminente.
- **Réévaluation :** Comparer les excursions précoces, les doses réellement délivrées et les hypoglycémies après des repas similaires.

**Complément clinique 30/11/2026 :** Comparer dose proposée et dose délivrée après Safe Meal Bolus.

Source : OPT-03 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-04 — Hyperglycémie postprandiale tardive

- **Causes possibles :** Repas gras/protéiné, absorption retardée, sous-estimation ou défaut de perfusion.
- **À vérifier :** Examiner la courbe tardive et l’insuline déjà administrée.
- **Ajustements prioritaires :** Analyser la couverture initiale du repas et individualiser la stratégie prandiale ; les bolus carré et duo ne sont pas disponibles en SmartGuard.
- **Limites du réglage :** Basal manuel, basal maximal manuel et sensibilité manuelle : pas de levier direct du basal automatique.
- **Précautions :** Éviter un supplément tardif empirique : risque de cumul.
- **Réévaluation :** Comparer la durée des excursions tardives et les hypoglycémies secondaires après des repas similaires.

**Complément clinique 30/11/2026 :** Pas de bolus carré ou duo en SmartGuard.

Source : OPT-04 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-05 — Hyperglycémie persistante

- **Causes possibles :** Défaut de perfusion, insuline altérée ou besoins accrus.
- **À vérifier :** Confirmer au lecteur, mesurer les cétones, vérifier la canule et la réponse aux corrections.
- **Ajustements prioritaires :** Traiter en priorité le défaut de perfusion suspecté : remplacer le dispositif et corriger par injection selon le protocole individuel.
- **Limites du réglage :** Ne pas attendre une adaptation algorithmique.
- **Précautions :** Tenir compte de l’insuline injectée, inconnue de la boucle ; gérer la reprise selon le protocole sans interrompre l’apport basal nécessaire. Évaluation urgente si cétose importante, vomissements ou altération clinique.
- **Réévaluation :** Contrôler rapidement glucose capillaire et cétonémie selon le protocole de secours ; escalade urgente si aggravation.

**Complément clinique 30/11/2026 :** Si défaut de perfusion, l’IOB affichée peut surestimer l’insuline effectivement absorbée. Après injection externe, envisager selon consensus 2–4 h hors automatisation avec apport basal fiable ; délai non universel, selon notice et protocole. Voir section 0.

Source : OPT-05 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-06 — Hypoglycémie nocturne

- **Causes possibles :** Bolus tardif, activité antérieure, alcool ou compression du capteur.
- **À vérifier :** Identifier si l’excès vient du bolus ou de la délivrance automatique.
- **Ajustements prioritaires :** Relever la cible ; allonger AIT si corrections responsables.
- **Limites du réglage :** Basal manuel, basal maximal manuel et sensibilité manuelle : pas de levier direct du basal automatique.
- **Précautions :** Priorité à la prévention des hypoglycémies.
- **Réévaluation :** Contrôler rapidement la fréquence, la profondeur et la durée des hypoglycémies nocturnes.

**Complément clinique 30/11/2026 :** Confirmer au lecteur si suspicion d’artefact ou discordance clinique ; distinguer bolus du dîner, correction tardive et délivrance automatique.

Source : OPT-06 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-07 — Hypoglycémie postprandiale

- **Causes possibles :** Ratio trop agressif, repas incomplet, activité ou cumul insulinique.
- **À vérifier :** Comparer dose, glucides réellement consommés et délivrance automatique.
- **Ajustements prioritaires :** Augmenter g/U si excès prandial démontré.
- **Limites du réglage :** Basal manuel, basal maximal manuel et sensibilité manuelle : pas de levier direct du basal automatique.
- **Précautions :** Ne pas relever systématiquement la cible pour compenser un ratio inadéquat.
- **Réévaluation :** Contrôler le délai entre bolus et hypoglycémie, les resucrages et les excursions après repas similaires.

**Complément clinique 30/11/2026 :** Distinguer hypoglycémie précoce par bolus excessif et hypoglycémie après pic par cumul ; ne modifier le ratio que si excès prandial établi. Comparer dose proposée et délivrée après ajustement prédictif.

Source : OPT-07 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-08 — Hypoglycémie après correction

- **Causes possibles :** Correction excessive ou cumul avec insuline automatique ou injection externe.
- **À vérifier :** Identifier correction utilisateur ou automatique et IOB affichée.
- **Ajustements prioritaires :** Allonger AIT si excès de corrections établi.
- **Limites du réglage :** Basal manuel, basal maximal manuel et sensibilité manuelle : pas de levier direct du basal automatique.
- **Précautions :** Ne pas assimiler IOB et insuline réellement active après injection externe.
- **Réévaluation :** Examiner dose, IOB et délai correction-hypoglycémie ; réévaluer rapidement si récidive.

**Complément clinique 30/11/2026 :** Analyser AIT et origine utilisateur ou automatique des corrections.

Source : OPT-08 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-09 — Activité physique

- **Causes possibles :** Effort avec baisse attendue du glucose et insuline prandiale active.
- **À vérifier :** Examiner type, horaire, durée et IOB avant effort.
- **Ajustements prioritaires :** Objectif temporaire 1,50 g/L 1–2 h avant ; autocorrections désactivées.
- **Limites du réglage :** Basal manuel, basal maximal manuel et sensibilité manuelle : pas de levier direct du basal automatique.
- **Précautions :** Surveiller les hypoglycémies retardées ; ne pas relever systématiquement la cible si effort hyperglycémiant.
- **Réévaluation :** Comparer les profils pendant et après des efforts similaires, y compris les hypoglycémies retardées.

**Complément clinique 30/11/2026 :** Objectif temporaire 1,50 g/L ; autocorrections désactivées ; si baisse attendue.

Source : OPT-09 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-10 — Variabilité importante

- **Causes possibles :** Alternance hypo, resucrage, hyper et corrections ; repas irréguliers ou interruptions.
- **À vérifier :** Prioriser TBR puis identifier le mécanisme dominant.
- **Ajustements prioritaires :** Corriger le mécanisme dominant avant de modifier plusieurs paramètres.
- **Précautions :** Hypoglycémie simple : adapter resucrage au contexte ; si trouble de conscience, pas de prise orale, glucagon/urgence selon situation.
- **Réévaluation :** Comparer CV, TIR, TBR et fréquence du mécanisme dominant.

**Complément clinique 30/11/2026 :** Prioriser TBR, puis analyser resucrages, bolus, corrections répétées, interruptions et CV (repère adulte ≤36 %).

Source : OPT-10 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-11 — Corrections hors repas sans déclaration de glucides

- **Causes possibles :** Hyperglycémie hors repas ou besoin de correction.
- **À vérifier :** Vérifier glucose, tendance, IOB et correction proposée par SmartGuard.
- **Ajustements prioritaires :** Utiliser la correction proposée sans déclarer de glucides fictifs.
- **Limites du réglage :** La dose proposée en SmartGuard n’est pas un bolus librement choisi.
- **Précautions :** Éviter le cumul de corrections ; vérifier la perfusion si hyperglycémie persistante.
- **Réévaluation :** Comparer doses réellement administrées, excursions et recours au calculateur.

**Complément clinique 30/11/2026 :** Correction sans glucides possible, dose libre non disponible en SmartGuard selon référentiel ; respecter la proposition.

Source : OPT-11 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-12 — Bolus oublié ou tardif

- **Causes possibles :** Bolus oublié ou retardé avec délivrance automatique déjà augmentée.
- **À vérifier :** Vérifier délai depuis repas, tendance et IOB.
- **Ajustements prioritaires :** Selon le consensus international, envisager un demi-bolus à 30–60 min du repas ; au-delà, envisager la correction proposée par le système. Individualiser selon tendance et insuline active.
- **Limites du réglage :** Ne pas appliquer automatiquement une dose complète tardive.
- **Précautions :** Ne pas administrer rétroactivement un bolus complet sans analyse.
- **Réévaluation :** Examiner fréquence des oublis, délai des bolus et hypoglycémies liées au cumul.

**Complément clinique 30/11/2026 :** Respecter sécurités prédictives et dose proposée.

Source : OPT-12 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-13 — Corrections manuelles excessives

- **Causes possibles :** Corrections rapprochées, ratio insuffisant ou défaut de perfusion.
- **À vérifier :** Examiner fréquence, intervalle, IOB et injections externes.
- **Ajustements prioritaires :** Allonger AIT si excès de corrections établi.
- **Limites du réglage :** Basal manuel, basal maximal manuel et sensibilité manuelle : pas de levier direct du basal automatique.
- **Précautions :** Éviter cumul et faux glucides.
- **Réévaluation :** Comparer fréquence des corrections, doses cumulées et hypoglycémies secondaires.

**Complément clinique 30/11/2026 :** Distinguer correction calculée excessive et corrections répétées par le patient ; analyser IOB et délai d’action avant changement des réglages.

Source : OPT-13 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-14 — Besoins rapidement évolutifs (maladie, corticoïdes, etc.)

- **Causes possibles :** Besoins transitoirement accrus ou rapidement décroissants.
- **À vérifier :** Vérifier cétones, perfusion et temporalité des besoins.
- **Ajustements prioritaires :** Revoir cible et AIT si corrections insuffisantes, après vérification de la perfusion.
- **Limites du réglage :** Basal manuel, basal maximal manuel et sensibilité manuelle : pas de levier direct du basal automatique.
- **Précautions :** Plan de secours individualisé ; ne pas attendre une adaptation en cas de cétose.
- **Réévaluation :** Surveiller étroitement glucose, besoins et cétones si indiqué ; anticiper la baisse des besoins.

**Complément clinique 30/11/2026 :** Anticiper la diminution des besoins à la fin de la corticothérapie ; surveillance rapprochée et désintensification individualisée. Si hyperglycémie persistante, voir OPT-05.

Source : OPT-14 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-15 — Suspicion d'adaptation inadéquate

- **Causes possibles :** Historique insulinique ou besoins modifiés ; interruptions.
- **À vérifier :** Examiner DQT, changements de dispositif, bolus et temps en boucle.
- **Ajustements prioritaires :** Examiner historique insulinique.
- **Limites du réglage :** Basal manuel, basal maximal manuel et sensibilité manuelle : pas de levier direct du basal automatique.
- **Précautions :** Ne pas réinitialiser sans indication fabricant et plan sécurisé.
- **Réévaluation :** Comparer besoins, doses délivrées, temps en boucle et résultats glycémiques sans supposer un délai universel.

**Complément clinique 30/11/2026 :** Analyser Auto basal, autocorrections, historique et temps SmartGuard.

Source : OPT-15 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-16 — Sorties fréquentes / mode dégradé

- **Causes possibles :** Perte de signal, alarmes, limites ou problème matériel.
- **À vérifier :** Identifier motif exact et durée ; vérifier matériel et basal de secours.
- **Ajustements prioritaires :** Suivre la procédure du manuel de la version et vérifier les réglages de secours.
- **Précautions :** Ne pas intensifier les réglages pour résoudre une perte de connectivité.
- **Réévaluation :** Comparer fréquence, durée et motifs des interruptions après résolution de la cause.

**Complément clinique 30/11/2026 :** Distinguer maintien temporaire dans SmartGuard et sortie ; suivre liste de vérification et notice de la configuration.

Source : OPT-16 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

### Control-IQ 7.7

#### OPT-01 — Hyperglycémie nocturne

- **Causes possibles :** Repas tardif, correction insuffisante ou délivrance limitée.
- **À vérifier :** Comparer coucher et nuit ; vérifier bolus, perfusion, temps en boucle et délivrance.
- **Ajustements prioritaires :** Revoir basal du segment et facteur de correction ; vérifier mode Sommeil (sans autocorrection).
- **Limites du réglage :** Durée d’action et cible imposées en boucle ; limite basale manuelle non pertinente pour intensifier le basal automatique.
- **Précautions :** Ne pas intensifier en présence d’hypoglycémies concomitantes.
- **Réévaluation :** Comparer les nuits similaires : TIR, TBR, glucose au coucher et délivrance automatique.

**Complément clinique 30/11/2026 :** Analyser profil basal, facteur de correction et mode Sommeil.

Source : OPT-01 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-02 — Hyperglycémie à jeun / phénomène de l'aube

- **Causes possibles :** Hausse tardive sans apport ou hyperglycémie déjà présente au coucher.
- **À vérifier :** Repérer le début de la hausse, les bolus actifs et la délivrance.
- **Ajustements prioritaires :** Revoir basal du segment et facteur de correction ; vérifier mode Sommeil (sans autocorrection).
- **Limites du réglage :** Durée d’action et cible imposées en boucle ; limite basale manuelle non pertinente pour intensifier le basal automatique.
- **Précautions :** Évaluer aussi le risque hypoglycémique diurne.
- **Réévaluation :** Comparer l’heure de début et l’amplitude de la hausse avant le réveil, ainsi que les hypoglycémies.

**Complément clinique 30/11/2026 :** Analyser segment horaire du profil et délivrance.

Source : OPT-02 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-03 — Hyperglycémie postprandiale précoce

- **Causes possibles :** Bolus tardif, glucides sous-estimés ou dose prandiale insuffisante.
- **À vérifier :** Comparer glucides, dose proposée, dose délivrée et tendance avant repas.
- **Ajustements prioritaires :** Si sous-dosage reproductible, diminuer g/U.
- **Limites du réglage :** Durée d’action et cible imposées en boucle ; limite basale manuelle non pertinente pour intensifier le basal automatique.
- **Précautions :** Prébolus 10–20 min si adapté ; éviter si hypoglycémie imminente.
- **Réévaluation :** Comparer les excursions précoces, les doses réellement délivrées et les hypoglycémies après des repas similaires.

**Complément clinique 30/11/2026 :** Distinguer bolus initial et réponse automatisée.

Source : OPT-03 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-04 — Hyperglycémie postprandiale tardive

- **Causes possibles :** Repas gras/protéiné, absorption retardée, sous-estimation ou défaut de perfusion.
- **À vérifier :** Examiner la courbe tardive et l’insuline déjà administrée.
- **Ajustements prioritaires :** Bolus prolongé possible en boucle 7.7 (maximum 2 h), si approprié.
- **Limites du réglage :** Durée d’action et cible imposées en boucle ; limite basale manuelle non pertinente pour intensifier le basal automatique.
- **Précautions :** Éviter un supplément tardif empirique : risque de cumul.
- **Réévaluation :** Comparer la durée des excursions tardives et les hypoglycémies secondaires après des repas similaires.

**Complément clinique 30/11/2026 :** Bolus prolongé possible jusqu’à 2 h en 7.7.

Source : OPT-04 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-05 — Hyperglycémie persistante

- **Causes possibles :** Défaut de perfusion, insuline altérée ou besoins accrus.
- **À vérifier :** Confirmer au lecteur, mesurer les cétones, vérifier la canule et la réponse aux corrections.
- **Ajustements prioritaires :** Traiter en priorité le défaut de perfusion suspecté : remplacer le dispositif et corriger par injection selon le protocole individuel.
- **Limites du réglage :** Ne pas attendre une adaptation algorithmique.
- **Précautions :** Tenir compte de l’insuline injectée, inconnue de la boucle ; gérer la reprise selon le protocole sans interrompre l’apport basal nécessaire. Évaluation urgente si cétose importante, vomissements ou altération clinique.
- **Réévaluation :** Contrôler rapidement glucose capillaire et cétonémie selon le protocole de secours ; escalade urgente si aggravation.

**Complément clinique 30/11/2026 :** Si défaut de perfusion, l’IOB affichée peut surestimer l’insuline effectivement absorbée. Après injection externe, envisager selon consensus 2–4 h hors automatisation avec apport basal fiable ; délai non universel, selon notice et protocole. Voir section 0.

Source : OPT-05 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-06 — Hypoglycémie nocturne

- **Causes possibles :** Bolus tardif, activité antérieure, alcool ou compression du capteur.
- **À vérifier :** Identifier si l’excès vient du bolus ou de la délivrance automatique.
- **Ajustements prioritaires :** Réduire basal du segment si excès basal ; rendre le facteur moins agressif si corrections en cause.
- **Limites du réglage :** Durée d’action et cible imposées en boucle ; limite basale manuelle non pertinente pour intensifier le basal automatique.
- **Précautions :** Priorité à la prévention des hypoglycémies.
- **Réévaluation :** Contrôler rapidement la fréquence, la profondeur et la durée des hypoglycémies nocturnes.

**Complément clinique 30/11/2026 :** Confirmer au lecteur si suspicion d’artefact ou discordance clinique ; distinguer bolus du dîner, correction tardive et délivrance automatique.

Source : OPT-06 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-07 — Hypoglycémie postprandiale

- **Causes possibles :** Ratio trop agressif, repas incomplet, activité ou cumul insulinique.
- **À vérifier :** Comparer dose, glucides réellement consommés et délivrance automatique.
- **Ajustements prioritaires :** Augmenter g/U si excès prandial démontré.
- **Limites du réglage :** Durée d’action et cible imposées en boucle ; limite basale manuelle non pertinente pour intensifier le basal automatique.
- **Précautions :** Ne pas relever systématiquement la cible pour compenser un ratio inadéquat.
- **Réévaluation :** Contrôler le délai entre bolus et hypoglycémie, les resucrages et les excursions après repas similaires.

**Complément clinique 30/11/2026 :** Distinguer hypoglycémie précoce par bolus excessif et hypoglycémie après pic par cumul ; ne modifier le ratio que si excès prandial établi.

Source : OPT-07 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-08 — Hypoglycémie après correction

- **Causes possibles :** Correction excessive ou cumul avec insuline automatique ou injection externe.
- **À vérifier :** Identifier correction utilisateur ou automatique et IOB affichée.
- **Ajustements prioritaires :** Rendre le facteur de correction moins agressif si corrections responsables.
- **Limites du réglage :** Durée d’action et cible imposées en boucle ; limite basale manuelle non pertinente pour intensifier le basal automatique.
- **Précautions :** Ne pas assimiler IOB et insuline réellement active après injection externe.
- **Réévaluation :** Examiner dose, IOB et délai correction-hypoglycémie ; réévaluer rapidement si récidive.

**Complément clinique 30/11/2026 :** Le facteur de correction intervient aussi dans l’automatisation.

Source : OPT-08 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-09 — Activité physique

- **Causes possibles :** Effort avec baisse attendue du glucose et insuline prandiale active.
- **À vérifier :** Examiner type, horaire, durée et IOB avant effort.
- **Ajustements prioritaires :** Mode Exercice 1,40–1,60 g/L 1–2 h avant ; autocorrections possibles.
- **Limites du réglage :** Durée d’action et cible imposées en boucle ; limite basale manuelle non pertinente pour intensifier le basal automatique.
- **Précautions :** Surveiller les hypoglycémies retardées ; ne pas relever systématiquement la cible si effort hyperglycémiant.
- **Réévaluation :** Comparer les profils pendant et après des efforts similaires, y compris les hypoglycémies retardées.

**Complément clinique 30/11/2026 :** Mode Exercice : autocorrections possibles.

Source : OPT-09 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-10 — Variabilité importante

- **Causes possibles :** Alternance hypo, resucrage, hyper et corrections ; repas irréguliers ou interruptions.
- **À vérifier :** Prioriser TBR puis identifier le mécanisme dominant.
- **Ajustements prioritaires :** Corriger le mécanisme dominant avant de modifier plusieurs paramètres.
- **Précautions :** Hypoglycémie simple : adapter resucrage au contexte ; si trouble de conscience, pas de prise orale, glucagon/urgence selon situation.
- **Réévaluation :** Comparer CV, TIR, TBR et fréquence du mécanisme dominant.

**Complément clinique 30/11/2026 :** Prioriser TBR, puis analyser resucrages, bolus, corrections répétées, interruptions et CV (repère adulte ≤36 %).

Source : OPT-10 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-11 — Bolus manuels sans déclaration de glucides

- **Causes possibles :** Bolus saisi sans glucides déclarés.
- **À vérifier :** Comparer dose saisie, dose calculée, timing et IOB.
- **Ajustements prioritaires :** Pas de conclusion sur un effet propre d’apprentissage. Favoriser annonce correcte et calculateur.
- **Limites du réglage :** Durée d’action et cible imposées en boucle ; limite basale manuelle non pertinente pour intensifier le basal automatique.
- **Précautions :** Ne pas saisir de faux glucides pour forcer une correction.
- **Réévaluation :** Comparer doses réellement administrées, excursions et recours au calculateur.

**Complément clinique 30/11/2026 :** Dose libre et modification de la proposition possibles ; ne pas assimiler à adaptation SmartAdjust.

Source : OPT-11 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-12 — Bolus oublié ou tardif

- **Causes possibles :** Bolus oublié ou retardé avec délivrance automatique déjà augmentée.
- **À vérifier :** Vérifier délai depuis repas, tendance et IOB.
- **Ajustements prioritaires :** Selon le consensus international, envisager un demi-bolus à 30–60 min du repas ; au-delà, envisager la correction proposée par le système. Individualiser selon tendance et insuline active.
- **Limites du réglage :** Ne pas appliquer automatiquement une dose complète tardive.
- **Précautions :** Ne pas administrer rétroactivement un bolus complet sans analyse.
- **Réévaluation :** Examiner fréquence des oublis, délai des bolus et hypoglycémies liées au cumul.

**Complément clinique 30/11/2026 :** Examiner autocorrections et basal supplémentaire déjà délivrés.

Source : OPT-12 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-13 — Corrections manuelles excessives

- **Causes possibles :** Corrections rapprochées, ratio insuffisant ou défaut de perfusion.
- **À vérifier :** Examiner fréquence, intervalle, IOB et injections externes.
- **Ajustements prioritaires :** Rendre le facteur de correction moins agressif si corrections responsables.
- **Limites du réglage :** Durée d’action et cible imposées en boucle ; limite basale manuelle non pertinente pour intensifier le basal automatique.
- **Précautions :** Éviter cumul et faux glucides.
- **Réévaluation :** Comparer fréquence des corrections, doses cumulées et hypoglycémies secondaires.

**Complément clinique 30/11/2026 :** Distinguer correction calculée excessive et corrections répétées par le patient ; analyser IOB et délai d’action avant changement des réglages.

Source : OPT-13 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-14 — Besoins rapidement évolutifs (maladie, corticoïdes, etc.)

- **Causes possibles :** Besoins transitoirement accrus ou rapidement décroissants.
- **À vérifier :** Vérifier cétones, perfusion et temporalité des besoins.
- **Ajustements prioritaires :** Revoir basal et facteur selon le profil, après vérification de la perfusion.
- **Limites du réglage :** Durée d’action et cible imposées en boucle ; limite basale manuelle non pertinente pour intensifier le basal automatique.
- **Précautions :** Plan de secours individualisé ; ne pas attendre une adaptation en cas de cétose.
- **Réévaluation :** Surveiller étroitement glucose, besoins et cétones si indiqué ; anticiper la baisse des besoins.

**Complément clinique 30/11/2026 :** Anticiper la diminution des besoins à la fin de la corticothérapie ; surveillance rapprochée et désintensification individualisée. Si hyperglycémie persistante, voir OPT-05.

Source : OPT-14 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-15 — Réponse automatisée insuffisante ou excessive

- **Causes possibles :** Historique insulinique ou besoins modifiés ; interruptions.
- **À vérifier :** Examiner DQT, changements de dispositif, bolus et temps en boucle.
- **Ajustements prioritaires :** Examiner le profil basal, le facteur de correction, la DQT et les limites de délivrance.
- **Limites du réglage :** Control-IQ ne remplace pas le profil basal par un basal adaptatif de type Omnipod 5.
- **Précautions :** Ne pas réinitialiser sans indication fabricant et plan sécurisé.
- **Réévaluation :** Comparer besoins, doses délivrées, temps en boucle et résultats glycémiques sans supposer un délai universel.

**Complément clinique 30/11/2026 :** Comparer basal programmé et délivré, facteur de correction et DQT ; pas de remplacement par un basal adaptatif de type OP5.

Source : OPT-15 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-16 — Sorties fréquentes / mode dégradé

- **Causes possibles :** Perte de signal, alarmes, limites ou problème matériel.
- **À vérifier :** Identifier motif exact et durée ; vérifier matériel et basal de secours.
- **Ajustements prioritaires :** Suivre la procédure du manuel de la version et vérifier les réglages de secours.
- **Précautions :** Ne pas intensifier les réglages pour résoudre une perte de connectivité.
- **Réévaluation :** Comparer fréquence, durée et motifs des interruptions après résolution de la cause.

**Complément clinique 30/11/2026 :** Après 20 min sans CGM : basal du profil plafonné à 3 U/h ; reprise au retour des données. Voir référentiel partie 4.

Source : OPT-16 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

### CamAPS FX hybride

#### OPT-01 — Hyperglycémie nocturne

- **Causes possibles :** Repas tardif, correction insuffisante ou délivrance limitée.
- **À vérifier :** Comparer coucher et nuit ; vérifier bolus, perfusion, temps en boucle et délivrance.
- **Ajustements prioritaires :** Abaisser la cible nocturne si approprié.
- **Limites du réglage :** Basal manuel et durée programmable : pas de levier direct de l’automatisation.
- **Précautions :** Ne pas intensifier en présence d’hypoglycémies concomitantes.
- **Réévaluation :** Comparer les nuits similaires : TIR, TBR, glucose au coucher et délivrance automatique.

**Complément clinique 30/11/2026 :** Distinguer cible pérenne et Boost ponctuel.

Source : OPT-01 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-02 — Hyperglycémie à jeun / phénomène de l'aube

- **Causes possibles :** Hausse tardive sans apport ou hyperglycémie déjà présente au coucher.
- **À vérifier :** Repérer le début de la hausse, les bolus actifs et la délivrance.
- **Ajustements prioritaires :** Abaisser la cible nocturne si approprié.
- **Limites du réglage :** Basal manuel et durée programmable : pas de levier direct de l’automatisation.
- **Précautions :** Évaluer aussi le risque hypoglycémique diurne.
- **Réévaluation :** Comparer l’heure de début et l’amplitude de la hausse avant le réveil, ainsi que les hypoglycémies.

**Complément clinique 30/11/2026 :** Examiner cible horaire et besoin récurrent.

Source : OPT-02 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-03 — Hyperglycémie postprandiale précoce

- **Causes possibles :** Bolus tardif, glucides sous-estimés ou dose prandiale insuffisante.
- **À vérifier :** Comparer glucides, dose proposée, dose délivrée et tendance avant repas.
- **Ajustements prioritaires :** Si sous-dosage reproductible, diminuer g/U.
- **Limites du réglage :** Basal manuel et durée programmable : pas de levier direct de l’automatisation.
- **Précautions :** Prébolus 10–20 min si adapté ; éviter si hypoglycémie imminente.
- **Réévaluation :** Comparer les excursions précoces, les doses réellement délivrées et les hypoglycémies après des repas similaires.

**Complément clinique 30/11/2026 :** Vérifier ratio et calcul prandial distinct de correction.

Source : OPT-03 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-04 — Hyperglycémie postprandiale tardive

- **Causes possibles :** Repas gras/protéiné, absorption retardée, sous-estimation ou défaut de perfusion.
- **À vérifier :** Examiner la courbe tardive et l’insuline déjà administrée.
- **Ajustements prioritaires :** Envisager la fonction repas à absorption lente.
- **Limites du réglage :** Basal manuel et durée programmable : pas de levier direct de l’automatisation.
- **Précautions :** Éviter un supplément tardif empirique : risque de cumul.
- **Réévaluation :** Comparer la durée des excursions tardives et les hypoglycémies secondaires après des repas similaires.

**Complément clinique 30/11/2026 :** Déclaration de repas à absorption lente, distincte du bolus prolongé.

Source : OPT-04 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-05 — Hyperglycémie persistante

- **Causes possibles :** Défaut de perfusion, insuline altérée ou besoins accrus.
- **À vérifier :** Confirmer au lecteur, mesurer les cétones, vérifier la canule et la réponse aux corrections.
- **Ajustements prioritaires :** Traiter en priorité le défaut de perfusion suspecté : remplacer le dispositif et corriger par injection selon le protocole individuel.
- **Limites du réglage :** Ne pas attendre une adaptation algorithmique.
- **Précautions :** Tenir compte de l’insuline injectée, inconnue de la boucle ; gérer la reprise selon le protocole sans interrompre l’apport basal nécessaire. Évaluation urgente si cétose importante, vomissements ou altération clinique.
- **Réévaluation :** Contrôler rapidement glucose capillaire et cétonémie selon le protocole de secours ; escalade urgente si aggravation.

**Complément clinique 30/11/2026 :** Si défaut de perfusion, l’IOB affichée peut surestimer l’insuline effectivement absorbée. Après injection externe, envisager selon consensus 2–4 h hors automatisation avec apport basal fiable ; délai non universel, selon notice et protocole. Voir section 0.

Source : OPT-05 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-06 — Hypoglycémie nocturne

- **Causes possibles :** Bolus tardif, activité antérieure, alcool ou compression du capteur.
- **À vérifier :** Identifier si l’excès vient du bolus ou de la délivrance automatique.
- **Ajustements prioritaires :** Relever la cible nocturne si excès automatisé.
- **Limites du réglage :** Basal manuel et durée programmable : pas de levier direct de l’automatisation.
- **Précautions :** Priorité à la prévention des hypoglycémies.
- **Réévaluation :** Contrôler rapidement la fréquence, la profondeur et la durée des hypoglycémies nocturnes.

**Complément clinique 30/11/2026 :** Confirmer au lecteur si suspicion d’artefact ou discordance clinique ; distinguer bolus du dîner, correction tardive et délivrance automatique.

Source : OPT-06 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-07 — Hypoglycémie postprandiale

- **Causes possibles :** Ratio trop agressif, repas incomplet, activité ou cumul insulinique.
- **À vérifier :** Comparer dose, glucides réellement consommés et délivrance automatique.
- **Ajustements prioritaires :** Augmenter g/U si excès prandial démontré.
- **Limites du réglage :** Basal manuel et durée programmable : pas de levier direct de l’automatisation.
- **Précautions :** Ne pas relever systématiquement la cible pour compenser un ratio inadéquat.
- **Réévaluation :** Contrôler le délai entre bolus et hypoglycémie, les resucrages et les excursions après repas similaires.

**Complément clinique 30/11/2026 :** Distinguer hypoglycémie précoce par bolus excessif et hypoglycémie après pic par cumul ; ne modifier le ratio que si excès prandial établi. IOB non déduite de la composante prandiale.

Source : OPT-07 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-08 — Hypoglycémie après correction

- **Causes possibles :** Correction excessive ou cumul avec insuline automatique ou injection externe.
- **À vérifier :** Identifier correction utilisateur ou automatique et IOB affichée.
- **Ajustements prioritaires :** Revoir sensibilité, durée et cible du calculateur si correction utilisateur excessive.
- **Limites du réglage :** Basal manuel et durée programmable : pas de levier direct de l’automatisation.
- **Précautions :** Ne pas assimiler IOB et insuline réellement active après injection externe.
- **Réévaluation :** Examiner dose, IOB et délai correction-hypoglycémie ; réévaluer rapidement si récidive.

**Complément clinique 30/11/2026 :** Sensibilité, cible du calculateur et durée d’action influencent la correction utilisateur.

Source : OPT-08 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-09 — Activité physique

- **Causes possibles :** Effort avec baisse attendue du glucose et insuline prandiale active.
- **À vérifier :** Examiner type, horaire, durée et IOB avant effort.
- **Ajustements prioritaires :** Ease-off et/ou cible plus haute, anticiper 1–2 h.
- **Limites du réglage :** Basal manuel et durée programmable : pas de levier direct de l’automatisation.
- **Précautions :** Surveiller les hypoglycémies retardées ; ne pas relever systématiquement la cible si effort hyperglycémiant.
- **Réévaluation :** Comparer les profils pendant et après des efforts similaires, y compris les hypoglycémies retardées.

**Complément clinique 30/11/2026 :** Ease-off 60–90 min avant baisse attendue ; si usage récurrent examiner cible et routine.

Source : OPT-09 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-10 — Variabilité importante

- **Causes possibles :** Alternance hypo, resucrage, hyper et corrections ; repas irréguliers ou interruptions.
- **À vérifier :** Prioriser TBR puis identifier le mécanisme dominant.
- **Ajustements prioritaires :** Corriger le mécanisme dominant avant de modifier plusieurs paramètres.
- **Précautions :** Hypoglycémie simple : adapter resucrage au contexte ; si trouble de conscience, pas de prise orale, glucagon/urgence selon situation.
- **Réévaluation :** Comparer CV, TIR, TBR et fréquence du mécanisme dominant.

**Complément clinique 30/11/2026 :** Prioriser TBR, puis analyser resucrages, bolus, corrections répétées, interruptions et CV (repère adulte ≤36 %).

Source : OPT-10 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-11 — Bolus manuels sans déclaration de glucides

- **Causes possibles :** Bolus saisi sans glucides déclarés.
- **À vérifier :** Comparer dose saisie, dose calculée, timing et IOB.
- **Ajustements prioritaires :** Les données repas sont utilisées par le modèle ; effet quantitatif inconnu. Favoriser annonce correcte.
- **Limites du réglage :** Basal manuel et durée programmable : pas de levier direct de l’automatisation.
- **Précautions :** Ne pas saisir de faux glucides pour forcer une correction.
- **Réévaluation :** Comparer doses réellement administrées, excursions et recours au calculateur.

**Complément clinique 30/11/2026 :** Correction sans glucides possible ; dose libre non établie ; IOB déduite de correction et non du repas.

Source : OPT-11 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-12 — Bolus oublié ou tardif

- **Causes possibles :** Bolus oublié ou retardé avec délivrance automatique déjà augmentée.
- **À vérifier :** Vérifier délai depuis repas, tendance et IOB.
- **Ajustements prioritaires :** Selon le consensus international, envisager un demi-bolus à 30–60 min du repas ; au-delà, envisager la correction proposée par le système. Individualiser selon tendance et insuline active.
- **Limites du réglage :** Ne pas appliquer automatiquement une dose complète tardive.
- **Précautions :** Ne pas administrer rétroactivement un bolus complet sans analyse.
- **Réévaluation :** Examiner fréquence des oublis, délai des bolus et hypoglycémies liées au cumul.

**Complément clinique 30/11/2026 :** Risque de cumul : IOB non déduite de la composante prandiale.

Source : OPT-12 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-13 — Corrections manuelles excessives

- **Causes possibles :** Corrections rapprochées, ratio insuffisant ou défaut de perfusion.
- **À vérifier :** Examiner fréquence, intervalle, IOB et injections externes.
- **Ajustements prioritaires :** Revoir sensibilité, durée et cible du calculateur si correction utilisateur excessive.
- **Limites du réglage :** Basal manuel et durée programmable : pas de levier direct de l’automatisation.
- **Précautions :** Éviter cumul et faux glucides.
- **Réévaluation :** Comparer fréquence des corrections, doses cumulées et hypoglycémies secondaires.

**Complément clinique 30/11/2026 :** Distinguer correction calculée excessive et corrections répétées par le patient ; analyser IOB et délai d’action avant changement des réglages.

Source : OPT-13 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-14 — Besoins rapidement évolutifs (maladie, corticoïdes, etc.)

- **Causes possibles :** Besoins transitoirement accrus ou rapidement décroissants.
- **À vérifier :** Vérifier cétones, perfusion et temporalité des besoins.
- **Ajustements prioritaires :** Envisager Boost si approprié, jamais pour traiter la cétose.
- **Limites du réglage :** Basal manuel et durée programmable : pas de levier direct de l’automatisation.
- **Précautions :** Plan de secours individualisé ; ne pas attendre une adaptation en cas de cétose.
- **Réévaluation :** Surveiller étroitement glucose, besoins et cétones si indiqué ; anticiper la baisse des besoins.

**Complément clinique 30/11/2026 :** Anticiper la diminution des besoins à la fin de la corticothérapie ; surveillance rapprochée et désintensification individualisée. Si hyperglycémie persistante, voir OPT-05.

Source : OPT-14 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-15 — Suspicion d'adaptation inadéquate

- **Causes possibles :** Historique insulinique ou besoins modifiés ; interruptions.
- **À vérifier :** Examiner DQT, changements de dispositif, bolus et temps en boucle.
- **Ajustements prioritaires :** Examiner évolution du modèle adaptatif et besoins réels.
- **Limites du réglage :** Basal manuel et durée programmable : pas de levier direct de l’automatisation.
- **Précautions :** Ne pas réinitialiser sans indication fabricant et plan sécurisé.
- **Réévaluation :** Comparer besoins, doses délivrées, temps en boucle et résultats glycémiques sans supposer un délai universel.

**Complément clinique 30/11/2026 :** Examiner cible, délivrance, poids et utilisation Boost/Ease-off.

Source : OPT-15 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-16 — Sorties fréquentes / mode dégradé

- **Causes possibles :** Perte de signal, alarmes, limites ou problème matériel.
- **À vérifier :** Identifier motif exact et durée ; vérifier matériel et basal de secours.
- **Ajustements prioritaires :** Suivre la procédure du manuel de la version et vérifier les réglages de secours.
- **Précautions :** Ne pas intensifier les réglages pour résoudre une perte de connectivité.
- **Réévaluation :** Comparer fréquence, durée et motifs des interruptions après résolution de la cause.

**Complément clinique 30/11/2026 :** Auto en attente ou sécurité : basal programmé de secours selon notice ; vérifier pompe, capteur, Bluetooth et smartphone.

Source : OPT-16 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

### CamAPS Liberty

#### OPT-01 — Hyperglycémie nocturne

- **Causes possibles :** Repas tardif, correction insuffisante ou délivrance limitée.
- **À vérifier :** Comparer coucher et nuit ; vérifier bolus, perfusion, temps en boucle et délivrance.
- **Ajustements prioritaires :** Revoir la cible nocturne si approprié.
- **Limites du réglage :** Ratio et durée programmable : pas de levier direct pour intensifier Liberty.
- **Précautions :** Ne pas intensifier en présence d’hypoglycémies concomitantes.
- **Réévaluation :** Comparer les nuits similaires : TIR, TBR, glucose au coucher et délivrance automatique.

**Complément clinique 30/11/2026 :** Examiner cible et interventions éventuelles, selon notice.

Source : OPT-01 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-02 — Hyperglycémie à jeun / phénomène de l'aube

- **Causes possibles :** Hausse tardive sans apport ou hyperglycémie déjà présente au coucher.
- **À vérifier :** Repérer le début de la hausse, les bolus actifs et la délivrance.
- **Ajustements prioritaires :** Revoir la cible nocturne si approprié.
- **Limites du réglage :** Ratio et durée programmable : pas de levier direct pour intensifier Liberty.
- **Précautions :** Évaluer aussi le risque hypoglycémique diurne.
- **Réévaluation :** Comparer l’heure de début et l’amplitude de la hausse avant le réveil, ainsi que les hypoglycémies.

**Complément clinique 30/11/2026 :** Examiner cible et délivrance nocturne.

Source : OPT-02 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-03 — Hyperglycémie postprandiale précoce

- **Causes possibles :** Excursion postprandiale ou bolus ponctuel inadapté ; absence de bolus habituelle en Liberty.
- **À vérifier :** Examiner repas, cible, délivrance automatique et éventuels bolus ponctuels.
- **Ajustements prioritaires :** Analyser repas, cible et délivrance ; discuter prébolus ponctuel ou retour hybride si excursions répétées.
- **Limites du réglage :** Ratio et durée programmable : pas de levier direct pour intensifier Liberty.
- **Précautions :** Éviter les corrections tardives empiriques.
- **Réévaluation :** Comparer les excursions précoces, les doses réellement délivrées et les hypoglycémies après des repas similaires.

**Complément clinique 30/11/2026 :** Absence de bolus non fautive ; discuter bolus facultatif anticipé ou retour hybride.

Source : OPT-03 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-04 — Hyperglycémie postprandiale tardive

- **Causes possibles :** Repas gras/protéiné, absorption retardée, sous-estimation ou défaut de perfusion.
- **À vérifier :** Examiner la courbe tardive et l’insuline déjà administrée.
- **Ajustements prioritaires :** Analyser repas et délivrance ; discuter retour hybride si excursions répétées.
- **Limites du réglage :** Ratio et durée programmable : pas de levier direct pour intensifier Liberty.
- **Précautions :** Éviter un supplément tardif empirique : risque de cumul.
- **Réévaluation :** Comparer la durée des excursions tardives et les hypoglycémies secondaires après des repas similaires.

**Complément clinique 30/11/2026 :** Repas à absorption lente facultatif selon guide français.

Source : OPT-04 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-05 — Hyperglycémie persistante

- **Causes possibles :** Défaut de perfusion, insuline altérée ou besoins accrus.
- **À vérifier :** Confirmer au lecteur, mesurer les cétones, vérifier la canule et la réponse aux corrections.
- **Ajustements prioritaires :** Traiter en priorité le défaut de perfusion suspecté : remplacer le dispositif et corriger par injection selon le protocole individuel.
- **Limites du réglage :** Ne pas attendre une adaptation algorithmique.
- **Précautions :** Tenir compte de l’insuline injectée, inconnue de la boucle ; gérer la reprise selon le protocole sans interrompre l’apport basal nécessaire. Évaluation urgente si cétose importante, vomissements ou altération clinique.
- **Réévaluation :** Contrôler rapidement glucose capillaire et cétonémie selon le protocole de secours ; escalade urgente si aggravation.

**Complément clinique 30/11/2026 :** Si défaut de perfusion, l’IOB affichée peut surestimer l’insuline effectivement absorbée. Après injection externe, envisager selon consensus 2–4 h hors automatisation avec apport basal fiable ; délai non universel, selon notice et protocole. Voir section 0.

Source : OPT-05 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-06 — Hypoglycémie nocturne

- **Causes possibles :** Bolus tardif, activité antérieure, alcool ou compression du capteur.
- **À vérifier :** Identifier si l’excès vient du bolus ou de la délivrance automatique.
- **Ajustements prioritaires :** Revoir la cible nocturne si excès automatisé.
- **Limites du réglage :** Ratio et durée programmable : pas de levier direct pour intensifier Liberty.
- **Précautions :** Priorité à la prévention des hypoglycémies.
- **Réévaluation :** Contrôler rapidement la fréquence, la profondeur et la durée des hypoglycémies nocturnes.

**Complément clinique 30/11/2026 :** Confirmer au lecteur si suspicion d’artefact ou discordance clinique ; distinguer bolus du dîner, correction tardive et délivrance automatique.

Source : OPT-06 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-07 — Hypoglycémie postprandiale

- **Causes possibles :** Excursion postprandiale ou bolus ponctuel inadapté ; absence de bolus habituelle en Liberty.
- **À vérifier :** Examiner repas, cible, délivrance automatique et éventuels bolus ponctuels.
- **Ajustements prioritaires :** Analyser délivrance et bolus ponctuels ; revoir la cible si excès automatisé démontré.
- **Limites du réglage :** Ratio et durée programmable : pas de levier direct pour intensifier Liberty.
- **Précautions :** Éviter les corrections tardives empiriques.
- **Réévaluation :** Contrôler le délai entre bolus et hypoglycémie, les resucrages et les excursions après repas similaires.

**Complément clinique 30/11/2026 :** Distinguer hypoglycémie précoce par bolus excessif et hypoglycémie après pic par cumul ; ne modifier le ratio que si excès prandial établi. Analyser éventuel bolus facultatif et délivrance automatique.

Source : OPT-07 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-08 — Hypoglycémie après correction

- **Causes possibles :** Correction excessive ou cumul avec insuline automatique ou injection externe.
- **À vérifier :** Identifier correction utilisateur ou automatique et IOB affichée.
- **Ajustements prioritaires :** Éviter les corrections tardives empiriques ; analyser les bolus utilisateur éventuels.
- **Limites du réglage :** Ratio et durée programmable : pas de levier direct pour intensifier Liberty.
- **Précautions :** Ne pas assimiler IOB et insuline réellement active après injection externe.
- **Réévaluation :** Examiner dose, IOB et délai correction-hypoglycémie ; réévaluer rapidement si récidive.

**Complément clinique 30/11/2026 :** Analyser interventions manuelles ; ne pas associer Boost et correction.

Source : OPT-08 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-09 — Activité physique

- **Causes possibles :** Effort avec baisse attendue du glucose et insuline prandiale active.
- **À vérifier :** Examiner type, horaire, durée et IOB avant effort.
- **Ajustements prioritaires :** Anticiper Ease-off si baisse attendue.
- **Limites du réglage :** Ratio et durée programmable : pas de levier direct pour intensifier Liberty.
- **Précautions :** Surveiller les hypoglycémies retardées ; ne pas relever systématiquement la cible si effort hyperglycémiant.
- **Réévaluation :** Comparer les profils pendant et après des efforts similaires, y compris les hypoglycémies retardées.

**Complément clinique 30/11/2026 :** Ease-off confirmé par guide français, 60–90 min avant effort avec baisse attendue.

Source : OPT-09 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-10 — Variabilité importante

- **Causes possibles :** Alternance hypo, resucrage, hyper et corrections ; repas irréguliers ou interruptions.
- **À vérifier :** Prioriser TBR puis identifier le mécanisme dominant.
- **Ajustements prioritaires :** Corriger le mécanisme dominant avant de modifier plusieurs paramètres.
- **Précautions :** Hypoglycémie simple : adapter resucrage au contexte ; si trouble de conscience, pas de prise orale, glucagon/urgence selon situation.
- **Réévaluation :** Comparer CV, TIR, TBR et fréquence du mécanisme dominant.

**Complément clinique 30/11/2026 :** Prioriser TBR, puis analyser resucrages, bolus, corrections répétées, interruptions et CV (repère adulte ≤36 %).

Source : OPT-10 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-13 — Corrections manuelles excessives

- **Causes possibles :** Corrections rapprochées, ratio insuffisant ou défaut de perfusion.
- **À vérifier :** Examiner fréquence, intervalle, IOB et injections externes.
- **Ajustements prioritaires :** Éviter les corrections tardives empiriques ; analyser les bolus utilisateur éventuels.
- **Limites du réglage :** Ratio et durée programmable : pas de levier direct pour intensifier Liberty.
- **Précautions :** Éviter cumul et faux glucides.
- **Réévaluation :** Comparer fréquence des corrections, doses cumulées et hypoglycémies secondaires.

**Complément clinique 30/11/2026 :** Distinguer correction calculée excessive et corrections répétées par le patient ; analyser IOB et délai d’action avant changement des réglages. Les ratios ne concernent que les bolus facultatifs ; ne pas associer Boost et correction manuelle.

Source : OPT-13 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-14 — Besoins rapidement évolutifs (maladie, corticoïdes, etc.)

- **Causes possibles :** Besoins transitoirement accrus ou rapidement décroissants.
- **À vérifier :** Vérifier cétones, perfusion et temporalité des besoins.
- **Ajustements prioritaires :** Envisager Boost si disponible, après vérification de la perfusion.
- **Limites du réglage :** Ratio et durée programmable : pas de levier direct pour intensifier Liberty.
- **Précautions :** Plan de secours individualisé ; ne pas attendre une adaptation en cas de cétose.
- **Réévaluation :** Surveiller étroitement glucose, besoins et cétones si indiqué ; anticiper la baisse des besoins.

**Complément clinique 30/11/2026 :** Anticiper la diminution des besoins à la fin de la corticothérapie ; surveillance rapprochée et désintensification individualisée. Si hyperglycémie persistante, voir OPT-05. Boost/Ease-off confirmés ; respecter précautions du guide.

Source : OPT-14 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-15 — Suspicion d'adaptation inadéquate

- **Causes possibles :** Historique insulinique ou besoins modifiés ; interruptions.
- **À vérifier :** Examiner DQT, changements de dispositif, bolus et temps en boucle.
- **Ajustements prioritaires :** Examiner évolution du modèle adaptatif et besoins réels.
- **Limites du réglage :** Ratio et durée programmable : pas de levier direct pour intensifier Liberty.
- **Précautions :** Ne pas réinitialiser sans indication fabricant et plan sécurisé.
- **Réévaluation :** Comparer besoins, doses délivrées, temps en boucle et résultats glycémiques sans supposer un délai universel.

**Complément clinique 30/11/2026 :** Examiner temps Liberty, excursions et interventions utilisateur.

Source : OPT-15 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-16 — Sorties fréquentes / mode dégradé

- **Causes possibles :** Perte de signal, alarmes, limites ou problème matériel.
- **À vérifier :** Identifier motif exact et durée ; vérifier matériel et basal de secours.
- **Ajustements prioritaires :** Suivre la procédure du manuel de la version et vérifier les réglages de secours.
- **Précautions :** Ne pas intensifier les réglages pour résoudre une perte de connectivité.
- **Réévaluation :** Comparer fréquence, durée et motifs des interruptions après résolution de la cause.

**Complément clinique 30/11/2026 :** Distinguer Liberty OFF (hybride si Auto ON) et Auto OFF (bolus habituels). Délais spécifiques Liberty non établis.

Source : OPT-16 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

#### OPT-17 — CamAPS Liberty : optimisation et choix du mode

- **Causes possibles :** Charge du comptage ou excursions répétées malgré le mode automatisé.
- **À vérifier :** Vérifier mode réel, temps Auto/Liberty, TIR/TBR, bolus et charge thérapeutique.
- **Ajustements prioritaires :** Discuter maintien Liberty ou retour hybride selon résultats réels et charge thérapeutique ; prébolus ponctuel si approprié.
- **Limites du réglage :** Ratio et durée programmable : pas de levier direct pour intensifier Liberty.
- **Précautions :** Si Auto mode OFF, reprendre les bolus habituels ; non recommandé avant 13 ans ou pendant la grossesse selon notice.
- **Réévaluation :** Comparer TIR, TBR, excursions et charge thérapeutique dans le mode choisi.

**Complément clinique 30/11/2026 :** Comparer TIR/TBR et charge thérapeutique en conditions réelles ; aucun seuil de retour hybride validé.

Source : OPT-17 · 05_OPTIMISATION_CLINIQUE.md ; référentiel technique du système. Synthèse clinique provisoire. Révision rédactionnelle V9 : validation bibliographique individuelle non exhaustive.

## 6. Complément V10 — Control-IQ et corrections
Le basal horaire programmé est un levier direct en 7.7, distinct du plafond automatique. Examiner le basal du segment concerné en cas de dérive reproductible à distance des repas ; examiner la sensibilité en cas de corrections insuffisantes ou excessives ; examiner ratio et délai en cas de pic prandial. Éliminer défaut de perfusion, IOB et activité avant modification. Réévaluer TIR/TBR et délivrance sur journées comparables. L’étude observationnelle de 20 764 utilisateurs associe des réglages plus agressifs à un meilleur TIR ; elle ne démontre pas de causalité ([publication](https://pmc.ncbi.nlm.nih.gov/articles/PMC10698772/), référence reprise de l’audit).
SmartGuard : correction à la demande possible mais pas de dose libre en boucle ; ne pas contourner une proposition nulle par faux glucides. CamAPS FX : correction sans glucides possible, dose libre non confirmée pour YpsoPump. Liberty : guide fabricant rapporté déconseillant Boost et correction simultanés. Voir 08_BOLUS_ET_CORRECTIONS.md. Control-IQ+ non confirmé disponible en France ; ne pas proposer ses fonctions comme disponibles sur 7.7.
