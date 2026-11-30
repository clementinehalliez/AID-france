# Veille et mises à jour AID
Version 0.4 — 27/11/2026 — registre initial partiel.
Périmètre : Omnipod 5, éditions françaises S1 et S2 définies dans 01_SMARTADJUST.md ; version logicielle exacte non établie.

| Date | Système | Ancienne information | Nouvelle information | Justification et sources | Fichiers concernés |
|---|---|---|---|---|---|
| 27/11/2026 | SmartAdjust | Absence de réglage direct par durée d’action | Absence d’effet direct ; influence indirecte potentielle via IQT | [FABRICANT] Guide français récent pp. 271, 375, 379 (PDF 280, 384, 388) ; guide août 2024 p. 229 (PDF 238). [DEDUCTION] Effet individuel conditionnel, non quantifié. | 01_SMARTADJUST.md v1.1 ; à reporter dans 00_REFERENTIEL_COMPARATIF_AID.md et 05_OPTIMISATION_CLINIQUE.md lors de leur création |

| 27/11/2026 | SmartGuard | Aucun référentiel individuel | Création v1.0 provisoire ; distinction AIT/corrections, basal manuel et limites internes, apprentissage historique | SG1–SG9, voir registre dans 02_SMARTGUARD.md | 02_SMARTGUARD.md ; futur comparatif et optimisation |

Statut : référentiels partiels, vérification ciblée ; registre non exhaustif.

| 27/11/2026 | Control-IQ | Aucun référentiel individuel | Création v1.0 provisoire pour 7.7 ; identification du manuel 7.8.1 et arrêté français du 28/09/2026 | CIQ1–CIQ4, voir 03_CONTROL_IQ.md | 03_CONTROL_IQ.md ; futur comparatif et optimisation |

| 27/11/2026 | CamAPS FX | Aucun référentiel individuel | Création v1.0 provisoire, manuel RevAU 06/07/2026 ; durée interne adaptative, cible, modes et repas ; Liberty non validé pour disponibilité française | C1–C5, voir 04_CAMAPS_FX.md | 04_CAMAPS_FX.md |

## Version 0.5 — 27/11/2026
Création de `00_REFERENTIEL_COMPARATIF_AID.md` v1.0 provisoire : synthèse des quatre fiches, contrôles textuels ciblés des sources primaires et du consensus EASD/ISPAD ; distinction des plafonds matériels et algorithmiques CamAPS. Pas de nouvel audit exhaustif ni de nouvelle recherche web. Optimisation clinique détaillée à construire.

## Version 0.6 — 27/11/2026
Création de `05_OPTIMISATION_CLINIQUE.md` v1.0 provisoire : 16 situations, sécurité, matrice des leviers, réévaluation. Lecture ciblée des consensus Phillip 2023, Moser 2025, SFD 2024 et référentiels 00–04 ; pas de nouvel audit intégral des manuels ni de recherche web nouvelle. Les propositions cliniques conditionnelles sont distinguées des recommandations publiées. Les protocoles de cétose, grossesse, pédiatrie et périopératoire restent à développer.

