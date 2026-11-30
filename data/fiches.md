# op5
## 1 Fonctionnement

*DQT : dose quotidienne totale d’insuline ; IOB : insuline active ; AIT : durée d’action de l’insuline ; ratio I/G : grammes de glucides par unité.*

| Élément | Description |
|---|---|
| Premier Pod | Le basal programmé sert à estimer la DQT initiale. **Limite automatique initiale prudente.** |
| Pods suivants | Adaptation à la DQT réellement administrée (basal et bolus, en manuel et en automatique), avec ≥48 h de données. |
| Adaptation | Le basal adaptatif est actualisé au changement de Pod. Le contrôleur peut être éloigné si le Pod reste connecté au capteur. |
| Administration | Prédiction à 60 min et microbolus toutes les 5 min. **Pas de bolus de correction automatique distinct.** Réservoir : 200 U. |
## 2 Prérequis
| Élément | Description |
|---|---|
| Configuration | Basal 24 h, basal maximal, cible, seuil de correction, ratio, sensibilité, durée d’action, glucose min. calcul, bolus maximal. |
| Activation | Pod actif, capteur enregistré, mode automatisé activé ; possible dès le premier Pod, sans période manuelle préalable. |
| Sans données capteur | Mode Automatisé : Limité possible initialement. |
| Poids / DQT | Aucune saisie directe nécessaire. |
## 3 Paramètres réglables
| Paramètre | Plage et incrément | Algorithme | Calculateur |
|---|---|---|---|
| Glucose cible | 1,10–1,50 g/L ; pas 0,10 ; 8 segments | Direct | Direct |
| Corriger si supérieur à | De la cible jusqu’à 2,00 g/L ; pas 0,10 observé ; notice p. 460 : 0,01 ; 8 segments | Indirect possible | Direct |
| Ratio I/G | 1–150 g/U ; pas 0,1 ; 8 segments | Indirect possible | Direct |
| Sensibilité | 0,01–4 g/L/U ; pas 0,01 ; 8 segments | Indirect possible | Direct |
| Durée d’action | 2–6 h ; pas 30 min ; défaut 4 h | Indirect possible | Direct |
| Correction inverse | Activée/désactivée | Indirect possible | Direct |
| Glucose minimal | 0,50–0,70 g/L ; pas 0,01 | Aucun effet direct | Sécurité |
| Basal programmé | Pas 0,05 U/h ; 24 segments ; 12 programmes | Initialisation / secours | Non |
| Basal maximal | 0,05–30 U/h ; pas 0,05 | Manuel uniquement | Non |
| Bolus maximal | Jusqu’à 30 U ; pas de limite non confirmé | Aucun effet direct | Limite |

