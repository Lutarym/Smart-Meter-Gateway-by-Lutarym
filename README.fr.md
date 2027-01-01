# PPC Smart Meter Gateway (iMSys) by Lutarym

[English](README.md) · [Deutsch](README.de.md) · **Français** · [日本語](README.ja.md)

Cette intégration Home Assistant lit une **PPC Smart Meter Gateway**
(LTE SMGW) localement par son **interface HAN** et apporte les mesures de votre
compteur électrique intelligent allemand directement dans Home Assistant.

Elle lit **toutes les mesures et tous les profils d’évaluation fournis par la
passerelle**, et chacun reçoit sa propre entité Home Assistant. Il s’agit par
exemple du soutirage (OBIS `1-0:1.8.0`), de l’injection (`1-0:2.8.0`) et des
profils d’évaluation activés par l’exploitant de point de mesure. Rien n’est
présélectionné ni filtré : vous recevez tout ce que votre passerelle fournit et
décidez dans Home Assistant de ce que vous utilisez. Les mesures les plus
importantes sont actives tout de suite ; les entités de métadonnées, plus
rarement utiles, sont créées mais désactivées, et s’activent d’un clic.

Vous pouvez aussi importer après coup les **données de consommation
historiques** de votre gestionnaire de réseau, par exemple depuis le portail
client de TraveNetz AG. L’import se raccorde sans rupture aux statistiques en
cours de Home Assistant, aucune correction ultérieure n’est nécessaire.

La configuration, les entités et les messages sont disponibles en allemand,
anglais, français et japonais.

