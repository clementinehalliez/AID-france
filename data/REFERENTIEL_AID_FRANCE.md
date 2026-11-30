# Référentiel AID France — compilation des cinq référentiels

Compilation du 27 novembre 2026, révision ciblée du 29 novembre 2026 (v1.4 provisoire). Les versions et statuts de validation propres à chaque document sont conservés. Les références abrégées sont locales à chaque partie. Les noms des cinq fichiers d’origine cités dans le texte renvoient désormais aux parties correspondantes de cette compilation. Les manuels et publications originaux restent prioritaires. Cette fusion ne constitue pas un nouvel audit scientifique.

## Sommaire

- Partie 1 : Comparatif transversal (`00_REFERENTIEL_COMPARATIF_AID.md`)
- Partie 2 : Omnipod 5 — SmartAdjust (`01_SMARTADJUST.md`)
- Partie 3 : MiniMed 780G — SmartGuard (`02_SMARTGUARD.md`)
- Partie 4 : Tandem — Control-IQ (`03_CONTROL_IQ.md`)
- Partie 5 : mylife YpsoPump — CamAPS FX (`04_CAMAPS_FX.md`)

---

## Partie 1 — Comparatif transversal

Source de cette partie : `00_REFERENTIEL_COMPARATIF_AID.md`.

# Référentiel comparatif AID — France
Version 1.0 provisoire — 27/11/2026. Point d'entrée des quatre fiches individuelles. Périmètre : Omnipod 5, MiniMed 780G, Control-IQ 7.7, CamAPS FX hybride RevAU. Ne pas extrapoler à Control-IQ+ ou DBLG1. CamAPS Liberty est traité séparément au § 13 de la partie 5 et dans le complément comparatif ci-dessous ; les tableaux historiques CamAPS FX concernent le mode hybride. Unités : g/L, U, U/h, g/U.

## 1. Matrice des paramètres
Direct = intervient dans la délivrance automatique ; Bolus = calculateur ; Indirect = effet potentiel via les doses effectivement délivrées, non quantifié ; ND = non établi. Absence d'effet direct ne signifie pas absence d'effet clinique.

| Paramètre | SmartAdjust | SmartGuard | Control-IQ 7.7 | CamAPS FX |
|---|---|---|---|---|
| Basal programmé | Initialisation ; manuel/secours | Manuel ; pas de réglage direct | Direct : référence de modulation | Manuel/secours |
| Basal maximal programmé | Pas de réglage direct | Pas de réglage direct | Peut être dépassé par Control-IQ | Rôle du plafond matériel à vérifier ; plafond algorithmique individualisé |
| Ratio glucides | Bolus | Bolus repas | Bolus | Bolus |
| Sensibilité programmée | Bolus | Non utilisée en SmartGuard | Direct + bolus | Bolus |
| Durée d'action programmable | Bolus ; indirect possible | Direct sur corrections ; effet propre sur Auto basal ND | 5 h imposées en boucle | Bolus ; modèle interne adaptatif distinct |
| Cible algorithmique | Direct | Direct Auto basal | Fixe selon mode | Direct |
| Cible calculateur | Liée à cible ; seuil de correction distinct | Cible propre SmartGuard | 1,10 fixe en boucle | Indépendante |
| Poids | Rôle non établi ici | Rôle non établi | Saisie obligatoire | Entrée du modèle |
| DQT | Adaptation | Adaptation | Limites de délivrance | Initialisation et adaptation |

Sources : O1 pp. 271, 375, 378–379 ; M1 pp. 186, 258–261 ; T1 ch. 28–29 et pp. 284, 294–303 ; C1 pp. 28, 61–67, 73–74 ; publications O2, T2, E1. Les effets indirects sont conditionnels, non des leviers directs validés.

## 2. Cibles et modes
| Paramètre | SmartAdjust | SmartGuard | Control-IQ 7.7 | CamAPS FX |
|---|---|---|---|---|
| Cible habituelle | 1,10–1,50 | 1,00 / 1,10 / 1,20 | Plage 1,125–1,60 | 0,80–1,98 ; défaut 1,04 |
| Programmation horaire | Oui | Non documentée | Non pour seuils algorithmiques | Oui |
| Cible autocorrection distincte | Sans objet | 1,20 | 1,10 | Sans objet |
| Activité | 1,50 ; délivrance réduite | 1,50 ; autocorrections désactivées | 1,40–1,60 ; autocorrections possibles | Ease-off et/ou cible personnalisée |
| Sommeil dédié | Non | Non | 1,125–1,20 ; pas d'autocorrection | Non |

Control-IQ : seuils de modulation sur glucose prédit, pas une cible unique. CamAPS : fabricant déconseille cible <0,90 hors grossesse. Sources O1 ch. 22 ; M1 ch. SmartGuard ; T1 pp. 298–299 ; C1 pp. 61–62 ; E1 sections propres à chaque système.

### Complément — incréments principaux (29/11/2026)

| Paramètre | Omnipod 5 | MiniMed 780G | Control-IQ | CamAPS FX |
|---|---|---|---|---|
| Cible algorithmique | 0,10 g/L | 0,10 g/L | Fixe | Pas français non confirmé |
| Seuil de correction | 0,10 g/L (interface confirmée) | Non réglable en boucle | Non réglable en boucle | Pas de seuil indépendant |
| Ratio I/G | 0,1 g/U | 0,1 ou 1 g/U | 0,1 sous 10 ; reste ND | ND |
| Sensibilité | 0,01 g/L/U | 0,01 g/L/U | 0,01 g/L/U | ND |
| Durée d’action | 30 min | 15 min | 1 min hors boucle | ND |
| Basal | 0,05 U/h | 0,025 / 0,05 / 0,10 U/h | 0,001 U/h dès 0,1 | Selon pompe |

ND : non documenté dans les sources consultées.


Correction du 29/11/2026 : pas de 0,10 g/L confirmé par observation clinique pour les deux réglages Omnipod 5. Version logicielle non précisée. La divergence avec le guide technique reste à tracer dans le journal de veille. Autres valeurs reprises de V9 sans nouvel audit.

## 3. Insuline active et corrections
| Caractéristique | SmartAdjust | SmartGuard | Control-IQ 7.7 | CamAPS FX |
|---|---|---|---|---|
| Durée programmable | 2–6 h | 2–8 h | 2–8 h hors boucle | 2–8 h |
| IOB affichée : bolus | Oui | Oui | Oui | Oui |
| IOB affichée : basal automatisé | Composante basale calculée | Non | Écarts au basal programmé | Non |
| Autocorrections distinctes | Non : modulation automatisée | Jusqu'à toutes les 5 min | Jusqu'à une/h ; 60 % de correction calculée, plafond 6 U | Non : modulation automatisée |
| Raccourcir durée programmable : effet direct sur corrections automatiques | Non | Oui, potentiel | Impossible en boucle | Non |

L'IOB affichée n'est pas une mesure pharmacologique interchangeable entre systèmes. Une injection externe peut ne pas être connue du système. Sources O1 pp. 276–277, 375 ; O2 tableau 2 ; M1 section Durée d'insuline active et SmartGuard ; T1 pp. 294–303 ; T2 tableau 2 ; E1 p. 261.

## 4. Architecture et adaptation
| Caractéristique | SmartAdjust | SmartGuard | Control-IQ 7.7 | CamAPS FX |
|---|---|---|---|---|
| Localisation | Pod | Pompe | Pompe | Smartphone |
| Horizon prédictif | 60 min | ND | 30 min | ND pour version actuelle |
| Fréquence d'ajustement | 5 min | 5 min | 5 min | ND pour version actuelle |
| Initialisation | Basal programmé | Historique réel ; période initiale | Poids et DQT saisis ; profil | Poids et DQT initiale |
| Adaptation | DQT réelle, changement de Pod | Historique des doses | DQT réelle pour limites | Modèle individualisé, données glucose, doses et repas |

Ne pas assimiler adaptation des limites, apprentissage du modèle et basal adaptatif. Fenêtres et formules propriétaires non établies exclues. Sources O1 pp. 372–379 ; M1 ch. SmartGuard ; T1 ch. 29 ; C1 pp. 73–74.

## 5. Orientation clinique (synthèse, non prescription)
| Situation | SmartAdjust | SmartGuard | Control-IQ | CamAPS FX |
|---|---|---|---|---|
| Hyperglycémie nocturne | Cible, historique DQT, plafond | Cible, AIT si corrections insuffisantes | Basal, facteur, Sommeil | Cible personnalisée |
| Hyperglycémie précoce après repas | Ratio, timing | Ratio, timing | Ratio, timing | Ratio, timing |
| Hypoglycémie après correction | Sensibilité, IOB bolus | AIT, corrections | Facteur correction | Sensibilité, durée programmable |
| Effort avec baisse attendue | Activité | Objectif temporaire | Exercice | Ease-off/cible |

Avant tout réglage : vérifier signal capteur, perfusion, bolus, glucides, activité, temps en mode automatique et limites atteintes. Hyperglycémie persistante : rechercher défaut d'administration et cétose, appliquer protocole de sécurité individuel. Les leviers ne sont pas des prescriptions systématiques. E1 (activité) et fiches individuelles (autres situations).