Les détails dépliables précisent les effets cliniques et les incertitudes.
## 4 Insuline active et limites
| Élément | Description |
|---|---|
| IOB | L’IOB inclut les bolus antérieurs et une composante basale calculée. La durée programmable agit sur l’IOB des bolus, pas sur le modèle SmartAdjust. |
| Plafond auto | Plafond individualisé selon la DQT récente, actualisé au changement de Pod. **Le basal maximal programmé ne règle pas ce plafond.** |
| Injection externe | Une injection externe n’est pas prise en compte par le système. |
## 5 Actions en automatique
| Élément | Description |
|---|---|
| Activité | 1,50 g/L ; 1–24 h, pas 1 h ; réduit la délivrance. Cible bolus inchangée ; réactiver après changement de Pod si besoin. |
| Bolus | Correction hors repas via SmartBolus ; dose manuelle possible. Bolus prolongé : manuel uniquement (30 min–8 h). |
| Autres actions | Cibles horaires : 8 segments. Passage manuel possible. Pas de basal temporaire, suspension manuelle ou mode Sommeil en auto. |
| Correction inverse | Réduit bolus repas sous cible ; désactivation n’empêche pas réduction liée à tendance descendante. |
| Bolus sans glucides | Les bolus sans déclaration de glucides contribuent à la DQT. Un effet propre de la non-déclaration sur l’apprentissage n’est pas démontré. |
## 6 Modes dégradés
| Élément | Description |
|---|---|
| Signal absent 20 min | Automatisé : Limité ; minimum basal adaptatif / basal programmé. Suspension préalable possible jusqu’à 1 h totale sans données. |
| Signal absent 1 h | Alerte ; reprise automatique à réception des données. |
| Restriction | Vérifier glycémie, capteur, perfusion ; manuel ≥5 min si demandé. |
| Réinitialisation | Efface réglages, historique et basal adaptatif. Pas en routine. |
| Sans Pod >30 j | Nouvelle estimation initiale. |
## 7 Optimisation clinique
| Situation | Levier conditionnel |
|---|---|
| Hyperglycémie nocturne | Abaisser la cible ; vérifier bolus tardif, plafond, DQT. |
| Hyperglycémie prandiale | Diminuer le ratio (g/U) ; moment du bolus, glucides, correction inverse. |
| Hypoglycémie nocturne | Relever la cible si excès auto ; activité, IOB, bolus tardifs. |
| Hypoglycémie prandiale | Augmenter le ratio (g/U) ; glucides, cumul. |
| Corrections insuffisantes | Diminuer le facteur de correction si confirmé ; IOB, perfusion. |
| Hypoglycémie après correction | Augmenter le facteur de correction ; revoir durée, IOB, cumul. |
| Plafond fréquent | Perfusion, DQT, besoins ; ne pas augmenter basal maximal. |
| Activité | Si baisse attendue : Activité 1–2 h avant ; IOB, repas. |
| Mode limité fréquent | Position Pod/capteur, connectivité. |
# 780g
## 1 Algorithme

*DQT : dose quotidienne totale d’insuline ; IOB : insuline active ; AIT : durée d’action de l’insuline ; ratio I/G : grammes de glucides par unité.*

| Élément | Description |
|---|---|
| Modulation | Modulation toutes les 5 min. Des bolus de correction distincts peuvent être administrés toutes les 5 min. |
| Adaptation | Adaptation à partir des doses réellement administrées et d’une sensibilité interne. Horizon prédictif non établi. |
| Cibles | Auto basal : 1,00 / 1,10 / 1,20 g/L. Correction : 1,20 g/L fixe. |
## 2 Prérequis
| Élément | Description |
|---|---|
| Initialisation | Collecte des doses pendant 48 h à partir du premier minuit suivant le début de l’administration. Capteur non requis pour cette collecte. |
| Configuration | Basal manuel, ratio, durée active, cible SmartGuard ; régler aussi le secours manuel. |
| Activation | Données capteur, nouvelle glycémie si requise, aucun bolus/basal temporaire en cours ; liste SmartGuard satisfaite. |
| DQT | 8–250 U/j ; historique réel, pas de saisie du poids ou de DQT. |
## 3 Paramètres réglables
| Paramètre | Plage et incrément | Algorithme | Calculateur |
|---|---|---|---|
| Cible SmartGuard | 1,00 / 1,10 / 1,20 g/L ; pas 0,10 | Direct : Auto basal ; autocorrection : cible fixe 1,20 | Cible de correction fixe |
| AIT | 2–8 h ; pas 15 min ; défaut 4 h | Direct : autocorrections ; Auto basal non établi | Direct : correction |
| Ratio I/G | 1–9,9 : pas 0,1 ; 10–200 : pas 1 g/U ; 8 segments | Indirect possible | Direct : repas |
| Autocorrections | Activées/désactivées | Direct : autocorrections | Non |
| Sensibilité | 0,05–4 g/L/U ; pas 0,01 | Manuel uniquement | Manuel uniquement |
| Cible manuelle | 0,60–2,50 g/L ; pas 0,01 | Manuel uniquement | Manuel uniquement |
| Basal programmé et maximal | 0–35 U/h ; pas 0,025 jusqu’à 0,975 ; 0,05 de 1 à 9,95 ; 0,10 dès 10 | Manuel / secours | Non |
| Bolus maximal | 0–25 U ; pas non confirmé | Aucun réglage direct | Limite |

