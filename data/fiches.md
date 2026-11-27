# op5
## 1 Fonctionnement
| Élément | Description |
|---|---|
| Premier Pod | Basal programmé → DQT estimée ; limite initiale conservatrice. |
| Pods suivants | DQT réelle : basal + bolus, manuel + auto ; ≥48 h de données. |
| Adaptation | Actualisation au changement de Pod. Contrôleur non requis si liaison Pod-capteur maintenue. |
| Administration | Prédiction 60 min ; microbolus toutes les 5 min ; pas d’autocorrections distinctes ; réservoir 200 U. |
## 2 Prérequis
| Élément | Description |
|---|---|
| Configuration | Basal 24 h, basal maximal, cible, seuil de correction, ratio, sensibilité, durée d’action, glucose min. calcul, bolus maximal. |
| Activation | Pod actif, capteur enregistré, mode automatisé activé ; possible dès le premier Pod, sans période manuelle préalable. |
| Sans données capteur | Mode Automatisé : Limité possible initialement. |
| Poids / DQT | Aucune saisie directe nécessaire. |
## 3 Paramètres réglables
| Paramètre | Valeurs et rôle |
|---|---|
| Cible | 1,10–1,50 g/L ; pas 0,10 ; 8 segments. Algorithme + bolus. |
| Seuil correction | Cible à 2,00 g/L ; pas 0,01 ; 8 segments. Bolus. |
| Ratio I/G | 1–150 g/U ; pas 0,1 ; 8 segments. Bolus. |
| Sensibilité | 0,01–4 g/L/U ; pas 0,01 ; 8 segments. Bolus. |
| Durée action | 2–6 h ; pas 30 min. IOB des bolus. |
| Correction inverse | Activée / désactivée. Bolus repas. |
| Glucose min. calcul | 0,50–0,70 g/L ; pas 0,01. Sécurité bolus. |
| Basal programmé | Pas 0,05 U/h ; 24 segments ; 12 programmes. Manuel, initialisation, limité. |
| Basal maximal | 0,05–30 U/h ; pas 0,05. Manuel. |
| Bolus maximal | Jusqu’à 30 U. Bolus utilisateur. |