> **Compatibilité matérielle**
>
> Cette intégration a été développée et testée uniquement avec une passerelle de
> PPC (Power Plus Communications AG), telle que l’utilise par exemple TraveNetz
> AG. Comme le BSI impose, avec la directive technique
> [TR-03109-1](https://www.bsi.bund.de/dok/7614914), une interface HAN commune à
> tous les systèmes de mesure intelligents, il est bien possible que
> l’intégration fonctionne aussi avec des passerelles d’autres fabricants. Cela
> ne peut toutefois pas être garanti : la directive uniformise surtout la couche
> de transport et de sécurité (TLS, HTTP et authentification Digest), alors que
> le déroulement concret derrière l’interface web peut varier selon le fabricant
> et n’est réalisé ici que pour les appareils PPC. Si vous avez un système d’un
> autre fabricant, essayez volontiers l’intégration et [donnez-moi votre
> retour](#aide-et-contact). Je ne peux cependant pas garantir que tout
> fonctionne de façon fiable.

## Sommaire

- [Installation](#installation)
- [Configuration](#configuration)
- [Importer des données historiques (import CSV)](#importer-des-données-historiques-import-csv)
- [Protection intégrée contre les anomalies](#protection-intégrée-contre-les-anomalies)
- [Référence du service](#référence-du-service)
- [Dépannage](#dépannage)

## Installation

### Avec HACS

1. Dans HACS, sous Intégrations, ouvrez les dépôts personnalisés par le menu
   (**⋮**).
2. Saisissez l’URL de ce dépôt et choisissez la catégorie **Intégration**.
3. Installez ensuite « PPC Smart Meter Gateway (iMSys) by Lutarym ».
4. **Redémarrez ensuite complètement** Home Assistant.

### Manuelle

Copiez tout le contenu de `custom_components/lutarym_ppc_smgw/` dans le
répertoire `config/custom_components/lutarym_ppc_smgw/` de votre installation
Home Assistant, puis redémarrez Home Assistant.

## Configuration

Allez dans Paramètres, puis Appareils et services, et ajoutez-y l’intégration
« PPC Smart Meter Gateway » avec « Ajouter une intégration ». L’assistant vous
guide à travers les étapes suivantes :

1. Indiquez d’abord l’**adresse de l’hôte ou l’adresse IP** de votre passerelle.
   La valeur par défaut est `172.20.0.1` ; l’accessibilité est vérifiée sur le
   port 443.
2. Viennent ensuite les **identifiants HAN** reçus de votre exploitant de point
   de mesure.
3. Puis vous **sélectionnez les compteurs** à créer comme capteurs.
4. En option, vous pouvez aussi **sélectionner des profils d’évaluation**.
5. Enfin, vous pouvez **importer des données historiques** (voir la section
   suivante).

> **⚠️ Il vous manque des mesures comme l’injection (`2.8.0`) ? Le gestionnaire
> de réseau doit alors les activer.**
>
> Par l’interface HAN, la passerelle ne fournit que les mesures et profils
> d’évaluation que votre exploitant de point de mesure ou gestionnaire de réseau
> a activés. Souvent, seul le soutirage (`1-0:1.8.0`) est actif par défaut,
> alors que l’injection (`1-0:2.8.0`) ou d’autres valeurs manquent, même si votre
> compteur les mesure depuis longtemps. Si des valeurs attendues n’apparaissent
> pas du tout sous « Sélectionner les compteurs » ou dans les profils
> d’évaluation, cela ne vient donc pas de cette intégration, mais de l’activation
> manquante. Adressez-vous alors à votre gestionnaire de réseau et demandez
> expressément l’activation des codes OBIS voulus pour l’interface HAN (par
> exemple `1-0:2.8.0` pour l’injection). Une fois cela fait, les valeurs
> apparaissent automatiquement à l’interrogation suivante.

### Quelle est l’adresse IP de ma passerelle ?

Il n’existe malheureusement pas d’adresse HAN uniforme dans toute l’Allemagne,
car elle dépend de l’exploitant et de la configuration de la passerelle. Voici
quelques repères :

- Le **réglage d’usine des appareils PPC** est `192.168.1.200` d’après le manuel
  PPC pour les consommateurs.
- **TraveNetz AG** utilise `172.20.0.1`, qui est aussi la valeur par défaut de
  cette intégration et l’adresse avec laquelle elle a été développée et testée.
- **Chez d’autres exploitants**, l’adresse HAN figure le plus souvent dans les
  documents reçus avec les identifiants. Si DHCP est activé dans la passerelle,
  votre routeur attribue automatiquement une adresse ; vous pouvez alors la
  trouver dans la liste des clients DHCP du routeur. Sur certaines passerelles,
  le serveur DHCP est toutefois désactivé, et l’interface HAN ne répond qu’à
  l’adresse fixée par l’exploitant.

Si la valeur par défaut ne convient pas, saisissez simplement à la première
étape l’adresse IP indiquée par votre exploitant de point de mesure.

À la fin de la configuration, l’assistant affiche un récapitulatif avec le
résultat de chaque étape. L’**intervalle d’interrogation** se modifie à tout
moment dans les options de l’intégration. La valeur par défaut est de
15 minutes, ce qui correspond à l’intervalle de lecture de la passerelle ; moins
de 5 minutes n’est pas possible.

## Importer des données historiques (import CSV)

La passerelle n’est lue qu’à partir de la première configuration dans Home
Assistant ; sans import, les statistiques se limitent donc à cette période. Avec
un **import CSV**, vous ajoutez tout l’historique depuis la pose du compteur,
avec les vraies mesures de votre gestionnaire de réseau, sans estimation ni mise
à l’échelle.

### Obtenir le CSV auprès du gestionnaire de réseau

Chez TraveNetz AG (et probablement chez d’autres gestionnaires ayant un portail
semblable), vous exportez dans le portail client en ligne les consommations pour
OBIS `1-0:1.8.0` (« Energie bezogen ») dans un fichier CSV, de préférence pour
toute la période de la pose du compteur à aujourd’hui. L’export journalier et
l’export au quart d’heure sont pris en charge ; pour les tarifs dynamiques,
l’export au quart d’heure est le bon.

> **Important : le CSV doit être le plus récent possible.**
>
> Téléchargez le fichier juste avant l’import, afin qu’il aille jusqu’à la
> dernière heure disponible et ait idéalement une heure au plus. L’historique
> importé est en effet rattaché à l’index actuel de votre passerelle. S’il y a un
> grand écart entre la fin du CSV et maintenant, par exemple parce que le fichier
> date de plusieurs jours, l’historique importé et la mesure en cours ne
> s’accordent plus proprement. Procurez-vous donc d’abord un CSV frais, puis
> importez-le aussitôt.

### Format CSV attendu

L’intégration attend le format d’export du portail client TraveNetz, avec les
propriétés suivantes :

- **Encodage** UTF-8, avec ou sans BOM.
- **Séparateur** point-virgule (`;`).
- **Séparateur décimal** virgule au format allemand, par exemple `0,706622`.
- Les **deux premières lignes** sont des en-têtes et sont ignorées
  automatiquement.
- **À partir de la troisième ligne**, une ligne de données par intervalle de
  mesure avec ces colonnes :

  | Colonne | Exemple | Signification |
  |---|---|---|
  | 1 | `24.11.2025 - 00:00:00` | Début de l’intervalle à l’heure locale allemande (`DD.MM.YYYY - HH:MM:SS`) |
  | 2 | `24.11.2025 - 00:15:00` | Fin de l’intervalle, d’où résulte sa durée |
  | 3 | `0,706622` | puissance moyenne de cet intervalle en kW (virgule décimale) |
  | 4 | `kW` | Unité selon l’export |
  | 5 | `E` | Indicateur d’état du gestionnaire de réseau |

  Une ligne d’exemple de l’export au quart d’heure :

  ```
  "24.11.2025 - 00:00:00";"24.11.2025 - 00:15:00";"0,706622";"kW";"E";
  ```

Remarque importante sur la colonne 3 : elle contient la **puissance moyenne en
kW**, et non directement l’énergie, même si l’export le présente parfois de façon
un peu trompeuse. L’intégration convertit elle-même correctement cette valeur en
kWh ; vous n’avez rien à modifier dans le CSV. L’export au quart d’heure et
l’export journalier sont tous deux traités de façon fiable.

L’intégration reconnaît les intervalles manquants à un `-` à la place d’un
nombre. Si un seul intervalle manque au milieu des données, il est complété
linéairement entre les deux valeurs réelles voisines. Si des intervalles manquent
tout au début ou à la fin, donc avant la première ou après la dernière mesure
réelle, ces valeurs ne sont pas inventées. Le passage entre l’heure d’été et
l’heure d’hiver dans le fuseau Europe/Berlin est correctement pris en compte.

D’autres formats CSV, par exemple avec la virgule comme séparateur, des nombres
au format anglais ou un autre ordre de colonnes, ne sont pas pris en charge et
provoquent un message d’erreur à l’import.

### Ce qui se passe pendant l’import

Pour que l’historique importé corresponde exactement à l’index réel, l’import se
fait en trois étapes :

1. L’**index actuel** de votre passerelle est d’abord lu (OBIS `1-0:1.8.0`,
   « Energie bezogen »).
2. Cette valeur est placée sur la **dernière ligne de votre CSV**, donc sur le
   moment le plus récent du fichier.
3. À partir de là, les valeurs du CSV sont inscrites **en remontant dans le
   passé**, en retranchant la consommation heure par heure jusqu’au début du
   fichier.

Ainsi, la fin de la série importée correspond à coup sûr à l’index actuel réel,
et l’historique se poursuit sans trou dans l’enregistrement en cours.

C’est pourquoi le CSV doit être le plus frais possible : plus la dernière ligne
est proche du moment présent, plus l’historique importé correspond à l’index
réel. Si le fichier a déjà plusieurs heures ou jours, la valeur actuelle est
placée sur un moment trop ancien et la période la plus récente manque dans
l’import.

### Import pendant la configuration

À la dernière étape de l’assistant (import de données historiques), vous disposez
de deux champs. Avec le **téléversement du fichier CSV**, vous envoyez le fichier
exporté. Sous **valeur de départ (kWh)**, vous pouvez indiquer un index de départ
si votre CSV ne commence pas le jour de la pose du compteur.

Si vous laissez le téléversement vide, aucun import n’a lieu et l’intégration est
configurée normalement, sans données historiques. Sinon, l’import démarre
automatiquement après la configuration, dès que les entités existent, et annonce
le résultat par une notification dans Home Assistant.

Pour que l’historique se raccorde proprement aux statistiques en cours, le mieux
est de configurer d’abord l’intégration, d’attendre une première lecture en
direct, puis d’importer le CSV.

### Import ultérieur (installation existante)

Vous pouvez aussi lancer l’import plus tard, sans reconfigurer l’intégration.
Appelez pour cela le service `lutarym_ppc_smgw.import_history` sous Outils de
développement, Actions :

```yaml
action: lutarym_ppc_smgw.import_history
data:
  csv_path: /config/imsys_export.csv
  start_value: 0
```

Le fichier CSV doit déjà se trouver sur l’hôte Home Assistant, par exemple placé
dans le répertoire `/config/` avec le module File Editor. Adaptez le chemin et le
nom du fichier de l’exemple.

Avant le véritable import, vous pouvez le faire calculer sans risque avec
`dry_run: true`. Dans ce mode, le service détermine le résultat complet et
indique ce qu’il écrirait, c’est-à-dire le nombre de points horaires, la
répartition par mois et les valeurs de départ et de fin calculées, sans rien
écrire dans les statistiques. Vous vérifiez ainsi le format et l’ordre de
grandeur :

```yaml
action: lutarym_ppc_smgw.import_history
data:
  csv_path: /config/imsys_export.csv
  dry_run: true
```

Vous pouvez omettre `target_entity` si une seule passerelle est configurée, car
l’entité cible est alors trouvée automatiquement. Avec plusieurs passerelles,
vous devez l’indiquer, par exemple `sensor.ppc_smgw_1_8_0`.

Si vous relancez l’import, il remplace entièrement un import précédent pour la
période couverte. C’est pratique, par exemple, pour charger un CSV plus récent
contenant davantage de jours.

## Protection intégrée contre les anomalies

Pour les capteurs avec `state_class: total_increasing`, l’intégration s’appuie
sur les statistiques à long terme de Home Assistant. Celles-ci reconnaissent
automatiquement une valeur brute en baisse comme une remise à zéro et poursuivent
quand même correctement la somme. Deux mécanismes évitent que ces statistiques
reçoivent des données erronées.

Le premier est une **tolérance de connexion** dans le coordinateur : jusqu’à
trois cycles de lecture échoués de suite, l’entité ne devient pas
« indisponible » ; la dernière valeur connue reste active. C’est important, car
Home Assistant peut prendre à tort une entité brièvement indisponible pour une
remise à zéro. Ce n’est que si la panne dure que l’entité est marquée
indisponible comme d’habitude.

Le second est un **contrôle de vraisemblance**, également dans le coordinateur.
Les mesures manifestement absurdes, c’est-à-dire les valeurs négatives, les
retours en arrière ou un saut invraisemblable de plus de 20 kWh en un cycle, sont
rejetées avant d’atteindre l’entité ou les statistiques. La dernière valeur
vraisemblable reste alors en place, et la vraie valeur est reprise au prochain
cycle vraisemblable. Après un import ou un redémarrage, la valeur de référence de
ce contrôle est reconstituée à partir de l’index final importé ou du dernier état
connu, afin que même la toute première lecture soit protégée.

Pour de vrais trous dans les données, par exemple après une panne dépassant la
tolérance de connexion, l’import CSV reste la voie la plus précise, car il
utilise de vraies mesures et non une estimation.

## Référence du service

| Service | Usage | Champs principaux |
|---|---|---|
| `lutarym_ppc_smgw.import_history` | Importer des consommations historiques | `csv_path`, `start_value` |

Tous les champs de ce service sont facultatifs :

- `csv_path` indique le chemin du CSV TraveNetz sur l’hôte Home Assistant. C’est
  la voie habituelle.
- `start_value` fixe l’index de départ en kWh pour la première ligne du CSV. La
  valeur par défaut est 0.
- `target_entity` désigne l’entité cible ; elle est trouvée automatiquement s’il
  n’y a qu’une passerelle.
- `dry_run` lance un simple essai sans rien écrire. La valeur par défaut est
  `false`.
- `source_entity`, `start_date` et `monthly_kwh` servent à un import depuis une
  entité existante, avec mise à l’échelle mensuelle facultative. C’est un cas
  particulier, inutile pour l’import CSV normal.

Les descriptions complètes des champs apparaissent directement dans le
formulaire de Home Assistant sous Outils de développement, Actions.

## Dépannage

**Une mesure attendue manque, par exemple l’injection (`2.8.0`).** En règle
générale, le gestionnaire de réseau n’a pas activé cette valeur pour l’interface
HAN ; ce n’est donc pas une erreur de l’intégration. La façon de demander
l’activation est décrite dans la remarque mise en évidence de la section
[Configuration](#configuration).

**L’import CSV échoue ou signale qu’il n’y a pas de lignes exploitables.**
Vérifiez le format décrit dans la section [Format CSV
attendu](#format-csv-attendu). Les portails d’autres gestionnaires peuvent
utiliser un format d’export différent, non pris en charge.

**Plusieurs entités au nom semblable apparaissent après la configuration.** Cela
peut arriver si l’appareil a été configuré plusieurs fois. Vérifiez sous Outils
de développement, Statistiques, quelle entité est encore active, et supprimez au
besoin les anciennes avec la fonction de correction des problèmes de l’aperçu des
statistiques.

**Des erreurs de connexion figurent dans le journal (« Server disconnected »).**
Des coupures isolées et rares sont tolérées, car l’entité garde la dernière
valeur connue jusqu’à trois cycles échoués de suite. Si les problèmes persistent,
vérifiez la liaison réseau avec la passerelle et, si nécessaire, redémarrez-la
avec le bouton de redémarrage de l’intégration.

## Aide et contact

Si vous avez besoin d’aide pour la configuration, l’import CSV ou un autre
problème, contactez-moi volontiers, le plus simplement par le [suivi des tickets
de ce
dépôt](https://github.com/Lutarym/Smart-Meter-Gateway-by-Lutarym/issues). Les
retours indiquant quels exploitants et quelles passerelles fonctionnent ou non
sont particulièrement bienvenus, car ils m’aident à améliorer les indications de
compatibilité.

## Licence

GNU General Public License v3.0 (GPL-3.0), voir LICENSE.