Les détails dépliables précisent les effets cliniques et les incertitudes.
## 4 Insuline active et limites
| Élément | Description |
|---|---|
| Insuline active | L’insuline active affichée inclut les bolus repas et les corrections, y compris automatiques, mais pas l’Auto basal. |
| AIT courte | **Une AIT plus courte peut majorer les corrections.** Son effet direct sur l’Auto basal n’est pas établi. |
| Plafonds | Limites automatiques internes distinctes des limites programmées. |
## 5 Actions en boucle
| Élément | Description |
|---|---|
| Objectif temporaire | 1,50 g/L ; 30 min–24 h, pas 30 min ; autocorrections arrêtées. |
| Correction | Une correction sans déclaration de glucides est possible si SmartGuard propose une dose. Cette dose n’est pas directement modifiable. |
| Bolus repas | Safe Meal Bolus peut réduire le bolus jusqu’à 0 U si une hypoglycémie est prédite sur 4 h. Bolus carré/duo : mode manuel uniquement. |
| Sommeil | Pas de mode dédié. |
## 6 Modes dégradés
| Élément | Description |
|---|---|
| Basal de sécurité | Jusqu’à 4 h, puis manuel si problème persistant. |
| Alertes | Basal minimal 3–6 h ou maximal 7 h ; suivre liste de vérification. |
| Reprise | Capteur, glycémie réelle, initialisation terminée ; pas de bolus/basal temporaire ni période de mise à jour IOB. |
## 7 Optimisation
| Situation | Levier conditionnel |
|---|---|
| Hyperglycémie nocturne | Abaisser la cible ; AIT si corrections insuffisantes ; vérifier perfusion. |
| Repas | Vérifier moment du bolus, glucides, IOB et réduction Safe Meal Bolus avant ratio ↓ si sous-dosage ; ↑ si excès. |
| Hypoglycémie après correction | Allonger l’AIT si excès confirmé. |
| Effort | Objectif temporaire 1–2 h avant si baisse attendue. |
## 8 Safe Meal Bolus
**Principe :** SmartGuard réduit le bolus repas si une hypoglycémie est prédite dans les 4 heures suivantes.

**Données prises en compte :** glucose et tendance, insuline active et délivrances automatiques récentes, glucides déclarés et glucides restant à absorber.

**En pratique :** ne pas majorer artificiellement les glucides. Même si le bolus proposé est nul, les glucides peuvent être enregistrés.

| Module | Fonction |
|---|---|
| Safe Meal Bolus | Réduction prédictive du bolus repas |
| Safe Correction Bolus | Limitation prédictive des autocorrections |
| Meal Detection | Intensification des autocorrections lors d’une hausse compatible avec un repas |