Cible = principal levier direct après initialisation. Effets indirects des bolus via la DQT possibles.
## 4 Insuline active et limites
| Élément | Description |
|---|---|
| IOB | Bolus antérieurs + composante basale calculée. Durée programmable : IOB bolus, pas le modèle SmartAdjust. |
| Plafond auto | Individualisé selon DQT récente ; actualisé au changement de Pod. Non réglable par le basal maximal. |
| Injection externe | Non connue du système. |
## 5 Actions en automatique
| Élément | Description |
|---|---|
| Activité | 1,50 g/L ; 1–24 h, pas 1 h ; réduit la délivrance. Cible bolus inchangée ; réactiver après changement de Pod si besoin. |
| Bolus | Correction hors repas via SmartBolus ; dose manuelle possible. Bolus prolongé : manuel uniquement (30 min–8 h). |
| Autres actions | Cibles horaires : 8 segments. Passage manuel possible. Pas de basal temporaire, suspension manuelle ou mode Sommeil en auto. |
| Correction inverse | Réduit bolus repas sous cible ; désactivation n’empêche pas réduction liée à tendance descendante. |
| Bolus sans glucides | Contribuent à DQT ; effet propre de non-déclaration sur apprentissage non démontré. |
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
| Hyper nocturne | Cible ↓ ; vérifier bolus tardif, plafond, DQT. |
| Hyper prandiale | Ratio ↓ ; timing, glucides, correction inverse. |
| Hypo nocturne | Cible ↑ si excès auto ; activité, IOB, bolus tardifs. |
| Hypo prandiale | Ratio ↑ ; glucides, cumul. |
| Corrections insuffisantes | Sensibilité ↓ si confirmé ; IOB, perfusion. |
| Hypo après correction | Sensibilité ↑ ; revoir durée, IOB, cumul. |
| Plafond fréquent | Perfusion, DQT, besoins ; ne pas augmenter basal maximal. |
| Activité | Si baisse attendue : Activité 1–2 h avant ; IOB, repas. |
| Mode limité fréquent | Position Pod/capteur, connectivité. |
# 780g
## 1 Algorithme
| Élément | Description |
|---|---|
| Modulation | Toutes les 5 min ; autocorrections distinctes jusqu’à toutes les 5 min. |
| Adaptation | Historique des doses réelles ; sensibilité interne. Horizon prédictif non établi. |
| Cibles | Auto basal : 1,00 / 1,10 / 1,20 g/L. Correction : 1,20 g/L fixe. |
## 2 Prérequis
| Élément | Description |
|---|---|
| Initialisation | 48 h à compter du premier minuit après début d’administration. Capteur non requis pour cette collecte. |
| Configuration | Basal manuel, ratio, durée active, cible SmartGuard ; régler aussi le secours manuel. |
| Activation | Données capteur, nouvelle glycémie si requise, aucun bolus/basal temporaire en cours ; liste SmartGuard satisfaite. |
| DQT | 8–250 U/j ; historique réel, pas de saisie du poids ou de DQT. |
## 3 Paramètres réglables
| Paramètre | Valeurs et rôle |
|---|---|
| Cible SmartGuard | 1,00 / 1,10 / 1,20 g/L ; Auto basal. |
| Durée active (AIT) | 2–8 h, pas 15 min ; défaut 4 h ; corrections. Initialement 2–3 h selon fabricant. |
| Ratio | 1–200 g/U ; 8 segments ; bolus repas. |
| Autocorrections | Activables ; défaut oui. |
| Sensibilité | 0,05–4 g/L/U ; manuel seulement. |
| Cible manuelle | 0,60–2,50 g/L ; manuel. |
| Basal maximal | 0–35 U/h ; manuel, pas de levier direct en boucle. |
| Bolus maximal | 0–25 U ; bolus utilisateur. |
## 4 Insuline active et limites
| Élément | Description |
|---|---|
| Insuline active | Bolus repas et corrections, y compris automatiques ; pas Auto basal. |
| AIT courte | Peut augmenter les corrections ; effet direct sur Auto basal non établi. |
| Plafonds | Limites automatiques internes distinctes des limites programmées. |
## 5 Actions en boucle
| Élément | Description |
|---|---|
| Objectif temporaire | 1,50 g/L ; 30 min–24 h, pas 30 min ; autocorrections arrêtées. |
| Correction | Sans glucides si dose proposée ; dose non modifiable directement. |
| Bolus repas | Safe Meal Bolus : réduction prédictive jusqu’à 0 U si risque hypo sur 4 h. Carré/duo : manuel uniquement. |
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
| Hyper nocturne | Cible ↓ ; AIT si corrections insuffisantes ; vérifier perfusion. |
| Repas | Vérifier timing, glucides, IOB et réduction Safe Meal Bolus avant ratio ↓ si sous-dosage ; ↑ si excès. |
| Hypo correction | AIT ↑ si excès confirmé. |
| Effort | Objectif temporaire 1–2 h avant si baisse attendue. |
## 8 Safe Meal Bolus
Le ratio plus agressif ne garantit pas une augmentation proportionnelle du bolus. Comparer dose théorique et délivrée ; aucune comparaison directe des ratios horaires démontrée. Ne pas utiliser de faux glucides. [FAQ fabricant](https://www.medtronic-diabetes.com/en-IE/help-center/faqs/my-bolus-amount-seems-lower-i-was-expecting-when-using-smartguardtm-feature) ; manuel SG2 pp. 196–201.
# ciq
## 1 Algorithme
| Élément | Description |
|---|---|
| Modulation | Toutes les 5 min, relative au profil basal actif ; prédiction 30 min. |
| Autocorrection | 60 % de correction calculée ; cible 1,10 g/L ; max 6 U, au plus 1/h. |
| Adaptation | DQT réelle utilisée pour les limites ; pas de basal adaptatif type OP5. |
## 2 Prérequis
| Élément | Description |
|---|---|
| Poids | 25–140 kg. |
| DQT saisie | 10–100 U/j (basal + bolus). |
| Profil complet | Basal, facteur, ratio, cible, durée ; glucides activés. |
| Activation | Profil actif, Control-IQ activé ; données capteur pour modulation. Pas de délai préalable de 48 h. |
## 3 Paramètres réglables
| Paramètre | Valeurs et rôle |
|---|---|
| Basal | 0 ou 0,1–15 U/h ; référence directe. |
| Facteur | 0,01–6 g/L/U ; boucle + bolus. |
| Ratio | 1–300 g/U ; bolus repas. |
| Cible profil | 0,70–2,50 g/L ; remplacée par 1,10 en boucle. |
| Durée action | 2–8 h hors boucle ; 5 h en boucle. |
| Limite basale | 0,2–15 U/h ; défaut 3 ; manuel. |
| Bolus max | 1–25 U ; utilisateur. |
| Profils | 6 profils, 16 segments chacun. |
## 4 Insuline active et limites
| Élément | Description |
|---|---|
| IOB | Bolus + écarts au basal programmé ; durée imposée 5 h. |
| Plafond | Calcul selon facteur, DQT réelle et IOB ; limite basale manuelle peut être dépassée. |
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
| Hyper nocturne | Vérifier Sommeil ; basal et facteur selon mécanisme. |
| Hyper repas | Ratio ↓ si sous-dosage ; timing. |
| Hypo nocturne | Basal ↓ si excès basal ; facteur ↑ si excès de correction. |
| Effort | Exercice anticipé ; autocorrections non bloquées. |
# camaps
## 1 Algorithme — mode hybride
| Élément | Description |
|---|---|
| Modèle | Prédictif individualisé ; durée interne d’action adaptative. |
| Apprentissage | Glucose, doses, bolus et repas ; poids et DQT initiale. |
| Fréquence | Horizon et cadence exacts non validés pour cette version. |
| Corrections | Pas de bolus automatiques distincts. |
## 2 Prérequis
| Élément | Description |
|---|---|
| Poids | 10–300 kg, pas 1 kg. |
| DQT initiale | 5–350 U/j, moyenne des 5 derniers jours. |
| Configuration | Cible personnalisée, calculateur de bolus, basal de secours sur pompe. |
| Activation | Application configurée, pompe et capteur appairés, données disponibles, Auto mode demandé. |
## 3 Paramètres réglables
| Paramètre | Valeurs et rôle |
|---|---|
| Cible personnalisée | 0,80–1,98 g/L ; défaut 1,04 ; segments 30 min. <0,90 déconseillé hors grossesse. |
| Poids | Entrée du modèle ; actualiser si changement. |
| Ratio / facteur | Segments 30 min ; calculateur uniquement. |
| Cible bolus | 0,80–1,98 g/L ; indépendante. |
| Glucose min. | 0,50–0,80 g/L ; calculateur. |
| Suggestion max. | 0,5–30 U, pas 0,5 U ; calculateur. |
| Durée action | 2–8 h ; IOB des bolus. |
| Basal pompe | Manuel / secours, pas de référence de modulation. |
## 4 Insuline active et limites
| Élément | Description |
|---|---|
| IOB | Bolus repas/correction ; pas basal automatisé. |
| Durée | Durée programmable distincte du modèle interne. |
| Plafond | Individualisé ; formule non publiée. |
## 5 Actions en boucle
| Élément | Description |
|---|---|
| Boost | 0–12 h ; réponse renforcée, cible conservée. |
| Ease-off | 0–24 h ; réponse prudente et cible interne relevée. |
| Effort | Ease-off 60–90 min avant selon fabricant ; anticiper si baisse attendue. |
## 5 Repas et corrections
| Élément | Description |
|---|---|
| Repas lent | Ajouter un repas : couverture progressive sur 3–4 h selon glucose ; Auto mode requis. |
| Resucrage | Déclarer traitement hypo : pas de couverture spécifique. |
| Correction | Possible sans glucides ; éviter corrections manuelles de routine et cumul. |
| Attention | Ne pas déclarer deux fois les mêmes glucides. |
## 6 Modes dégradés
| Élément | Description |
|---|---|
| Auto en attente | Capteur indisponible, liaison pompe perdue, suspension ou Bluetooth désactivé. |
| Secours | Retour au basal programmé dans environ 30 min. |
| Reprise | Automatique si cause résolue et Auto mode toujours demandé. |
## 7 Optimisation
| Situation | Levier conditionnel |
|---|---|
| Hyper nocturne | Cible ↓ si indiqué ; vérifier poids, perfusion, temps Auto. |
| Repas | Ratio ↓ si sous-dosage ; timing ; repas lent si pertinent. |
| Hypo correction | Revoir facteur, durée et cible bolus. |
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
| Hyper nocturne | Cible | Cible | Basal / facteur selon cause | Cible |
| Hyper repas | Ratio ↓ si sous-dosage ; timing | Vérifier Safe Meal Bolus avant ratio ↓ ; timing | Ratio ↓ si sous-dosage ; timing | Ratio ↓ si sous-dosage ; timing |
| Hypo après correction | Facteur ↑ si excès confirmé | AIT ↑ | Facteur ↑ si excès confirmé | Facteur ↑ si excès confirmé |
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

## CamAPS hybride / Liberty — comparaison des modes
| Paramètre | Hybride | Liberty |
|---|---|---|
| Repas en Auto mode | Bolus nécessaires | Bolus non nécessaires |
| Cible personnalisée | Directe | Directe |
| Boost / Ease-off | Disponibles | À confirmer selon version |
| Ratio / durée | Calculateur | Calculateur si bolus utilisateur |
| Sensibilité | Calculateur | Calculateur si bolus utilisateur |
| Basal programmé | Manuel / secours | Manuel / secours |
| Optimisation prandiale | Ratio et timing si sous-dosage | Analyser cible, repas et délivrance ; discuter retour hybride ou bolus ponctuel (à reconfirmer) |
| Restrictions Liberty | — | Non recommandé avant 13 ans ni pendant la grossesse ; disponibilité française à confirmer |
| Auto mode OFF | Bolus habituels | Bolus habituels |

Manuel RevAU pp. 68–69 ; disponibilité française à confirmer.
# liberty
## 1 Principe et activation
**Fully closed-loop · DT1 ≥ 13 ans**

Auto mode + Liberty : repas et collations sans comptage ni bolus obligatoire. Usage permanent ou ponctuel.

**Réglages → CamAPS Liberty** : activer, confirmer ; vidéo à la première utilisation. Badge et périodes violets dans l'application fabricant (distincts du rose corail de ce référentiel). Aucun réglage supplémentaire.

**Auto mode OFF : reprendre les bolus repas. Non recommandé avant 13 ans, pendant la grossesse ou en cas de projet de grossesse (fiche source).** Disponibilité française à confirmer.
## 2 Algorithme adaptatif
Glucose CGM + insuline administrée + besoins appris et variations horaires. Réponse accélérée aux fluctuations rapides ; limites de sécurité maintenues (documentation secondaire à reconfirmer).

**Apprentissage initial potentiellement prudent : prévoir une période d'optimisation.**

Non publié : seuil de détection des repas, estimation des glucides ou bolus prandial automatique distinct.
## 3 Repas : hybride vs Liberty
| Hybride | Liberty |
|---|---|
| Repas → comptage → bolus → automatisation | Repas → réponse automatique |

Repas habituel : aucune annonce systématique. Gros repas : bolus préprandial ponctuel individualisé si réponse insuffisante et reproductible (à reconfirmer selon version).

**Éviter les corrections tardives empiriques : risque de cumul insulinique.**
## 4 Réglages et fonctions
| Paramètre | Rôle |
|---|---|
| Cible personnalisée / horaire | Algorithme |
| Boost / Ease-off | Algorithme (disponibilité à confirmer selon version) |
| Ratio I/G | Calculateur |
| Sensibilité | Calculateur |
| Durée d'action 2–8 h | Calculateur |
| Basal programmé | Manuel / secours |

Bolus assistant et Ajouter un repas disponibles selon la fiche source ; vérifier la version. Les réglages du calculateur ne sont pas des leviers directs de Liberty.
## 5 Hypoglycémie et activité
Resucrage : Ajouter un repas → Traitement contre l'hypoglycémie. Évite la couverture insulinique spécifique de ces glucides. Vérifier la disponibilité selon version.

Ease-off : diminution de l'insuline et hausse de la cible ; 60–90 min avant activité à risque, jusqu'à 24 h. Activité régulière parfois intégrée à l'apprentissage.

Boost : augmentation de l'insuline et de la réactivité. Schémas qualitatifs ; disponibilité Liberty à reconfirmer.
## 6 Hyperglycémie et sécurité
Boost : besoins transitoirement augmentés (maladie, stress, hormones, corticoïdes).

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
| Indicateur | Hybride | Liberty |
|---|---|---|
| TIR 0,70–1,80 g/L | 70,8 % | 65,8 % |
| Bolus / jour | 3,9 | 1,5 |

Environ 600 utilisateurs, congrès 2026 : −5 points de TIR, −62 % de bolus ; pas de hausse importante du TBR rapportée. **Chiffres non vérifiés dans la communication originale ; non randomisé. CamAPS HX non extrapolable.**
## 9 Message consultation
**Moins de contraintes prandiales, sans garantie de meilleure performance glycémique.**

Comparer Liberty à l'usage réel de l'hybride, notamment en cas de bolus manqués, et non à un usage optimal théorique.

Sources : [manuel CamAPS FX FR](https://s3-eu-west-1.amazonaws.com/camdiab.user.manual/user_manual_fx_mgdl_fr_commercial.pdf), [guide de bon usage Liberty FR](https://a.storyblok.com/f/287658439214273/x/7981a07917/brochure_conseils_patient_bro_liberty_patient_fr-fr_v01_vf.pdf), [CamDiab Liberty](https://camdiab.com/liberty), documentation mylife HCP ; lancement européen 01/09/2026 rapporté dans la fiche. Disponibilité commerciale française effective à confirmer. Données de congrès non vérifiées.