## 6. Sources et navigation
- O1 : Guide technique français Omnipod 5, fichier projet `Omnipod-5_Guide-technique-de-l’utilisateur_FR_Francais.pdf` ; édition août 2024 en corroboration. [Fabricant](https://www.omnipod.com/fr-fr). Fiche `01_SMARTADJUST.md`.
- O2 : Berget et al. Clinical Diabetes 2022, [DOI](https://doi.org/10.2337/cd21-0083), tableau 2.
- M1 : MiniMed 780G Simplera Sync, fichier `befr_idp_780g_2.0_simplera_sync_mg.pdf` ; guide Guardian 4 du projet en complément. [Manuel](https://resources.cloud.medtronic-diabetes.com/sites/prd/files/documents/2024-10/befr_idp_780g_2.0_simplera_sync_mg.pdf). Fiche `02_SMARTGUARD.md`.
- T1 : Tandem Control-IQ 7.7 AW1011436, fichier `user-guide-tslimx2-control-iq-7-7-mgdl-fr-fr-aw1011436.pdf`. Fiche `03_CONTROL_IQ.md`.
- T2 : Chico et al., Diabetes Ther 2024, [article](https://pmc.ncbi.nlm.nih.gov/articles/PMC10786785/), tableaux 1–3.
- C1 : CamAPS FX, RevAU, [manuel français](https://s3-eu-west-1.amazonaws.com/camdiab.user.manual/user_manual_fx_mgdl_fr_commercial.pdf), fichier projet `user_manual_fx_mgdl_fr_commercial.pdf`. Fiche `04_CAMAPS_FX.md`.
- E1 : Moser et al., EASD/ISPAD, Diabetologia 2025, [DOI](https://doi.org/10.1007/s00125-024-06308-z), sections spécifiques aux systèmes.

## 7. Statut de validation
Synthèse des quatre fiches relues, avec contrôles textuels ciblés des manuels et du consensus E1. Pas de nouvel audit exhaustif de chaque cellule ni de recherche web nouvelle dans cette étape. Les références paginées héritées des fiches restent à vérifier au besoin. Les versions plus récentes, les compatibilités et le remboursement français ne sont pas validés par ce document. Le plafond matériel CamAPS n'est pas assimilé à un plafond algorithmique. Les informations contradictoires ou non établies ne doivent pas servir de base à un ajustement. En cas de divergence, revenir au manuel applicable au patient.

---

### Complément comparatif — CamAPS Liberty (27/11/2026)

| Caractéristique | CamAPS hybride | CamAPS Liberty |
|---|---|---|
| Annonce des glucides et bolus repas | Requis en routine | Non requis en Auto mode actif |
| Cible personnalisée et horaire | Levier direct | Levier direct hérité de CamAPS FX |
| Boost / Ease-off | Disponibles | Confirmés par le guide français ; vérifier version utilisée |
| Ratio, sensibilité, durée programmable | Calculateur | Calculateur si bolus utilisateur ; pas de levier direct |
| Basal programmé | Manuel/secours | Manuel/secours |
| Auto mode désactivé | Bolus repas nécessaires | Bolus repas nécessaires ; Liberty sans effet |

Source primaire : manuel C1 pp. 68–69 ; pour les réglages communs, partie 5 §§ 4–7. Ne pas extrapoler les stratégies de bolus oublié des systèmes hybrides à Liberty. Guide de bon usage disponible sur le site français du fabricant ; disponibilité individuelle et remboursement spécifique à confirmer.

---

## Partie 2 — Omnipod 5 — SmartAdjust

Source de cette partie : `01_SMARTADJUST.md`.

# Référentiel technique — Omnipod 5 / SmartAdjust
Version 1.1 — 27 novembre 2026. France. Unités : g/L, U, U/h, g.

## Sources et périmètre
- S1 : Insulet, Guide technique français, fichier `Omnipod-5_Guide-technique-de-l’utilisateur_FR_Francais.pdf`, pagination imprimée du fichier du projet. [Guide officiel en ligne](https://www.omnipod.com/sites/default/files/Omnipod-5_Guide-technique-de-l%E2%80%99utilisateur_FR_Francais.pdf). La pagination en ligne peut différer.
- S2 : Insulet, Guide technique français 08-2024, fichier du projet, notamment pp. 268–277.
- S3 : [Berget et al., Clinical Diabetes 2022;40:168–184](https://doi.org/10.2337/cd21-0083), notamment pp. 170–173 et tableau 2. Contexte américain historique : utiliser pour les principes techniques concordants, pas pour les indications françaises.
- S4 : [Moser et al., Diabetologia 2025;68:255–280](https://doi.org/10.1007/s00125-024-06308-z), pp. 257–260 : recommandations EASD/ISPAD relatives à l’activité physique.
- S5 : [Insulet France, caractéristiques des dispositifs](https://www.omnipod.com/fr-fr), consulté le 27/11/2026.
- S6 : [FAQ Insulet SmartAdjust francophone suisse](https://www.omnipod.com/fr-ch/hcp/produits/omnipod-5/faq/technologie-smartadjust), corroboration technique uniquement, non réglementaire française.

V1 = manuel officiel ; V2 = documentation fabricant ; V3 = publication scientifique ; V4 = recommandation de société savante. Les pages sont celles imprimées, non les indices PDF. Les données non établies sont exclues des recommandations.

## 1. Identification
Le système comprend un Pod sans tubulure, un contrôleur et un capteur compatible. Réservoir : 200 U. Capteurs listés par Insulet France : Dexcom G6, G7, FreeStyle Libre 2 Plus. Vérifier la référence du Pod compatible avec le capteur. Ne pas déduire le remboursement de la compatibilité technique. [V2, S5 ; V1, S1 chap. 22]

## 2. Architecture algorithmique
SmartAdjust réside dans le Pod et ajuste l'insuline toutes les 5 minutes à partir du glucose actuel, de sa tendance et de la prédiction à 60 minutes. Le débit basal adaptatif sert de référence. L'éloignement du contrôleur ne suffit pas à interrompre l'automatisation si la communication Pod-capteur persiste. [V1, S1 pp. 372–375 ; S2 pp. 268–270 ; V3, S3 p. 169–170]

## 3. Initialisation et adaptation
- Premier Pod, ou intervalle sans Pod d'au moins 30 jours : estimation de l'insuline quotidienne totale (IQT) à partir du programme basal actif ; limite de délivrance initiale conservatrice.
- Au changement de Pod, si au moins 48 h d'historique ont été recueillies, utilisation de l'historique réel à la place de l'estimation initiale.
- Actualisation du débit basal adaptatif lors des changements de Pod à partir des besoins des dernières semaines. L'IQT inclut l'insuline délivrée en modes manuel et automatisé, y compris les bolus.
- Le débit basal programmé n'est pas un levier direct de l'automatisation établie, mais reste important pour le mode manuel et le mode limité.
- Afficher l'IQT : Menu > Détails de l’Historique > Insuline totale.
[V1, S1 pp. 378–379 ; S2 pp. 272–273 ; V3, S3 p. 170]

## 4. Administration et limites
L'administration automatisée augmente, diminue ou s'interrompt selon les besoins estimés. Les microbolus correspondent à l'ensemble de la délivrance automatisée, et non à des bolus correctifs distincts du basal automatisé. La limite maximale algorithmique est individualisée à partir de l'IQT récente, évolue au changement de Pod et n'est pas directement réglable. Augmenter le basal maximal programmé ne relève pas ce plafond. Barre orange : maximum atteint ; rouge : suspension. [V1, S1 pp. 373–375, 382–383 ; S2 pp. 269–271, 276]

## 5. Insuline active (InA / IOB)
Le système tient compte de l'insuline résiduelle des bolus et calcule continuellement une InA liée à la délivrance basale. SmartBolus peut soustraire l'InA du bolus proposé lorsque le glucose actuel est connu. La durée d'action paramétrée sert à estimer l'InA des bolus précédents dans SmartBolus ; elle ne règle pas le modèle d'action de SmartAdjust. Une injection externe n'est pas connue de l'algorithme : risque de cumul. [V1, S1 pp. 276–277, 375 ; V3, S3 p. 174 et tableau 2]

### 5.1. Durée d’action programmable et basal adaptatif

- **[FABRICANT] Effet direct : absent.** La durée programmable sert à calculer l’InA des bolus précédents dans SmartBolus ; SmartAdjust ne l’utilise pas comme réglage de l’administration basale automatisée. S1 p. 271 (PDF 280) ; S2 p. 229 (PDF 238).
- **[FABRICANT] Voie indirecte : possible.** Insulet indique explicitement que la durée d’action, parmi les réglages SmartBolus, peut modifier l’IQT administrée (S1 p. 375, PDF 384). L’IQT comprend toute l’insuline délivrée et le basal adaptatif est actualisé au changement de Pod (S1 p. 379, PDF 388).
- **[DEDUCTION]** Raccourcir la durée peut diminuer l’InA résiduelle estimée des bolus et augmenter certaines propositions de correction. Si les doses effectivement délivrées augmentent et que la modulation automatique ne compense pas cette augmentation, l’IQT peut augmenter et le basal adaptatif évoluer ultérieurement. L’effet inverse est également possible lors d’un allongement, sans garantie de direction ni d’amplitude sur l’IQT finale.
- Délai : effet sur les prochains calculs SmartBolus après enregistrement ; effet adaptatif éventuel lors des changements de Pod. Aucun délai de stabilisation ni effet quantitatif propre à ce réglage n’est établi ici.
- **[DEDUCTION] Implication clinique :** ne pas raccourcir la durée d’action dans le seul but d’intensifier le basal automatisé nocturne. Examiner les corrections proposées, l’InA, les bolus antérieurs et le risque de cumul/hypoglycémie avant tout ajustement.
- **[NON DOCUMENTE]** Amplitude et sens de l’effet adaptatif d’une modification isolée de la durée d’action chez un patient donné.

## 6. Paramètres
Valeurs du guide S1 pp. 459–460, sauf pas du seuil de correction : observation pratique du 29/11/2026 (version logicielle non précisée), divergence avec le manuel conservée dans le journal ; influence : pp. 267–277, 375, 379, 383. Concordance générale S2 pp. 270–271 et S3 tableau 2.

| Paramètre | Valeurs | SmartAdjust en mode automatisé établi | SmartBolus / manuel |
|---|---|---|---|
| Glucose cible | 1,10–1,50 g/L, pas 0,10 ; 8 segments | Directe | Cible des corrections |
| Corriger si supérieur à | De la cible à 2,00 g/L, pas 0,10 g/L confirmé sur interface par la clinicienne le 29/11/2026 ; 8 segments | Pas de réglage direct | Seuil de correction |
| Ratio I/G | 1–150 g/U, pas 0,1 ; 8 segments | Indirecte via doses administrées | Bolus repas |
| Facteur de correction | 0,01–4,00 g/L/U, pas 0,01 ; 8 segments | Pas de réglage direct | Bolus correction |
| Durée d'action | 2–6 h, pas 30 min | Aucun effet direct ; effet indirect potentiel via IQT (voir § 5.1) | InA des bolus |
| Correction inverse | Activée/désactivée | Pas de réglage direct | Réduction du bolus repas si glucose sous la cible |
| Glucose minimum pour calculs | 0,50–0,70 g/L, pas 0,01 | Pas de réglage direct | Désactivation du calculateur sous le seuil |
| Basal programmé | 0 au basal maximum, pas 0,05 U/h ; 24 segments, 12 programmes | Initialisation ; mode limité | Délivrance manuelle |
| Basal maximum | 0,05–30 U/h, pas 0,05 | Aucun effet sur plafond automatisé | Limite basal manuel/temporaire |
| Bolus maximum | Jusqu'à 30 U | Ne règle pas le plafond automatisé | Limite d'un bolus utilisateur |
| Plage d'objectifs glycémiques | 0,70–2,00 g/L pour les limites | Aucun | Affichage/historique |

Une modification des réglages de bolus peut modifier l'IQT réellement délivrée et ainsi influencer indirectement l'adaptation ultérieure ; le sens et l'ampleur de cet effet ne sont pas quantifiables individuellement à partir des sources.

## 7. Bolus
- Bolus utilisateur : dose saisie ou calculée ; SmartBolus utilise ratio, sensibilité, seuil, cible, InA et, si disponibles et utilisés, valeur et tendance du capteur.
- Un bolus de correction peut être demandé hors repas via SmartBolus, sans saisir de glucides fictifs.
- Un bolus repas reste nécessaire. Ne pas compter sur les seuls microbolus pour couvrir systématiquement un repas.
- Bolus prolongé : uniquement en mode manuel ; seule la composante repas est prolongeable ; 30 min–8 h, pas 30 min.
- La correction inverse désactivée n'empêche pas une diminution du bolus proposée en cas de tendance descendante du capteur.
- Un bolus manuel réellement délivré contribue à l'IQT. L'absence de déclaration des glucides ne démontre pas à elle seule une altération de l'apprentissage ; elle prive en revanche l'utilisateur de la composante de calcul fondée sur le ratio si le bolus n'est pas calculé.
[V1, S1 pp. 267–277, 375, 379 ; V3, S3 pp. 169–172]

## 8. Activité
Fonction Activité : cible algorithmique 1,50 g/L et réduction de la délivrance ; durée 1–24 h, pas 1 h ; annulation possible ; cible du calculateur de bolus inchangée. À réactiver après changement de Pod si nécessaire. Pas de basal temporaire ni de suspension manuelle en mode automatisé. [V1, S1 pp. 390–391 ; S2 chapitre fonction Activité]
Pour une activité planifiée susceptible de diminuer le glucose : activer une cible plus élevée 1–2 h avant ; si repas dans les 2 h précédant l'activité, envisager une réduction de bolus de 25–33 %, après activation de la cible élevée. Individualiser selon activité et InA ; en général arrêter la cible élevée à la fin de l'effort. [V4, S4 pp. 257–260]

## 9. Mode dégradé et sécurité
Après 20 min sans valeur capteur reçue par le Pod : Automatisé : Limité. Le système choisit le plus faible entre basal manuel en cours et basal adaptatif, toutes les 5 min. Si l'insuline était suspendue, la suspension peut se poursuivre jusqu'à une heure totale sans données ; reprise ensuite au plus faible des deux basaux. Pas de modulation selon le glucose sans données ; retour automatique quand la communication revient. Alerte après une heure sans données. [V1, S1 pp. 380–382 ; S2 pp. 274–275]
Restriction de délivrance : vérifier la glycémie capillaire, le capteur, le Pod et la canule, rechercher des cétones si hyperglycémie ; suivre l'alerte demandant un passage manuel d'au moins 5 min avant retour en automatisé. [V1, S1 pp. 382–384 ; S2 pp. 276–277]
Hyperglycémie persistante malgré correction : suspecter un défaut de perfusion ; vérifier cétonémie, remplacer le Pod si nécessaire, appliquer le protocole de correction par injection et de surveillance si indiqué. Ne pas supposer que l'algorithme connaît l'insuline injectée. [V3, S3 p. 174 ; V1, S1 p. 383]

## 10. Navigation (guide S1)
- Menu > Réglages > Bolus > Glucose Cible et Corriger si Supérieur à (p. 268).
- Menu > Réglages > Bolus > Rapport Insuline/Glucides (p. 269).
- Menu > Réglages > Bolus > Facteur de Correction (p. 270).
- Menu > Réglages > Bolus > Durée d’Action de l’Insuline > saisir la valeur > ENREGISTRER (S1 p. 271, PDF 280 ; S2 p. 229, PDF 238).
- Menu > Réglages > Bolus > Bolus Maximum (p. 267).
- Menu > Réglages > Bolus > Glucose Minimum pour les Calculs (p. 269).
- Menu > Réglages > Débit basal et Débit Basal Temp. > Débit Basal Max (p. 148).
- Menu > Changer de mode (p. 384).
- Menu > Réglages > Général > Réinitialiser (p. 145) : efface réglages, historique et basal adaptatif ; désactiver et retirer le Pod actif, disposer d'un nouveau Pod et sauvegarder les réglages avant ; nouvelle configuration initiale. Ce n'est pas une intervention de routine.

## 11. Optimisation clinique : démarche proposée à partir des mécanismes vérifiés
Ces démarches sont des implications cliniques, non des règles automatiques d'ajustement posologique.

| Profil | Vérifier en priorité | Levier pertinent si confirmé |
|---|---|---|
| Hyperglycémie nocturne | Cible nocturne, bolus du dîner, état limité, plafond atteint, site de perfusion, évolution IQT | Cible si supérieure à 1,10 g/L et compatible avec risque hypo ; optimiser bolus du repas ou corriger problème de délivrance |
| Hyperglycémie postprandiale | Bolus oublié/tardif, glucides, ratio, correction inverse, tendance | Optimiser timing et ratio ; examiner réduction du bolus proposée |
| Hypoglycémie nocturne | Bolus tardifs, activité, InA, exactitude capteur | Relever cible du segment si approprié, traiter la cause |
| Hypoglycémie postprandiale | Ratio trop fort, correction cumulée, activité | Réévaluer ratio et paramètres SmartBolus selon la cause |
| Plafond automatisé fréquent | Capteur, Pod, cétones, IQT récente, besoins évolutifs | Corriger cause ; ne pas augmenter basal maximum pour contourner plafond |
| Mode limité fréquent | Position Pod/capteur, communication, préchauffage, alertes | Résoudre la communication ; vérifier adéquation du basal manuel de secours |

Sources : S1 pp. 375, 379–384 ; S2 pp. 270–277 ; S3 tableau 2 et pp. 173–174. Réévaluer les profils sur plusieurs jours selon le contexte et plus rapidement en cas d'hypoglycémies ou de risque de cétose.

## 12. Questions non résolues / limites de cette version
Aucune valeur spéculative n'est retenue pour la formule du plafond algorithmique, la pondération exacte de l'IQT ou la fenêtre exacte d'apprentissage. Le terme « bolus rapide » n'a pas été retrouvé comme fonctionnalité dans les deux guides techniques consultés : ne pas l'assimiler à une fonction d'un autre système sans identification de l'écran. Les indications et remboursements français, compatibilités futures, versions logicielles exactes et essais cliniques détaillés restent à documenter séparément. Les supports PowerPoint du projet n'ont pas fait l'objet d'une vérification exhaustive pour cette version. Les références aux manuels sont prioritaires ; la concordance entre éditions fabricant ne constitue pas une validation indépendante. Version initiale à compléter, sans prétention d'exhaustivité réglementaire ou de validation clinique externe.

## Historique des modifications
- 27/11/2026 — v1.1 : clarification de l’effet indirect potentiel de la durée d’action sur le basal adaptatif ; vérification ciblée des deux manuels et ajout du chemin de navigation. Les autres sections de la v1.0 sont conservées sans nouvel audit exhaustif.

---

## Partie 3 — MiniMed 780G — SmartGuard

Source de cette partie : `02_SMARTGUARD.md`.

# MiniMed 780G — SmartGuard
Version 1.0 provisoire | 27/11/2026 | France
Périmètre : Guardian 4 (SG1) et Simplera Sync (SG2, notice francophone belge). PID-IFB 4.2A documenté pour l'inscription française Guardian 4 de 2022 ; version exacte du firmware des deux notices non établie. Ne pas extrapoler aux générations ultérieures. Validation ciblée des mécanismes ci-dessous ; pas de certification exhaustive ni de vérification complète du marché 2026.

## 1. Sources stables
- SG1 [FABRICANT] Medtronic, manuel MiniMed 780G Guardian 4, M010943C005DOC1, copyright 2021, `french_mg_mm780gg4s_ifu_m010943c005doc1_a_final_web.pdf`. [PDF](https://resources.cloud.medtronic-diabetes.com/sites/prd/files/documents/2022-06/french_mg_mm780gg4s_ifu_m010943c005doc1_a_final_web.pdf). Pagination PDF = imprimée +16 pour le chapitre 7.
- SG2 [FABRICANT] Manuel MiniMed 780G Simplera Sync, `befr_idp_780g_2.0_simplera_sync_mg.pdf`, édition francophone belge ; pagination PDF = imprimée pour les pages citées. [PDF](https://resources.cloud.medtronic-diabetes.com/sites/prd/files/documents/2024-10/befr_idp_780g_2.0_simplera_sync_mg.pdf).
- SG3 [FORMATION FABRICANT] Medtronic, résumé professionnel français, [PDF](https://resources.cloud.medtronic-diabetes.com/sites/prd/files/documents/2024-01/fr_mm780g_summyry_for_hcps.pdf).
- SG4 [REGLEMENTATION] Arrêté du 17 octobre 2022, [Légifrance](https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000046442204), description technique Guardian 4. Source historique et non preuve du remboursement actuel.
- SG5 [FORMATION FABRICANT] `uc20211493fr_780g_patient-follow-up_carelink-data_slim-jim.pdf` : le contenu effectivement présent est un guide Simplera Sync suisse CH-IPT-2400035, 2024, 2 pages ; ne pas confondre avec la référence suggérée par le nom du fichier.
- SG6 [FORMATION CLINIQUE] `Smartguard  questions-réponses avec sommaire.pptx`, Cochin, 2024, version 1, diffusion restreinte. Source interne, non reproduite.
- SG7 [FABRICANT] [Active insulin time, MiniMed US](https://www.minimed.com/en-us/support/product-support/780g/adjusting-active-insulin-time) ; corroboration internationale, non source de navigation française.
- SG8 [RECOMMANDATION] Moser et al., Diabetologia 2025;68:255–280, DOI [10.1007/s00125-024-06308-z](https://doi.org/10.1007/s00125-024-06308-z), `s00125-024-06308-z.pdf`, pp.257–260 pour les principes d'activité physique.
- SG9 [FABRICANT] [Guide US, tableau Delivery settings](https://www.medtronicdiabetes.com/sites/default/files/library/download-library/user-guides/MiniMed-780G-system-user-guide.pdf), p.55, corroboration secondaire.
Date de vérification des passages cités : 27/11/2026.

## 2. Architecture et objectifs
[FABRICANT] SG1 pp.141–143 (PDF157–159), SG2 pp.185–186 : boucle hébergée sur la pompe ; Auto basal et bolus automatiques distincts ; DQT requise 8–250 U/j ; bolus prandiaux nécessaires. Cible de performance 0,70–1,80 g/L, distincte de la consigne algorithmique.
[REGLEMENTATION] SG4 : PID-IFB (contrôle proportionnel intégral dérivé avec rétroaction insulinique) version 4.2A, décision basale toutes les 5 minutes. Entrées décrites : glucose interstitiel, variation du glucose, dose délivrée, besoins quotidiens, cible, basal de sécurité. Initialisation de la sensibilité interne, du gain, des besoins et limites de sécurité. Horizon prédictif exact non retenu.

## 3. Réglages : matrice d'influence
DIR = effet direct ; BOL = calcul de bolus ; MAN = manuel ; IND = effet indirect possible ; ABS = absence d'effet direct documentée. Les réglages sont individualisés par l'équipe clinique ; modification sur pompe par utilisateur autorisé. Les limites ci-dessous proviennent de SG2 pp.78,93–95,186,258–261,334,340–341 ; exclusions corroborées par SG3 et SG9.

| Paramètre | Valeurs / défaut / incrément | Mode manuel | SmartGuard |
|---|---|---|---|
| Basal programmé | 0 jusqu'au basal max ; défaut 0 U/h ; pas 0,025 / 0,05 / 0,1 U/h selon débit | MAN | ABS direct ; historique réel pendant initialisation et sorties, IND possible |
| Basal max | 0–35 U/h ; défaut 2 ; mêmes pas selon plage | MAN | ABS : limites automatiques internes |
| Ratio | 1–200 g/U ; aucun défaut ; 8 segments ; 0,1 jusqu'à 9,9 puis 1 g/U | BOL | BOL repas ; influence sur doses et historique ; effet autonome sur Auto basal non établi |
| Sensibilité programmée | 0,05–4 g/L/U ; pas 0,01 ; 8 segments ; aucun défaut | BOL | ABS ; sensibilité interne distincte |
| AIT | 2–8 h ; pas 15 min ; défaut 4 h ; un segment | BOL | DIR autocorrections et BOL corrections initiées |
| Cible Assistant bolus | 0,60–2,50 g/L ; pas 0,01 ; 8 segments ; aucun défaut | BOL | ABS |
| Cible SmartGuard | 1,00 / 1,10 / 1,20 g/L ; défaut 1,00 ; pas 0,10 | Non | DIR Auto basal ; pas de profil horaire documenté |
| Cible autocorrection | 1,20 g/L fixe | Non | DIR ; distincte de la cible Auto basal |
| Bolus max | 0–25 U ; défaut 10 | Limite bolus utilisateur | Limite bolus utilisateur ; limites automatiques distinctes |
| Autocorrection | Oui/non ; défaut oui | Non | DIR |
| Objectif temporaire | 1,50 g/L ; 30 min–24 h, pas 30 min | Non | DIR ; autocorrections désactivées |
| DQT | Historique réel ; 8–250 U/j pour SmartGuard | Historique | DIR adaptation ; pas de saisie d'une DQT réglable établie |
| Poids | Rôle algorithmique non établi | — | Non conclu |

Pas basaux exacts SG2 p.340 : 0,025 entre 0,025 et 0,975 U/h ; 0,05 de 1 à 9,95 ; 0,1 dès 10. Les réglages manuels doivent rester sûrs pour le retour en boucle ouverte.

## 4. AIT et insuline active
[FABRICANT] SG2 pp.95,260–261 ; SG3 ; SG7 : l'AIT module l'estimation d'insuline résiduelle soustraite dans les corrections. Une AIT plus courte peut accroître les corrections automatiques et initiées par le patient. L'IOB affichée comprend les bolus (repas et corrections, y compris automatiques), pas l'Auto basal ni le basal de sécurité. Ce n'est pas une mesure de toute l'insuline pharmacologiquement active. L'AIT ne représente pas nécessairement la durée physiologique d'action. Réglage initial conseillé par SG2 : 2–3 h ; SG3 propose 2 h si pertinent. Ne pas confondre valeur recommandée et défaut usine 4 h.
[NON DOCUMENTE] La relation directe isolée entre AIT et calcul de l'Auto basal n'est pas démontrée par les passages examinés ; ne pas affirmer qu'elle règle directement le basal.
[DEDUCTION] Les corrections modifiées peuvent changer la DQT et les trajectoires glycémiques, donc les entrées de l'adaptation ; effet différé conditionnel, direction et amplitude inconnues. L'effet sur les prochains calculs de correction est distinct de cet effet adaptatif.

## 5. Apprentissage et initialisation
[FABRICANT] SG1 pp.143–146 (PDF159–162), SG2 pp.188–191 : 48 h d'initialisation à compter du premier minuit suivant le début d'administration ; capteur non nécessaire pour cette collecte ; utiliser basal et bolus réels. Après arrêt de pompe >2 semaines : 48 h ; ≤2 semaines : 5 h. Une période de mise à jour de l'IOB de 5 h peut rendre SmartGuard indisponible ; se reporter à la liste de vérification.
[REGLEMENTATION] SG4 : mise à jour des paramètres toutes les 24 h à partir d'un historique de 6 jours pour la version décrite en 2022. Cette fenêtre n'est pas confirmée pour tous les firmwares actuels. Les informations de repas, glycémies et administrations participent à l'estimation initiale. La pondération exacte et le délai d'adaptation à une variation de besoins ne sont pas établis.
[FABRICANT] SG1 p.144 (PDF160) : si usage de démonstration ou historique insulinique fictif, ne pas activer SmartGuard sur cet historique ; l'option Éliminer l'insuline active efface aussi la DQT. Ne pas utiliser cette procédure comme réglage d'optimisation courant. Conservation après remplacement de pompe et procédure complète de réinitialisation à confirmer.

## 6. Autocorrections et limites
[FABRICANT] SG1 p.142, SG2 p.186 : autocorrections jusqu'à toutes les 5 min, cible 1,20 g/L, sans validation utilisateur. SG3 décrit leur déclenchement lorsque l'auto basal maximal est atteint et le glucose >6,7 mmol/L (environ 1,20 g/L), avec prise en compte de l'IOB ; critère non assimilable à une garantie de bolus ni généralisé aux versions futures. SG2 pp.78,93 : limites de chaque dose automatique déterminées par SmartGuard, distinctes des plafonds programmés. Formules, plafonds horaires et seuils exacts de suspension non établis.

## 7. Bolus et repas
[FABRICANT] SG2 pp.186,196–201 ; SG1 pp.151–156 : correction hors repas possible sans glucides si le système calcule une dose. Utiliser glucose capteur accepté ou glycémie capillaire réelle ; si une glycémie est exigée, ne jamais recopier le capteur. SG2 p.197 : pas de correction recommandée si glucose <1,20 g/L, dose calculée nulle après IOB, ou Auto basal jugé suffisant. La quantité proposée ne peut être modifiée directement en SmartGuard ; ajustement algorithmique possible vers le bas (jusqu'à zéro) ou vers le haut selon risque et correction. Les glucides sont conservés pour des calculs ultérieurs d'ajustement de bolus : cela ne démontre pas une modification précise de l'apprentissage basal.
### Safe Meal Bolus — sécurité prédictive des bolus repas (complément du 27/11/2026)
[FABRICANT] Le mécanisme appelé **Safe Meal Bolus** peut diminuer, jusqu’à 0 U, le bolus repas proposé par SmartGuard lorsqu’une hypoglycémie est anticipée. Le manuel francophone SG2, pp. 196–201, confirme l’ajustement de sécurité du bolus ; les explications Medtronic en ligne décrivent une évaluation prédictive sur les **4 heures suivant le repas**. La décision prend en compte le contexte glycémique, les doses d’insuline déjà administrées et les glucides annoncés/encore en absorption ; la formule propriétaire et les poids respectifs des variables ne sont pas publiés. [Medtronic, FAQ sur un bolus inférieur à celui attendu](https://www.medtronic-diabetes.com/en-IE/help-center/faqs/my-bolus-amount-seems-lower-i-was-expecting-when-using-smartguardtm-feature).
[IMPLICATION CLINIQUE / DEDUCTION] Le bolus effectivement proposé peut être inférieur à la dose théorique glucides ÷ ratio (g/U). Diminuer le ratio (en g/U) n’augmente donc pas nécessairement la dose délivrée dans la même proportion. Devant une hyperglycémie postprandiale persistante, examiner les glucides déclarés, l’horaire du bolus, la tendance glycémique, l’IOB et les réductions de bolus avant de renforcer le ratio ; ne pas déclarer de faux glucides pour contourner cette sécurité.
[DONNEES SCIENTIFIQUES / A CONFIRMER SUR SOURCE PRIMAIRE] Une analyse observationnelle rapportée à l’ADA 2025 (44 725 utilisateurs, 541 243 repas, chiffres issus du résumé précédemment identifié) décrit une association entre le ratio glucides/insuline et l’ampleur des réductions ; association ≠ preuve d’une comparaison entre plages horaires. [Résumé ADA 2025](https://diabetesjournals.org/diabetes/article/74/Supplement_1/943-P/159129/943-P-Real-World-Performance-of-the-MiniMed-780G). Les chiffres et l’interprétation précise de ce résumé nécessitent une nouvelle vérification directe avant citation scientifique.
[NON DOCUMENTE] Aucune preuve identifiée d’une **comparaison directe des ratios horaires entre eux** ou d’un seuil de discordance qui bloquerait le bolus. Ne pas confondre Safe Meal Bolus (bolus utilisateur) et Safe Correction Bolus (autocorrections). Les seuils de prédiction secondaires parfois publiés (0,50 g/L à 4 h, 0,80 g/L à 2 h, réduction de 25 %) ne sont pas validés ici comme spécifications de la version française.

Les bolus carré/duo sont propres au mode manuel (SG9 ; SG2 p.261 pour carré). Bolus carré : 30 min–8 h, pas de correction associée via Assistant bolus. Bolus express : réglage manuel documenté SG2 p.340 ; ne pas confondre avec une correction SmartGuard. Pas de stratégie universelle de bolus retardé ou de repas gras retenue. Ne pas utiliser de faux glucides ni contourner les sécurités pour forcer une correction. Les repas réellement consommés doivent être annoncés ; un repas omis peut nécessiter une compensation automatique sans garantie de contrôle postprandial.

## 8. Activité et modes spécifiques
[FABRICANT] SG2 pp.202–203 ; SG1 pp.157–158 : objectif temporaire 1,50 g/L, 30 min–24 h par 30 min ; autocorrections suspendues puis reprises à la fin. Anticipation 1–2 h si activité susceptible d'abaisser le glucose. [RECOMMANDATION] SG8 pp.257–260 : pour activité prévue dans les 2 h après repas, réduction prandiale de 25–33 % lorsque baisse attendue ; activer d'abord la cible haute ; adaptation individuelle requise. Ne pas appliquer automatiquement aux activités hyperglycémiantes. Pas de mode sommeil spécifique documenté dans ces notices.

## 9. Fonctionnement dégradé et sécurité
[FABRICANT] SG2 pp.203–206 ; SG1 pp.158–161 : basal de sécurité fixe dérivé de l'historique, jusqu'à 4 h, puis manuel si problème non résolu. Alertes après basal minimal prolongé 3–6 h ou maximal 7 h ; saisir glycémie réelle et suivre liste de vérification. Données capteur absentes >5 min : affichage de tirets ; perte intermittente ne requiert pas nécessairement action. Changement capteur : terminer initialisation dans les 4 h de la dernière mesure pour rester en SmartGuard (SG1 p.160). Sortie également si arrêt manuel d'administration 4 h, désactivation capteur ou SmartGuard. Reprise : SmartGuard activé, données capteur disponibles, ni bolus ni basal temporaire en cours, initialisation terminée, pas de période 5 h en cours, nouvelle glycémie. Arrêt hypo/avant hypo indisponibles en SmartGuard, restaurés en manuel (SG2 p.191).
[FABRICANT] SG2 p.197 : injections externes non comptabilisées dans IOB ; ne pas reprendre SmartGuard immédiatement après injection ; délai individualisé selon dose et insuline, aucun délai universel retenu.
[DEDUCTION clinique] Hyperglycémie persistante : confirmer glycémie si discordance, examiner cathéter/réservoir/site, rechercher cétonémie selon contexte, suivre protocole de panne/cétose, correction hors dispositif si défaut suspecté selon protocole, remplacement du matériel et surveillance rapprochée ; urgence en cas de signes d'acidocétose. Ne pas attendre l'apprentissage ni multiplier les corrections via un cathéter suspect.

## 10. Navigation (libellés SG2)
- Menu SmartGuard > Réglag. de SmartGuard > objectif / Bolus de correc. auto > Enregistrer (pp.189–190).
- Menu SmartGuard > Objectif temp. > Durée > Début ; Annuler objectif temp. (pp.202–203).
- Menu Réglages > Réglages administration > Basal/bolus max > Bolus max (p.93).
- Réglages administration > Prog. Assistant bolus > Ratio de glucides / Sensibilité à l'insuline / Objectifs glycémiques / Durée d'insuline active > Enregistrer (pp.258–261). Ces pages décrivent le mode manuel ; disponibilité du même chemin sans sortie de SmartGuard à confirmer sur version concernée. Ne pas prescrire une sortie de boucle uniquement sur cette base.
- Menu SmartGuard > List. vérif. SmartGuard (p.191).
- Fonction Bolus > glucides si repas > Administration de bolus (p.201).

## 11. Optimisation clinique et rapports
[FORMATION FABRICANT] SG5 pp.1–2 : guide suisse, applicable comme aide clinique et non prescription universelle. Examiner Évaluation et progression, résumé des repas, rapports quotidien/hebdomadaire, réglages. Repères adultes usuels TIR >70 %, TBR <4 % sous 0,70 et <1 % sous 0,54 g/L, CV <36 %, utilisation capteur/SmartGuard ≥85 % dans ce guide. Objectifs individualisés. Si autocorrections >30 % (vérifier le dénominateur dans le rapport), rechercher oublis, timing, ratio. Évaluer une ou deux interventions à la fois, souvent sur 2 semaines sauf hypoglycémie nécessitant réaction plus rapide. Ce délai de suivi ne signifie pas absence d'effet immédiat des réglages.

| Situation | Démarche hiérarchisée (synthèse clinique SG3/SG5 ; déductions individualisées) |
|---|---|
| Hyperglycémie nocturne/à jeun/aube | Vérifier bolus tardifs, capteur, cathéter, temps Auto basal maximal, autocorrections et cible ; envisager cible plus basse et AIT adaptée si corrections insuffisantes ; ne pas majorer basal manuel pour agir directement sur SmartGuard. |
| Hyperglycémie postprandiale | Vérifier annonce, timing, quantité, ratio et réduction de bolus par garde-fou ; renforcer ratio (diminuer g/U) si sous-dosage démontré ; prudence avec bolus tardifs. |
| Hypoglycémie postprandiale | Vérifier ratio trop fort, surestimation glucides, bolus tardif, activité ; affaiblir ratio (augmenter g/U) si indiqué. |
| Hypoglycémie après corrections | Examiner IOB, corrections, injections externes et repas ; envisager AIT plus longue si relation démontrée, cible plus haute si nécessaire. |
| Hypoglycémies hors repas | Vérifier activité, capteur, bolus actifs, cible ; envisager cible plus haute ; ne pas diminuer le basal manuel pour agir directement sur Auto basal. |
| Temps automatisé faible | Examiner alertes, pertes capteur, basal min/max, périodes de sécurité ; corriger causes matérielles et éducatives. |
| Activité physique | Objectif temporaire anticipé si baisse attendue, prise en compte IOB et glucides ; voir SG8. |
| Corticoïdes, maladie, jeûne, repas complexes | Individualiser, surveillance accrue ; protocoles spécifiques non validés ici ; priorité sécurité et prévention cétose. |

## 12. Matériel, réglementation, questions ouvertes
[FABRICANT] SG2 pp.50,69 : réservoirs 180 ou 300 U selon référence compatible. Guardian 4 et Simplera Sync documentés séparément. CareLink pour téléchargement ; compatibilités mobiles et capteurs actuels à confirmer. L'algorithme est embarqué ; ne pas assimiler absence de partage Internet à absence d'automatisation.
[NON DOCUMENTE/A VERIFIER] Version firmware exacte et commercialisation française 2026, âge, grossesse, insulines, LPP actuelle, alertes ANSM, compatibilités mobiles, horizon prédictif, formules internes de sensibilité et limites, adaptation aux faux glucides, impact propre de l'AIT sur Auto basal, transfert d'apprentissage et chemins de menus actifs en SmartGuard. Les conseils de contournement du support clinique SG6 diapos 6–7 ne sont pas retenus, car la notice interdit la substitution d'une valeur capteur à une glycémie requise et protège le calcul du bolus. Les illustrations et notes des présentations et le guide CareLink détaillé n'ont pas fait l'objet d'un audit exhaustif. Aucune conclusion réglementaire contemporaine sur la seule base de SG4.

Renvois prévus : 00_REFERENTIEL_COMPARATIF_AID.md, 01_SMARTADJUST.md, 05_OPTIMISATION_CLINIQUE.md, 06_VEILLE_ET_MISES_A_JOUR.md, 07_QUESTIONS_NON_RESOLUES.md. Les fichiers non encore créés ne constituent pas des sources.

---

## Partie 4 — Tandem — Control-IQ

Source de cette partie : `03_CONTROL_IQ.md`.

# Tandem t:slim X2 — Control-IQ
Version 1.0 provisoire — 27/11/2026. Périmètre technique : logiciel 7.7, guide français AW1011436. Versions 7.6 et 7.8.1 : contexte réglementaire uniquement. Control-IQ+ exclu. Validation documentaire ciblée, non exhaustive ; paramètres non vérifiés non renseignés. Unités : g/L, U, U/h, g/U, g/L/U.

## 1. Sources stables
- CIQ1 [FABRICANT] Tandem, Guide utilisateur t:slim X2 Control-IQ 7.7, `user-guide-tslimx2-control-iq-7-7-mgdl-fr-fr-aw1011436.pdf`. Pages imprimées dans ce fichier. Copie externe : https://www.nhc.care/wp-content/uploads/2026/09/4443_-INS-TSLIM-UP-CONTROL-IQ-_NF.pdf
- CIQ2 [PUBLICATION] Chico A et al. The Hybrid Closed-Loop System Tandem t:slim X2 with Control-IQ Technology: Expert Recommendations for Better Management and Optimization. Diabetes Ther 2024;15:281–295. DOI 10.1007/s13300-023-01486-2. `13300_2023_Article_1486.pdf`. https://pmc.ncbi.nlm.nih.gov/articles/PMC10786785/ (tableaux 1–3, section Automated Correction Boluses). Recommandations d'experts, non assimilables à une notice.
- CIQ3 [REGLEMENTATION] Arrêté du 28 septembre 2026 : https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000054953296 — versions 7.6, 7.7, 7.8.1 et Dexcom G6/G7 ; vérifier les conditions individuelles de remboursement.
- CIQ4 [FABRICANT] guide français international 7.8.1 AW1014143, identifié mais non analysé intégralement : https://assets.ctfassets.net/k5s5iz8jouwn/39jeCYEP6n84hEjGslzvqW/7fb4af42d400696716e002aa7daa196c/user-guide-tslimx2-control-iq-7-8-1-mgdl-fr-fr-aw1014143.pdf
Vérification : 27/11/2026. CIQ1 et CIQ2 lus par extraction textuelle ciblée ; CIQ3 et CIQ4 recherche externe. Supports cliniques locaux et illustrations à auditer ultérieurement.

## 2. Architecture
[FABRICANT] CIQ1 ch. 28–29 ; [REGLEMENTATION] CIQ3 : algorithme embarqué dans la pompe, prédiction à 30 min, ajustement toutes les 5 min. Modulation relative au profil basal actif, suspension et bolus automatiques. Ne dispense pas des bolus repas. Smartphone non nécessaire à la boucle locale (architecture CIQ3) ; ne pas extrapoler aux fonctions distantes.

## 3. Paramètres
DIR = effet direct ; BOL = calculateur ; MAN = manuel ; IND = effet indirect possible ; INC = non établi. Valeurs issues de CIQ1 ch. 4–5 et pp. 284, 294, 296, 302–303 ; CIQ2 tableau 1 et section autocorrections.

| Paramètre | Plage | Mode manuel | Mode automatisé | Influence |
|---|---|---|---|---|
| Basal programmé | 0 ou 0,1–15 U/h, pas 0,001 U/h dès 0,1, sous limite réglée | Débit de référence | Référence de modulation | DIR/MAN |
| Limite basale | 0,2–15 U/h, défaut 3 | Limite des réglages | Peut être dépassée ; ne règle pas Control-IQ | MAN |
| Facteur de correction | 0,01–6 g/L/U, pas 0,01 | Correction | Correction et plafond automatique | DIR/BOL |
| Ratio glucides | 1–300 g/U, pas de 0,1 sous 10 | Bolus repas | Bolus repas | BOL/IND |
| Cible profil | 0,70–2,50 g/L, pas 0,01 | Calculateur | Remplacée par 1,10 g/L | MAN |
| Durée d'insuline | 2–8 h, pas 1 min, défaut 5 | Calculateur | 5 h imposées, bolus et ajustements basaux | MAN ; fixe en boucle |
| DQT saisie | 10–100 U/j | — | Calcul du plafond ; initialisation obligatoire | DIR |
| Poids | 25–140 kg | — | Obligatoire à l'activation | mécanisme précis INC |
| Bolus maximal utilisateur | 1–25 U | Limite bolus | Limite bolus utilisateur ; autocorrection plafonnée séparément à 6 U | BOL/MAN |

Incréments Control-IQ : CIQ1 §33.3 p.346 ; pas des limites programmables non confirmé. Six profils, chacun jusqu'à 16 segments horaires pour basal, facteur, ratio et cible (CIQ1 ch. 2, 5). Durée d'insuline par profil. Réglages modifiables sur pompe par utilisateur formé en accord avec équipe. Incréments autres que ceux indiqués et défauts non vérifiés : ne pas inventer. Effet des paramètres actifs sur les calculs suivants ; délai clinique individualisé [DEDUCTION].

## 4. Cibles et modes
[FABRICANT] CIQ1 pp. 298–299 ; [PUBLICATION] CIQ2 tableau 2. Seuils de glucose prédit à 30 min, g/L (multiplier par 100 pour mg/dL).

| Action | Standard | Sommeil | Exercice |
|---|---|---|---|
| Suspension | ≤0,70 | ≤0,70 | ≤0,80 |
| Réduction | ≤1,125 | ≤1,125 | ≤1,40 |
| Maintien approximatif entre seuils | 1,125–1,60 | 1,125–1,20 | 1,40–1,60 |
| Augmentation | ≥1,60 | ≥1,20 | ≥1,60 |
| Autocorrection possible | ≥1,80 | aucune | ≥1,80 |

Les seuils ne sont pas personnalisables. Sommeil : planifiable ou manuel ; retour progressif au standard sur 30–60 min. Exercice : minuterie 30 min–8 h ou activation sans minuterie ; autocorrections conservées. Un horaire sommeil peut être différé par exercice temporisé ; vérifier le statut réel après exercice (CIQ1 ch. 30, pp. 298–299). Pas de Boost/Ease-off.

## 5. Autocorrections et sécurité
[FABRICANT] CIQ1 pp. 294–296 : plafond basal calculé d'après facteur de correction, doses quotidiennes réelles et IA ; bolus automatique basé sur prédiction et facteur horaire, cible 1,10 g/L, plafond 6 U, au plus une fois par heure. Pas dans les 60 min suivant début, fin ou annulation d'un bolus manuel ou automatique ; pour prolongé compter après la fin de la durée programmée. [PUBLICATION] CIQ2 : fraction de correction 60 %, plafond basal décrit à 15 U/h et limite de 50 % de DQT sur 2 h. Ces deux derniers plafonds sont rapportés par experts, pas une formule propriétaire intégralement vérifiée.
[A VERIFIER] CIQ2 décrit une condition de basal maximal avant autocorrection ; CIQ1 p.296 décrit une augmentation ou administration maximale. Ne pas imposer la condition plus restrictive à toutes les versions. Calcul exact avec IA et arrondis non établi ici.

## 6. Insuline active
[FABRICANT] CIQ1 p.80, p.288 : en mode manuel IA des bolus ; en Control-IQ prise en compte des écarts au basal programmé et des bolus, durée imposée 5 h pour les deux composantes. Quantité IA affichée, temps restant non affiché en boucle. Ne pas confondre IA calculée et totalité de l'insuline pharmacologiquement active. Forme exacte de la courbe non validée. Injection externe non enregistrée : risque de cumul ; organiser un plan temporaire individualisé plutôt qu'un délai universel (CIQ1 ch.27).

## 7. Initialisation et adaptation
[FABRICANT] CIQ1 pp.302–303 : profil complet, glucides activés, poids et DQT basale + bolus nécessaires. DQT saisie utilisée pour déterminer débit maximal. CIQ1 p.294 décrit les doses quotidiennes réelles dans le calcul du plafond ; CIQ2 décrit une DQT estimée à partir des doses réelles. Ne pas assimiler cette estimation au basal adaptatif Omnipod. Fenêtre, fréquence, pondération, réinitialisation et conservation après remplacement non validées. Effet des bolus manuels sur les doses et IA immédiat ; influence adaptative spécifique des glucides non établie.

## 8. Bolus et repas

Complément : voir 08_BOLUS_ET_CORRECTIONS.md. Le basal du profil actif est une référence directement exploitée par Control-IQ ; distinguer cette référence du plafond automatique dépendant notamment de la sensibilité, de la DQT estimée et de l’insuline active.
[FABRICANT] CIQ1 ch.7, sections 7.6–7.9 : bolus repas, correction, dose manuelle et bolus rapide ; bolus prolongé possible en boucle, limité à 2 h contre 8 h hors boucle ; fraction correction administrée immédiatement. Un seul bolus prolongé actif. Attention au verrou temporel des autocorrections. Débit temporaire non disponible lorsque Control-IQ actif (CIQ2 tableau 1). Repas non annoncés : la boucle ne remplace pas le bolus. Ne pas systématiser une réduction chiffrée des bolus retardés sans analyser IA et tendance. Faux glucides à éviter ; effet spécifique sur apprentissage non documenté.

## 9. Fonctionnement dégradé
[FABRICANT] CIQ1 p.314 et ch.27 : poursuite des ajustements jusqu'à 20 min de perte de signal, puis retour au basal du profil actif plafonné à 3 U/h ; reprise automatique lorsque données reviennent. Même précaution pendant démarrage ou fin capteur. Au-delà de 3 U/h, une désactivation de Control-IQ est nécessaire pour délivrer le basal prescrit en l'absence de données ; vérifier le profil et organiser surveillance. Pas d'équivalence avec le mode limité Omnipod. Pompe arrêtée ou déconnectée : aucun apport effectif au patient ; vérifier durée et risque de cétose.

## 10. Navigation (7.7)
[FABRICANT] CIQ1 ch.5, 30 : OPTIONS > Ma pompe > Profils personnels > profil > Plages horaires > segment > Basal / Facteur de correction / Ratio glucides / Cible. Paramètres bolus dans le profil. OPTIONS > Ma pompe > Control-IQ > Poids ou Dose quot. totale ; activation sur écran Control-IQ. OPTIONS > Activité > Exercice ou Sommeil. Limite basale : CIQ1 section 4.11 ; chemin complet à vérifier avant reproduction. Ne pas confondre modification d'un profil inactif et modification effective du profil utilisé.

## 11. Matériel et France
[FABRICANT] CIQ1 ch.1–2 : réservoir 3 mL/300 U ; insulines U100 NovoRapid, Humalog, Admelog/lispro mentionnées par la notice (disponibilité française séparée). [REGLEMENTATION] CIQ3 : t:slim X2 Control-IQ 7.6, 7.7, 7.8.1, Dexcom G6/G7. Ne pas déduire la compatibilité de chaque capteur avec chaque sous-version du seul arrêté. Âge réglementaire, grossesse, liste exhaustive de remboursement, plateformes et compatibilité mobile à documenter séparément.

### Actualisation France — 29/11/2026 (audit réglementaire antérieur, à reconfirmer avant diffusion)

| Version | Situation française |
|---|---|
| Control-IQ 7.6 / 7.7 | Inscription LPPR documentée dans CIQ3 |
| Control-IQ 7.8.1 | Inscription LPPR selon arrêté du 28/09/2026 ; bolus depuis smartphone et consultation des données via application compatible ; déploiement effectif à vérifier |
| Control-IQ+ | Dossiers CNEDiMTS 8256 (Dexcom G7) et 8257 (Libre 3 Plus), ordre du jour du 17/11/2026 ; avis, LPPR et commercialisation non confirmés lors de l’audit précédent |

Sources à contrôler avant diffusion : [arrêté](https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000054953296), [avis HAS 7.8.1](https://www.has-sante.fr/upload/docs/evamed/CNEDIMTS-8134_CONTROL%20IQ_28%20avril%202026_8134_avis.pdf), [ordre du jour CNEDiMTS](https://www.has-sante.fr/upload/docs/application/pdf/2026-11/dir2/odj_cnedimts_2026_11_17_bo.pdf). Un ordre du jour ne démontre ni avis favorable ni remboursement. Control-IQ+ : extension CE grossesse rapportée en juin 2026 ; ne pas extrapoler à 7.7/7.8.1. Basal temporaire en boucle et bolus prolongé jusqu’à 8 h décrits pour IQ+ dans les sources étrangères, non transposables à 7.7. Voir 08_BOLUS_ET_CORRECTIONS.md.

## 12. Optimisation clinique et questions-réponses
[DEDUCTION] à partir de CIQ1 et CIQ2, à individualiser :
- Hyperglycémie nocturne : vérifier mode sommeil (absence de corrections), basal programmé et réellement délivré, facteur de correction, signal, repas tardif et site ; ajuster le profil en fonction des tendances répétées. Ne pas modifier DIA ou cible du profil pour agir sur la boucle.
- Hyperglycémie postprandiale : vérifier prébolus, estimation des glucides, ratio et IA ; puis facteur si corrections insuffisantes. Éviter les bolus répétés sans analyse de l'IA.
- Hypoglycémie nocturne : analyser basal, bolus tardifs et exercice ; diminuer le basal horaire si excès basal identifié, revoir facteur si corrections en cause.
- Hypoglycémie après correction : facteur moins agressif si excès de correction établi ; analyser bolus et exercice. DIA non modifiable en boucle.
- Exercice : vérifier activité activée en amont et bolus actifs ; mode Exercice ne bloque pas autocorrections. Profil spécifique possible sous supervision.
- Hyperglycémie persistante : rechercher défaut de perfusion avant intensification ; confirmer glycémie si discordance, cétonémie selon situation, remplacer dispositif défaillant, correction de secours conformément au protocole et surveillance rapprochée. Ne pas attendre la boucle en cas de suspicion de cétose.
- Réévaluation : vérifier TIR/TBR, profils horaires, doses et événements sur plusieurs journées comparables ; plus rapide si hypoglycémie. Pas de délai algorithmique fixe validé ici.

FAQ : Augmenter limite basale pour renforcer boucle ? Non (CIQ1 §4.11). Changer DIA pour augmenter corrections ? Non, 5 h imposées. Sommeil toute la journée ? Ne pas recommander systématiquement : absence de corrections et cible plus serrée. Exercice bloque-t-il les corrections ? Non. Peut-on corriger hors repas ? Oui, en tenant compte de l'IA ; ne pas déclarer de faux glucides.

Questions ouvertes : formule exacte IA/plafonds, condition précise d'autocorrection, fenêtre DQT et rôle du poids, transfert historique, seuils et menus des versions 7.8.1, compatibilités détaillées, audit des supports locaux et recommandations SFD/EASD. Les données non établies ne doivent pas être utilisées comme consignes. Renvois futurs : 00_REFERENTIEL_COMPARATIF_AID.md, 05_OPTIMISATION_CLINIQUE.md, 07_QUESTIONS_NON_RESOLUES.md ; autres fiches 01_SMARTADJUST.md et 02_SMARTGUARD.md.

---

## Partie 5 — mylife YpsoPump — CamAPS FX

Source de cette partie : `04_CAMAPS_FX.md`.

# mylife YpsoPump – CamAPS FX
Version 1.0 provisoire – 27/11/2026. Périmètre : boucle hybride et complément Liberty (§ 13), manuel français RevAU du 06/07/2026. Pages imprimées. Les indications et disponibilités françaises ne sont pas déduites du seul marquage du manuel.

## 1. Sources
- C1 : user_manual_fx_mgdl_fr_commercial.pdf (projet), APCam-FX(FX)-D6-RevAU, 06/07/2026 ; [manuel fabricant français](https://s3-eu-west-1.amazonaws.com/camdiab.user.manual/user_manual_fx_mgdl_fr_commercial.pdf).
- C2 : [EASD/ISPAD, Moser et al., Diabetologia 2025, section CamAPS FX](https://doi.org/10.1007/s00125-024-06308-z).
- C3 : [CamDiab, Optimisation de mylife CamAPS FX, français](https://www.camdiabtraining.com/content-documents/111/Optimising-FR-fr.pdf).
- C4 : [Arrêté français du 3 octobre 2023](https://www.legifrance.gouv.fr/jorf/article_jo/JORFARTI000048158976), historique réglementaire, non suffisant pour établir les conditions actuelles.
- C5 : [Description technique dans le rapport d’essai NIHR](https://www.ncbi.nlm.nih.gov/books/NBK603977/), versions historiques avec Dana, non extrapolées pour les intervalles précis.

## 2. Architecture
Algorithme sur smartphone, contrôle de la pompe par communication sans fil ; modèle mathématique prédictif individualisé. C1 pp. 13–15, 73–74 ; C4. Le plafond de débit automatisé est individualisé pour réduire le risque hypoglycémique (C1 p. 74). La formule n’est pas publiée dans les sources examinées.

## 3. Initialisation et apprentissage
Poids : 10–300 kg, pas 1 kg ; DTQ initiale : moyenne des cinq derniers jours, 5–350 U/j, pas 1 U (C1 p. 28). Ces plages de saisie ne sont pas des critères de remboursement. Le poids sert à estimer les concentrations ; la DTQ initialise l’estimation de sensibilité. Le modèle apprend à partir des données MCG, administrations, bolus et repas (C1 pp. 73–74). La durée interne d’action est également adaptative (C2, C5). Actualiser le poids dans Réglages > Modifier le poids (C1 p. 59, C3). Ne pas assimiler cette adaptation au basal adaptatif de SmartAdjust. L’horizon précis, la fenêtre et la pondération ne sont pas établis ici.

## 4. Paramètres
| Paramètre | Valeurs documentées | Effet direct Auto mode | Autre rôle |
|---|---|---|---|
| Cible personnalisée | 0,80–1,98 g/L (C2), défaut 1,04 g/L, segments de 30 min (C1 p. 61) ; pas de valeur en interface française non confirmé | Oui | Distincte de cible bolus |
| Poids | 10–300 kg | Entrée du modèle | Actualiser si changement |
| DTQ initiale | 5–350 U/j | Initialisation | Moyenne 5 jours |
| Basal pompe | Voir manuel pompe | Non en tant que réglage de modulation | Manuel/secours |
| Ratio | Segments de 30 min | Non | Bolus repas |
| Facteur de correction | Segments de 30 min | Non | Bolus correction |
| Cible bolus | 0,80–1,98 g/L | Non | Bolus |
| Glucose minimal calcul | 0,50–0,80 g/L | Non | Calculateur |
| Suggestion max bolus | 0,5–30 U, pas 0,5 U | Non | Plafond du calculateur |
| Durée action programmable | 2–8 h | Non | IOB des bolus |
Sources C1 pp. 28, 61, 64–67 ; C2 ; C3. Les paramètres du calculateur peuvent indirectement modifier les données d’apprentissage via les bolus administrés ; effet individuel non quantifié (déduction). Ne pas confondre suggestion maximale et limite matérielle de la pompe. C1 p. 62 déconseille une cible inférieure à 0,90 g/L hors grossesse ; cible ≥1,60 g/L à discuter selon situation.

## 5. Insuline active et bolus
IOB affichée : bolus repas/correction, pas administration basale algorithmique (C2). Durée interne adaptative distincte de durée programmable. Le calculateur déduit l’IOB seulement de la composante correction et non de la composante repas (C1 p. 67). Correction hors repas possible en laissant le champ glucides vide (p. 51–53) ; consensus C2 déconseille les corrections manuelles de routine en Auto mode sauf circonstances particulières (p. ex. après occlusion). Risque de cumul. Ne pas utiliser de faux glucides.

## 6. Repas
Menu principal > Ajouter un repas > quantité > repas/collation, traitement hypo ou absorption lente > Continuer > Confirmer (C1 p. 54). Ce n’est pas un bolus immédiat. Traitement hypo : pas de couverture insulinique spécifique des glucides déclarés. Absorption lente : couverture progressive des glucides restants sur 3–4 h en fonction de la hausse du glucose, Auto mode nécessaire. Éviter la double déclaration des mêmes glucides. Ne pas remplacer systématiquement le bolus prandial par Ajouter un repas (C3).

## 7. Boost et Ease-off

Manuel RevAU pp.44–50 : Boost conserve la cible personnalisée et les protections ; Ease-off relève légèrement la cible interne et rend les paramètres plus prudents. Au-delà de 9 h, risque de TBR >4 % sous 0,70 g/L (0,63 en grossesse) avec Boost ; risque de TAR >1,80 g/L dépassant 30 % avec Ease-off (formulation fabricant). Ce ne sont pas des durées maximales. Usage récurrent : examiner la cible et la routine ; une activité habituelle peut déjà être prise en compte par l’algorithme. Fonction Blocage : désactiver avant activation des modes. Les coefficients précis restent à confirmer.

Boost intensifie la réponse en conservant la cible personnalisée et les protections hypoglycémiques ; programmable 0–12 h (C1 pp. 44–46). Ease-off relève légèrement la cible interne et utilise des paramètres plus prudents ; programmable 0–24 h (pp. 47–50). Démarrage immédiat ou planifié : accueil > Boost/Ease-off > durée > Suivant > Confirmer ou Plus tard. Surveiller le glucose. Usage >9 h : voir avertissements détaillés ci-dessous. Ease-off 60–90 min avant effort (C1) ; consensus C2 préconise 1–2 h avant activité avec baisse attendue. Boost en besoins accrus temporaires après vérification de l’administration et absence de cétose ; ne traite pas une défaillance de perfusion.

## 8. Modes dégradés
Auto mode en attente si MCG indisponible, communication pompe interrompue, administration suspendue ou Bluetooth désactivé ; retour au basal préprogrammé après environ 30 min. En cas d’arrêt/erreur smartphone, retour au profil dans les 30 min. Reprise de l’Auto mode lorsque la condition bloquante est résolue si Auto mode reste demandé. C1 pp. 14–15. Vérifier la cause via icône i. Aucun débit de secours ne doit être supposé sûr sans vérifier le profil pompe.

## 9. Navigation
Cible : menu > Réglages > Cible personnalisée de glucose > activer > + > horaires > cible > confirmer (C1 pp. 61–62). Calculateur YpsoPump : menu > Réglages > paramètres du calculateur de bolus (C1 pp. 64–67). Basal manuel : sur pompe ; chemin exact à vérifier dans manuel matériel, non établi ici. Poids : Réglages > Modifier le poids. Boost/Ease-off et repas : voir sections 6–7.

## 10. Optimisation clinique
- Hyperglycémie nocturne : vérifier données MCG, temps Auto, perfusion, repas/bolus tardifs, poids, cible personnalisée ; ne pas augmenter basal manuel pour intensifier directement Auto mode.
- Hyperglycémie postprandiale : vérifier ratio, anticipation et estimation glucides ; absorption lente si pertinente.
- Hypoglycémies après corrections : revoir indications des corrections, facteur, durée programmable et cible bolus ; ne pas attribuer à ces réglages un effet direct sur Auto mode.
- Besoins temporairement accrus/réduits : Boost/Ease-off ; recours répété = réexaminer cible et causes (C3).
- Hyperglycémie persistante : rechercher défaut de perfusion, vérifier glycémie capillaire si discordance, cétonémie selon protocole ; appliquer protocole de secours et remplacer dispositif si suspect ; ne pas retarder la prise en charge par Boost.
- Analyse : TIR/TBR, variabilité, temps Auto, bolus et glucides, chronologie des événements, poids, sites et interruptions (C3).

## 11. Version et périmètre français
Le manuel RevAU p. 68 décrit CamAPS Liberty (boucle complète), p. 75 distingue population hybride et complète. Ne pas considérer cette fonctionnalité comme disponible/remboursée pour chaque patient français : statut commercial/réglementaire français non vérifié ici. Ne pas appliquer les réglages Dana à YpsoPump. Compatibilités et remboursement actuels à vérifier séparément.

## 12. Questions non résolues et limites
Horizon prédictif exact, rythme de calcul applicable à la version actuelle, coefficients Boost/Ease-off, formule des plafonds, incréments exacts de cible, mécanisme de réinitialisation/conservation après changement de téléphone ou pompe : non validés ici. Supports PPT du projet et manuel matériel YpsoPump non audités exhaustivement. Les recommandations d’optimisation sont des leviers à examiner, non des prescriptions automatiques. C1 et C3 ne constituent pas une validation indépendante ; C2 apporte corroboration pour IOB, durée et exercice.


## 13. CamAPS Liberty — complément technique (actualisé 30/11/2026)

Guide de bon usage français mylife : bolus repas facultatif, si choisi 10–15 min avant repas, dose éventuellement réduite et individualisée ; éviter les bolus tardifs. Corrections manuelles possibles ; ne pas associer simultanément Boost et correction manuelle. Repas à absorption lente facultatif ; signaler le traitement des hypoglycémies. Dose libre en U non établie. Source : https://a.storyblok.com/f/287658439214273/x/7981a07917/brochure_conseils_patient_bro_liberty_patient_fr-fr_v01_vf.pdf .

### Sources et statut
- L1 [FABRICANT, vérifié directement] C1, RevAU du 06/07/2026, pp. 68–69 : fonctionnement, activation, restrictions et disponibilité dépendante du pays et de la pompe.
- L2 [FABRICANT, identifié lors de la préparation de la fiche 06 ; non relu intégralement lors de cette mise à jour] [Guide de bon usage français](https://a.storyblok.com/f/287658439214273/x/7981a07917/brochure_conseils_patient_bro_liberty_patient_fr-fr_v01_vf.pdf), [CamDiab Liberty](https://camdiab.com/liberty), [mylife professionnels](https://www.mylife-diabetescare.com/fr-BE/myloop/camaps-liberty-hcp).
- L3 [DONNEES PRELIMINAIRES NON VERIFIEES] chiffres observationnels de congrès 2026 rapportés dans la conversation de préparation de la fiche 06 ; communication originale non disponible pour vérification.

### Principe et activation
[FABRICANT L1] Boucle fermée complète : en Auto mode actif, Liberty gère automatiquement l'administration d'insuline sans nécessité de bolus repas ou collation. Si Auto mode OFF, Liberty n'a plus d'effet et les bolus repas habituels redeviennent nécessaires. Réglages > CamAPS Liberty > activer > confirmer ; vidéo de formation proposée. Badge violet sur accueil et zones violettes sur graphique paysage. Non recommandé avant 13 ans ni pendant la grossesse, performances non évaluées. La disponibilité dépend du pays et du fabricant de pompe. Ne pas assimiler cette description à une preuve de remboursement français.

### Algorithme et réglages
Socle MPC adaptatif CamAPS : glucose, doses administrées, besoins appris et variations horaires (§§ 2–4). [L2, à reconfirmer] réponse accélérée aux fluctuations rapides ; phase initiale potentiellement prudente. Aucune formule, seuil de détection de repas, estimation des glucides ou bolus prandial automatique distinct publié identifié. Ne pas affirmer une détection explicite du repas. Cible personnalisée et horaire : leviers directs hérités du socle ; Boost/Ease-off : voir § 7, disponibilité Liberty rapportée par L2. Ratio, facteur de correction, cible bolus et durée programmable 2–8 h : calculateur de bolus, sans effet direct sur l'administration automatique ; effets indirects éventuels via doses réelles. Basal programmé : manuel/secours, pas un levier direct Liberty. Aucun coefficient ou délai d'adaptation propre à Liberty établi.

### Pratique clinique
- Repas : pas d'annonce systématique ni de bolus prandial nécessaire en Auto mode Liberty. Bolus préprandial ponctuel possible selon L2, à individualiser si excursions reproductibles. Ne pas rattraper empiriquement et tardivement une hyperglycémie : risque de cumul avec l'insuline automatisée.
- Hypoglycémie : Ajouter un repas > Traitement contre l'hypoglycémie, fonction du socle (§ 6) ; pas de couverture spécifique des glucides déclarés. Vérifier disponibilité sur version Liberty utilisée.
- Activité : Ease-off 60–90 min avant baisse attendue, jusqu'à 24 h, selon règles du socle. Besoins accrus : Boost après vérification de la perfusion, jamais en substitution du traitement d'un défaut ou d'une cétose.
- Auto mode indisponible : vérifier mode réel et apport basal de secours ; reprendre les bolus habituels en boucle ouverte, sans double couverture ni cumul.
- [DEDUCTION CLINIQUE] Liberty particulièrement pertinent si fatigue thérapeutique, difficulté de comptage ou bolus souvent omis ; hybride potentiellement préférable si prébolus bien réalisés et excellent TIR. Si excursions postprandiales répétées, analyser cible, repas, délivrance, puis discuter bolus ponctuel ou retour hybride. Comparer à l'usage réel, non à un hybride idéal. Pas de preuve comparative randomisée retenue ici.

### Efficacité et questions ouvertes
[L3, NON VERIFIE] Les chiffres observationnels de la fiche initiale sont retirés de la synthèse clinique faute de communication originale vérifiée (voir historique du 27/11). Ne pas citer comme résultat établi avant récupération du résumé original ; ne pas extrapoler les essais CamAPS HX. Le compromis charge thérapeutique/performance est une hypothèse clinique, pas une garantie individuelle. Statut commercial, réglementaire et remboursement français, versions compatibles, données comparatives et mécanismes propres à Liberty restent à vérifier.

Historique : ajout § 13 et complément comparatif le 27/11/2026, après validation du contenu de la fiche 06 ; relecture directe C1 pp. 68–69. Pas de nouvel audit des autres systèmes.

### Complément transversal V10
Voir 08_BOLUS_ET_CORRECTIONS.md pour les bolus libres, corrections à la demande et restrictions par système. Voir 07_GROSSESSE_ET_AID.md pour la grossesse. Les nouvelles informations externes restent à reconfirmer avant diffusion.


## Complément transversal v1.3 — paramètres renseignés et adaptation

| Paramètre | OP5 | 780G | CIQ 7.7 | CamAPS FX hybride |
|---|---|---|---|---|
| Poids renseigné pour le modèle | Non | Non | Oui | Oui |
| DQT initiale saisie directement | Non : estimation par basal | Non : historique réel | Oui | Oui |
| Doses réelles | Adaptation au changement de Pod | Historique adaptatif | Limites automatiques notamment | Modèle adaptatif |
| Basal programmé, modulation habituelle en boucle établie | Non | Non | Oui : référence permanente du profil actif | Non |
| Durée programmable, effet direct sur automatisation | Non | Corrections ; effet direct sur auto basal non établi | Non : 5 h imposées | Non |

Synthèse des parties 2–5, sans nouvel audit exhaustif. Les effets indirects via les doses, les conditions d’initialisation et les modes dégradés restent décrits dans les parties individuelles. Ne pas extrapoler à Liberty ou IQ+. Voir 07 pour poids/DQT pendant la grossesse et 08 pour IOB et calculateurs.


## Actualisation réglementaire et technique du 30/11/2026

- OP5 : pas de seuil de correction de 0,10 g/L confirmé à nouveau par la clinicienne le 30/11 ; conserver divergence avec notice et version inconnue.
- France : arrêté du 6 août 2026 inscrit également Libre 3 Plus pour CamAPS FX hybride : https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000054658872 . Le JO du 27 novembre annonce une modification CamAPS FX et une modification Dexcom G7 : https://www.legifrance.gouv.fr/jorf/jo/2026/11/27/0277 . Texte intégral, prise d’effet et disponibilité à vérifier avant de publier une compatibilité G7.
- Les annonces 780G 5.3A, critères LPPR par capteur, grossesse et Control-IQ+ restent à contrôler sur les textes intégraux avant modification des tableaux réglementaires.