[FAQ fabricant](https://www.medtronic-diabetes.com/en-IE/help-center/faqs/my-bolus-amount-seems-lower-i-was-expecting-when-using-smartguardtm-feature) ; manuel SG2 pp. 196–201.
# ciq
## 1 Algorithme

*DQT : dose quotidienne totale d’insuline ; IOB : insuline active ; AIT : durée d’action de l’insuline ; ratio I/G : grammes de glucides par unité.*

| Élément | Description |
|---|---|
| Modulation | Le débit est modulé toutes les 5 min à partir du profil basal actif, selon une prédiction à 30 min. |
| Autocorrection | Bolus automatique : 60 % de la correction calculée, vers 1,10 g/L. Maximum 6 U, au plus une fois par heure. |
| Adaptation | La DQT réelle intervient dans les limites de délivrance. Pas de basal adaptatif de type Omnipod 5. |
## 2 Prérequis
| Élément | Description |
|---|---|
| Poids | 25–140 kg. |
| DQT saisie | 10–100 U/j (basal + bolus). |
| Profil complet | Basal, facteur, ratio, cible, durée ; glucides activés. |
| Activation | Profil actif, Control-IQ activé ; données capteur pour modulation. Pas de délai préalable de 48 h. |
## 3 Paramètres réglables
| Paramètre | Plage et incrément | Algorithme | Calculateur |
|---|---|---|---|
| Basal | 0 ou 0,1–15 U/h ; pas 0,001 dès 0,1 | Direct | Non |
| Facteur de correction | 0,01–6 g/L/U ; pas 0,01 | Direct | Direct |
| Ratio I/G | 1–300 g/U ; pas 0,1 sous 10 ; au-delà non confirmé | Indirect possible | Direct |
| Cible du profil | 0,70–2,50 g/L ; pas 0,01 | Non en boucle | Hors boucle |
| Durée d’action | 2–8 h ; pas 1 min | 5 h imposées | 5 h imposées en boucle |
| Limite basale | 0,2–15 U/h ; défaut 3 ; pas non confirmé | Manuel uniquement | Non |
| Bolus maximal | 1–25 U ; pas non confirmé | Pas de réglage direct | Limite |
| Poids / DQT | 25–140 kg / 10–100 U/j ; pas non confirmé | Entrées requises ; DQT : limites | Non |

Les détails dépliables précisent les effets cliniques et les incertitudes.
## 4 Insuline active et limites
| Élément | Description |
|---|---|
| IOB | L’IOB inclut les bolus et les écarts au basal programmé. **Durée d’action imposée : 5 h.** |
| Plafond | Plafond calculé selon le facteur de correction, la DQT réelle et l’IOB. La limite basale manuelle peut être dépassée. |
## 5 Modes et actions
| Élément | Description |
|---|---|
| Standard | Suspension ≤0,70 ; réduction ≤1,125 ; hausse ≥1,60 g/L. |
| Sommeil | Suspension ≤0,70 ; réduction ≤1,125 ; hausse ≥1,20 ; aucune autocorrection. |
| Exercice | Suspension ≤0,80 ; réduction ≤1,40 ; hausse ≥1,60 ; autocorrections possibles. |
| Autocorrection | Possible dès prédiction ≥1,80 g/L (hors Sommeil). |
| Bolus prolongé | Max 2 h en boucle ; correction immédiate. Un seul à la fois. |
| Verrou correction | 60 min après début, fin ou annulation d’un bolus ; après fin programmée si prolongé. |
| Exercice | 30 min–8 h ou sans minuterie. |
| Sommeil | Planifiable ; retour progressif au standard 30–60 min. |
| Basal temporaire | Non en Control-IQ 7.7. |
## 6 Modes dégradés
| Élément | Description |
|---|---|
| Perte capteur | Ajustements jusqu’à 20 min puis basal du profil plafonné à 3 U/h. |
| Retour signal | Reprise automatique. Vérifier basal de secours. |
## 7 Optimisation
| Situation | Levier conditionnel |
|---|---|
| Hyperglycémie nocturne | Vérifier Sommeil ; basal et facteur selon mécanisme. |
| Hyperglycémie postprandiale | Diminuer le ratio (g/U) si sous-dosage ; moment du bolus. |
| Hypoglycémie nocturne | Diminuer le basal si excès basal ; augmenter le facteur de correction si excès de correction. |
| Effort | Exercice anticipé ; autocorrections non bloquées. |
# camaps
## 1 Algorithme — mode hybride

*DQT : dose quotidienne totale d’insuline ; IOB : insuline active ; AIT : durée d’action de l’insuline ; ratio I/G : grammes de glucides par unité.*

| Élément | Description |
|---|---|
| Modèle | Modèle prédictif individualisé, avec une durée d’action interne adaptative. |
| Apprentissage | Apprentissage à partir du glucose, des doses, des bolus et des repas. Initialisation à partir du poids et de la DQT. |
| Fréquence | Horizon et cadence exacts non validés pour cette version. |
| Corrections | Pas de bolus de correction automatique distinct. |
## 2 Prérequis
| Élément | Description |
|---|---|
| Poids | 10–300 kg, pas 1 kg. |
| DQT initiale | 5–350 U/j, moyenne des 5 derniers jours. |
| Configuration | Cible personnalisée, calculateur de bolus, basal de secours sur pompe. |
| Activation | Application configurée, pompe et capteur appairés, données disponibles, Auto mode demandé. |
## 3 Paramètres réglables
| Paramètre | Plage et incrément | Algorithme | Calculateur |
|---|---|---|---|
| Cible personnalisée | 0,80–1,98 g/L ; défaut 1,04 ; segments 30 min ; pas français non confirmé | Direct | Non |
| Poids | 10–300 kg ; pas 1 kg | Entrée du modèle | Non |
| DQT initiale | 5–350 U/j ; pas 1 U/j | Initialisation | Non |
| Ratio I/G | Segments 30 min ; plage et pas non retrouvés | Indirect possible | Direct |
| Sensibilité | Segments 30 min ; plage et pas non retrouvés | Indirect possible | Direct |
| Cible du bolus | 0,80–1,98 g/L ; pas non retrouvé | Indirect possible | Direct |
| Glucose minimal | 0,50–0,80 g/L ; pas non retrouvé | Aucun effet direct | Sécurité |
| Durée d’action | 2–8 h ; pas non retrouvé | Indirect possible | Direct |
| Suggestion maximale | 0,5–30 U ; pas 0,5 | Aucun effet direct | Limite |
| Basal pompe | Selon pompe | Manuel / secours | Non |

Les détails dépliables précisent les effets cliniques et les incertitudes.
## 4 Insuline active et limites
| Élément | Description |
|---|---|
| IOB | L’IOB du calculateur inclut les bolus repas et correction, pas le basal automatisé. |
| Durée | La durée d’action programmable est distincte de celle du modèle interne. |
| Plafond | Individualisé ; formule non publiée. |
## 5 Actions en boucle
| Élément | Description |
|---|---|
| Boost | 0–12 h. Renforce la réponse insulinique sans modifier la cible. |
| Ease-off | 0–24 h. Réduit la réponse insulinique et relève la cible interne. |
| Effort | Ease-off 60–90 min avant selon fabricant ; anticiper si baisse attendue. |
## 5 Repas et corrections
| Élément | Description |
|---|---|
| Repas lent | « Ajouter un repas » : couverture progressive sur 3–4 h selon le glucose, en Auto mode. |
| Resucrage | Déclarer le resucrage comme traitement de l’hypoglycémie : pas de couverture insulinique spécifique. |
| Correction | Possible sans glucides ; éviter corrections manuelles de routine et cumul. |
| Attention | Ne pas déclarer deux fois les mêmes glucides. |
## 6 Modes dégradés
| Élément | Description |
|---|---|
| Auto en attente | Capteur indisponible, liaison pompe perdue, suspension ou Bluetooth désactivé. |
| Secours | Retour au basal programmé dans environ 30 min. |
| Reprise | Reprise automatique lorsque la cause est résolue et que l’Auto mode reste demandé. |
## 7 Optimisation
| Situation | Levier conditionnel |
|---|---|
| Hyperglycémie nocturne | Abaisser la cible si indiqué ; vérifier poids, perfusion, temps Auto. |
| Repas | Diminuer le ratio (g/U) si sous-dosage ; moment du bolus ; repas lent si pertinent. |
| Hypoglycémie après correction | Revoir facteur, durée et cible bolus. |
| Besoins variables | Boost / Ease-off ; réexaminer cible si usage répété. |
## 8 CamAPS Liberty — boucle complète
| Élément | Description |
|---|---|
| Repas | Pas de bolus repas/collation nécessaire en Auto mode Liberty. Si Auto OFF : reprendre les bolus habituels. |
| Activation | Réglages > CamAPS Liberty > activer > confirmer ; badge violet. |
| Leviers | Cible personnalisée ; Boost/Ease-off rapportés, à confirmer sur version utilisée. Ratio et durée : calculateur, pas de levier direct. |
| Optimisation | Excursions répétées : analyser cible, repas et délivrance ; discuter retour hybride ou bolus ponctuel si disponible. Éviter corrections tardives empiriques. |
| Restrictions | Non recommandé avant 13 ans ni pendant la grossesse. Disponibilité et remboursement français non confirmés. |

[Manuel RevAU pp. 68–69](https://s3-eu-west-1.amazonaws.com/camdiab.user.manual/user_manual_fx_mgdl_fr_commercial.pdf). Les sections 1–7 décrivent principalement le mode hybride. Données observationnelles 2026 non vérifiées.
# comparatif
## Comparatif technique
| Paramètre | Omnipod 5 | MiniMed 780G | Control-IQ 7.7 | CamAPS FX |
|---|---|---|---|---|
| Architecture | Pod | Pompe | Pompe | Smartphone |
| Modulation / prédiction | 5 min / 60 min | 5 min | 5 min / 30 min | Modèle adaptatif |
| Initialisation | DQT estimée par basal puis historique ; premier Pod possible | Historique réel ; 48 h depuis premier minuit ; DQT 8–250 U/j | Poids 25–140 kg ; DQT 10–100 U/j | Poids 10–300 kg ; DQT 5–350 U/j |
| Autocorrections | Pas de bolus distincts | Toutes les 5 min au maximum ; cible 1,20 g/L | Jusqu’à 1/h ; 60 %, max 6 U ; cible 1,10 g/L | Pas de bolus distincts |
| Leviers directs | Cible 1,10–1,50 g/L ; horaire | Cible 1,00 / 1,10 / 1,20 ; AIT pour corrections | Basal et facteur ; seuils fixes selon mode | Cible 0,80–1,98 g/L ; horaire ; Boost / Ease-off |
| IOB | Bolus + composante basale | Bolus seuls | Bolus + écarts au basal | Bolus seuls |
| Durée d’action | 2–6 h ; calculateur | 2–8 h ; corrections | 5 h imposées | 2–8 h ; calculateur ; durée interne adaptative |
| Ratio I/G | Calculateur repas | Calculateur repas | Calculateur repas | Calculateur repas |
| Sensibilité | Bolus | Manuel | Boucle + bolus | Bolus |
| Modes spécifiques | Activité 1,50 g/L ; 1–24 h | Objectif temporaire 1,50 g/L ; 30 min–24 h ; sans autocorrections | Exercice 1,40–1,60 ; Sommeil 1,125–1,20 sans autocorrection | Boost 0–12 h ; Ease-off 0–24 h ; repas lent |
| Modes dégradés | Mode limité après 20 min sans capteur | Basal de sécurité jusqu’à 4 h | Après 20 min : basal profil max 3 U/h | Basal de secours dans environ 30 min |
| Hyperglycémie nocturne | Cible | Cible | Basal / facteur selon cause | Cible |
| Hyperglycémie postprandiale | Diminuer le ratio (g/U) si sous-dosage ; moment du bolus | Vérifier Safe Meal Bolus avant ratio ↓ ; moment du bolus | Diminuer le ratio (g/U) si sous-dosage ; moment du bolus | Diminuer le ratio (g/U) si sous-dosage ; moment du bolus |
| Hypoglycémie après correction | Facteur ↑ si excès confirmé | Allonger l’AIT | Facteur ↑ si excès confirmé | Facteur ↑ si excès confirmé |
## Paramètres réglables et rôle en boucle
| Paramètre | Omnipod 5 | MiniMed 780G | Control-IQ 7.7 | CamAPS FX |
|---|---|---|---|---|
| Cible algorithmique | 🟢 | 🟢 | × | 🟢 |
| Basal programmé | 🔵 | 🔵 | 🟢 | 🔵 |
| Ratio glucides | 🟡 | 🟡 | 🟡 | 🟡 |
| Facteur de correction | 🟡 | 🔵 | 🟢 | 🟡 |
| Durée d’action | 🟡 | 🟢 | 🔵 | 🟡 |
| Cible calculateur | 🟢 | 🔵 | 🔵 | 🟡 |
| Basal maximal | 🔵 | 🔵 | 🔵 | ? |
| Poids saisi | × | ? | ? | 🟢 |
| DQT saisie | × | × | 🟢 | 🔵 |

🟢 Action directe en boucle ; 🟡 calculateur de bolus ; 🔵 manuel / secours / initialisation ; × non réglable ; ? non établi. OP5 : cible commune boucle et calculateur ; 780G et Control-IQ : cible de correction imposée en boucle. CamAPS : DQT initiale ; Control-IQ : DQT saisie pour les limites ; poids obligatoire, rôle précis non établi. Effets indirects via les doses possibles.

## Incréments principaux
| Paramètre | Omnipod 5 | MiniMed 780G | Control-IQ | CamAPS FX |
|---|---|---|---|---|
| Cible algorithmique | 0,10 g/L | 0,10 g/L | Fixe | Pas français non confirmé |
| Seuil de correction | 0,10 observé ; notice : 0,01 | Non réglable en boucle | Non réglable en boucle | Pas de seuil indépendant |
| Ratio I/G | 0,1 g/U | 0,1 ou 1 g/U | 0,1 sous 10 ; reste ND | ND |
| Sensibilité | 0,01 g/L/U | 0,01 g/L/U | 0,01 g/L/U | ND |
| Durée d’action | 30 min | 15 min | 1 min hors boucle | ND |
| Basal | 0,05 U/h | 0,025 / 0,05 / 0,10 U/h | 0,001 U/h dès 0,1 | Selon pompe |

ND : non documenté dans les sources consultées.

## CamAPS hybride / Liberty — comparaison des modes
| Paramètre | Hybride | Liberty |
|---|---|---|
| Repas en Auto mode | Bolus nécessaires | Bolus non nécessaires |
| Cible personnalisée | Directe | Directe |
| Boost / Ease-off | Disponibles | À confirmer selon version |
| Ratio / durée | Calculateur | Calculateur si bolus utilisateur |
| Sensibilité | Calculateur | Calculateur si bolus utilisateur |
| Basal programmé | Manuel / secours | Manuel / secours |
| Optimisation prandiale | Ratio et moment du bolus si sous-dosage | Analyser cible, repas et délivrance ; discuter retour hybride ou bolus ponctuel (à reconfirmer) |
| Restrictions Liberty | — | Non recommandé avant 13 ans ni pendant la grossesse ; disponibilité française à confirmer |
| Auto mode OFF | Bolus habituels | Bolus habituels |

Manuel RevAU pp. 68–69 ; disponibilité française à confirmer.
# liberty
## 1 Principe et activation

*DQT : dose quotidienne totale d’insuline ; IOB : insuline active ; AIT : durée d’action de l’insuline ; ratio I/G : grammes de glucides par unité.*

**Fully closed-loop · DT1 ≥ 13 ans**

En Auto mode Liberty, **aucun comptage ni bolus obligatoire pour les repas et collations**. Usage permanent ou ponctuel.

**Réglages → CamAPS Liberty** : activer, confirmer ; vidéo à la première utilisation. Badge et périodes violets dans l'application fabricant (distincts du rose corail de ce référentiel). Aucun réglage supplémentaire.

**Auto mode OFF : reprendre les bolus repas. Non recommandé avant 13 ans, pendant la grossesse ou en cas de projet de grossesse (fiche source).** Disponibilité française à confirmer.
## 2 Algorithme adaptatif
Le modèle utilise le glucose du capteur, l’insuline administrée et les besoins appris, avec leurs variations horaires. Réponse accélérée aux fluctuations rapides ; limites de sécurité maintenues (documentation secondaire à reconfirmer).

**Apprentissage initial potentiellement prudent : prévoir une période d'optimisation.**

Non documentés publiquement : seuil de détection des repas, estimation des glucides et existence d’un bolus prandial automatique distinct.
## 3 Repas : hybride vs Liberty
| Hybride | Liberty |
|---|---|
| Repas → comptage → bolus → automatisation | Repas → réponse automatique |

Pas d’annonce systématique des repas. Si un gros repas entraîne des excursions répétées, discuter un bolus préprandial ponctuel individualisé (à reconfirmer selon version).

**Éviter les corrections tardives empiriques : risque de cumul insulinique.**
## 4 Réglages et fonctions
| Paramètre | Plage et incrément | Algorithme | Calculateur |
|---|---|---|---|
| Cible personnalisée | 0,80–1,98 g/L ; défaut 1,04 ; segments 30 min ; pas français non confirmé | Direct | Non |
| Poids | 10–300 kg ; pas 1 kg | Entrée du modèle | Non |
| DQT initiale | 5–350 U/j ; pas 1 U/j | Initialisation | Non |
| Ratio I/G | Segments 30 min ; plage et pas non retrouvés | Indirect possible | Si bolus utilisateur : Direct |
| Sensibilité | Segments 30 min ; plage et pas non retrouvés | Indirect possible | Si bolus utilisateur : Direct |
| Cible du bolus | 0,80–1,98 g/L ; pas non retrouvé | Indirect possible | Si bolus utilisateur : Direct |
| Glucose minimal | 0,50–0,80 g/L ; pas non retrouvé | Aucun effet direct | Sécurité |
| Durée d’action | 2–8 h ; pas non retrouvé | Indirect possible | Si bolus utilisateur : Direct |
| Suggestion maximale | 0,5–30 U ; pas 0,5 | Aucun effet direct | Limite |
| Basal pompe | Selon pompe | Manuel / secours | Non |

Les détails dépliables précisent les effets cliniques et les incertitudes.
## 5 Hypoglycémie et activité
Resucrage : Ajouter un repas → Traitement contre l'hypoglycémie. Évite la couverture insulinique spécifique de ces glucides. Vérifier la disponibilité selon version.

Ease-off : diminution de l'insuline et hausse de la cible ; 60–90 min avant activité à risque, jusqu'à 24 h. Activité régulière parfois intégrée à l'apprentissage.

Boost : augmentation de l'insuline et de la réactivité. Schémas qualitatifs ; disponibilité Liberty à reconfirmer.
## 6 Hyperglycémie et sécurité
Boost : à envisager lors d’une hausse transitoire des besoins (maladie, stress, hormones, corticoïdes), si disponible.

Hyperglycémie persistante : glycémie capillaire, cétones, canule, perfusion et insuline. Remplacer le dispositif suspect ; correction par injection si indiquée.

**Ne jamais utiliser Boost pour compenser un défaut de perfusion.**
## 7 Sélection des patients
| Situation | Orientation clinique |
|---|---|
| Hybride | Excellent comptage, prébolus, TIR élevé |
| Liberty | Oublis de bolus, difficultés de comptage, fatigue thérapeutique |
| Liberty temporaire | Besoin ponctuel d'alléger la gestion |
| Réévaluer | Hyperglycémies postprandiales répétées : optimiser ou revenir à l'hybride |
| Pas de Liberty | Grossesse ou âge inférieur à 13 ans (non recommandé) |

Orientations cliniques, non démontrées par essai randomisé.
## 8 Efficacité : données préliminaires
Les chiffres de congrès 2026 n’ont pas été vérifiés dans la communication originale. Ils ne sont pas présentés comme résultats établis. Voir les compléments techniques pour la traçabilité. Les essais CamAPS HX ne sont pas directement extrapolables.
## 9 Message consultation
**Moins de contraintes prandiales, sans garantie de meilleure performance glycémique.**

Comparer Liberty à l'usage réel de l'hybride, notamment en cas de bolus manqués, et non à un usage optimal théorique.

Sources : [manuel CamAPS FX FR](https://s3-eu-west-1.amazonaws.com/camdiab.user.manual/user_manual_fx_mgdl_fr_commercial.pdf), [guide de bon usage Liberty FR](https://a.storyblok.com/f/287658439214273/x/7981a07917/brochure_conseils_patient_bro_liberty_patient_fr-fr_v01_vf.pdf), [CamDiab Liberty](https://camdiab.com/liberty), documentation mylife HCP ; lancement européen 01/09/2026 rapporté dans la fiche. Disponibilité commerciale française effective à confirmer. Données de congrès non vérifiées.