## Version 0.7 — 27/11/2026
SmartGuard / MiniMed 780G : ajout du **Safe Meal Bolus** (réduction prédictive des bolus repas, horizon de 4 h décrit par Medtronic), distinction entre limitation d’une dose calculée et hypothétique comparaison des ratios horaires. **Ancienne information :** ajustement de sécurité des bolus mentionné sans nom ni implication détaillée. **Nouvelle information :** mécanisme, implications cliniques et incertitude sur une éventuelle comparaison des ratios. Sources : manuel Simplera Sync pp.196–201 et [FAQ fabricant](https://www.medtronic-diabetes.com/en-IE/help-center/faqs/my-bolus-amount-seems-lower-i-was-expecting-when-using-smartguardtm-feature) ; résumé ADA 2025 mentionné comme donnée secondaire à revérifier. Fichiers effectivement modifiés : `REFERENTIEL_AID_FRANCE.md`, `05_OPTIMISATION_CLINIQUE.md`, `06_VEILLE_ET_MISES_A_JOUR.md`.


## Version 0.8 — 27/11/2026 — CamAPS Liberty
**Ancienne information :** Liberty mentionné dans RevAU mais exclu du comparatif et de l'optimisation, disponibilité française non validée.

**Nouvelle information :** description technique distincte et complément d'optimisation clinique. Manuel français RevAU pp. 68–69 relu directement : boucle complète sans bolus repas nécessaires en Auto mode, absence d'effet si Auto mode OFF, activation et indicateurs violets, restrictions avant 13 ans et grossesse, disponibilité dépendante du pays et de la pompe. Réglages communs et stratégies cliniques distingués des mécanismes spécifiques non publiés.

**Sources :** C1 RevAU 06/07/2026 pp. 68–69 ; documentation dédiée identifiée dans référentiel partie 5 § 13 (non relue intégralement ici : accès web CamDiab limité au JavaScript, page mylife non récupérée). Données observationnelles 2026 rapportées lors de la fiche 06, communication originale non vérifiée. Statut français commercial/réglementaire et remboursement non confirmés ; ne pas déduire du lancement européen.

**Fichiers révisés dans les copies livrées :** REFERENTIEL_AID_FRANCE.md (complément comparatif et partie 5 § 13), 05_OPTIMISATION_CLINIQUE.md (OPT-17), 06_VEILLE_ET_MISES_A_JOUR.md (présente entrée). Autres systèmes conservés sans nouvel audit. Remplacement des pièces jointes du projet à effectuer si non disponible automatiquement.


## V9 — contre-audit et reformulation
- Omnipod 5 : divergence documentaire sur le pas de « Corriger si supérieur à » ; interface française à confirmer.
- Incréments variables 780G et pas basal Control-IQ intégrés aux fiches et au comparatif.
- CamAPS : pas français de cible non confirmé ; autres pas manquants explicités.
- Liberty : chiffres de congrès retirés de la fiche rapide, conservés comme non vérifiés dans le référentiel.
- 79 synthèses révisées ; validation bibliographique individuelle non exhaustive.


## Version 0.9 — 29/11/2026 — synchronisation documentaire

- Omnipod 5 : ancien pas du seuil 0,01 g/L dans S1 p.460 ; nouveau pas pratique 0,10 g/L pour la cible et « Corriger si supérieur à », confirmé par la clinicienne le 29/11/2026. Version logicielle non précisée ; ne pas généraliser à toutes les versions. Divergence fabricant conservée. Aucun effet direct du seuil sur SmartAdjust.
- Comparatif : ajout des incréments principaux repris du contre-audit V9 ; CamAPS pas français non confirmé, autres pas inconnus signalés. Control-IQ §33.3 p.346 : pas basal et durée ajoutés au tableau.
- Safe Meal Bolus : contenu déjà présent dans le référentiel du 27/11, conservé ; pas de nouvelle validation de la formule propriétaire.
- Liberty : retrait des chiffres observationnels non vérifiés de la synthèse technique ; statut français non confirmé.
- Optimisation : ajout des 79 synthèses du document de travail V9 en annexe, maintien du socle transversal et de ses précautions. Validation bibliographique individuelle non exhaustive.
- Fichiers livrés : les trois Markdown sources. Les pièces jointes du projet et l’application V9 ne sont pas remplacées automatiquement.

## Version 1.0 — 29/11/2026 — complément bolus, grossesse et Tandem
- Ancien périmètre : CIQ 7.7 seul détaillé. Nouveau : distinguer 7.8.1 (LPPR déjà mentionnée dans CIQ3, fonctions mobiles rapportées) et IQ+ (dossiers HAS 8256/8257, disponibilité non confirmée). Sources et réserves dans la partie 4 du référentiel.
- Bolus : création de 08_BOLUS_ET_CORRECTIONS.md ; distinguer correction à la demande et dose libre, maintenir les incertitudes CamAPS/YpsoPump.
- Control-IQ : expliciter basal de référence et plafond automatique distinct ; complément optimisation.
- Grossesse : synchronisation du statut IQ+ ; ne pas extrapoler les indications.
- Sources externes reprises des audits conversationnels, non revérifiées en ligne lors de cette synchronisation. Les quatre sources originales sont conservées ; V10 non compilée.


## Version 1.1 — 29/11/2026 — synchronisation collection 01–13

| Ancienne information | Nouvelle information | Source / statut | Fichiers et fiches |
|---|---|---|---|
| Poids grossesse sans fréquence | CamAPS 4 semaines guides, 2–4 semaines selon formation ; CIQ réévaluation 1–2 semaines proposée, non fabricant | Guides mylife et PMC12075183 ; fréquence CIQ proposition clinique | 07 ; 08–09 |
| Post-partum poids/DQT succinct | Actualiser poids CamAPS et poids/DQT CIQ dès que possible ; profil distinct ; pas de formule DQT universelle | mylife UK p.37, PMC12075183 | 07 ; 09 |
| Injection externe sans délai | Consensus 2–4 h hors AID avec relais basal fiable ; délais fabricants non vérifiés | Phillip tableau 12, PDF relu | 05,08 ; 11 à actualiser |
| Cétones sans seuils | Repères 0,6/1,5/3 ; protocole local et symptômes prioritaires | NHS et protocoles britanniques ; pas de protocole français universel validé | 05 ; 11 |
| Activité générale | Repères glucose/glucides et surveillance conditionnels | Moser tableaux 2–3, PDF relu | 05 ; 10 |
| SmartBolus résumé | IOB repas/correction, tendance, seuil et correction inverse détaillés | Notice française pp.276–277,287–288 relue | 08 ; 01,05 |
| Bolus tardifs et repas complexes | Renvois et synthèse par dispositif | Consensus P, référentiel ; autres notices non réauditées | 08,05 ; 13 |
| Paramètres initiaux dispersés | Tableau poids/DQT/basal/DIA | Synthèse interne, pas de validation nouvelle des mécanismes | Référentiel ; 01–05 |

### Correspondance collection visuelle / documents
| Fiche | Sections |
|---|---|
| 01 SmartAdjust | Référentiel partie 2, 08 §2 |
| 02 SmartGuard | Partie 3, 08 §3 |
| 03 Control-IQ | Partie 4, 08 §4 |
| 04 CamAPS FX | Partie 5, 08 §5 |
| 05 Comparatif | Partie 1 et complément transversal |
| 06 Liberty | Partie 5 §13, OPT-17, 08 §6 |
| 07 Grossesse choix | 07 indications/essais |
| 08 Grossesse optimisation | 07 réglages |
| 09 Péri-partum | 07 accouchement/post-partum |
| 10 Activité | OPT-09 |
| 11 Hyperglycémie | OPT-05, sécurité |
| 12 Profils | OPT-01–17 |
| 13 Repas | OPT-03/04/12, 08 |

Restent ouverts : délais fabricants après injection externe ; DQT CamAPS en cours d’usage ; fréquence optimale CIQ ; statut français Liberty/IQ+ ; dose libre CamAPS ; support CamAPS prébolus spécifique ; mécanismes propriétaires. Les fiches 08–09 doivent distinguer fréquence proposée et documentée ; fiche 11 à compléter avec recommandation de consensus, sans délai universel. Fiches et application non modifiées lors de cette synchronisation. Les 79 synthèses V9 sont conservées sans audit individuel. Copies à remplacer manuellement dans le projet.


## Version 1.2 — 30/11/2026 — révision documentaire ciblée

- OP5 : confirmation clinique renouvelée du pas 0,10 g/L ; divergence notice préservée dans référentiel.
- CamAPS : avertissements Boost/Ease-off vérifiés sur manuel RevAU pp.44–50 ; guide Liberty français vérifié : bolus facultatifs et non-association Boost/correction. Voir référentiel et 08.
- Grossesse : résultats CIRCUIT péripartum (PMID 42201836) et AiDAPT extension (PMC7617783) contrôlés ; voir 07.
- LPPR CamAPS : arrêté 06/08/2026 contrôlé ; JO 27/11 identifié, texte intégral et date d’effet à vérifier. Les autres évolutions réglementaires rapportées précédemment restent en attente de vérification intégrale.
- OPT : 79 annexes comparées aux champs JSON V12 ; 0 écarts de contenu/titre détectés avant révision. Compléments rédactionnels et cliniques ajoutés, validation médicale requise. JSON de travail séparé, non intégré à l’application.
- SVG/PNG : journal antérieur inspecté ; nouvelle synchronisation visuelle non réalisée dans cette révision.
