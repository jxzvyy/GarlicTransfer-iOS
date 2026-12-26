<h1 align="center">GarlicTransfer iOS</h1>

<p align="center">
  <strong>Gestion des sauvegardes PS5 sur iPhone et iPad.</strong><br>
  Téléchargez, classez, déchiffrez, chiffrez, réattribuez et transférez vos sauvegardes.
</p>

> [!IMPORTANT]
> **Ce dépôt est archivé.**
>
> Bonjour à tous, je me retire de la maintenance de l'adaptation de GarlicTransfer pour iOS et j'archive le dépôt. J'ai jailbreaké ma propre PS5, donc ce projet ne m'intéresse plus. Je resterai dans les parages, mais je ne compilerai ni ne publierai plus l'app iOS.
>
> Le fichier IPA final vérifié est la version **0.4.30, build 587**, issue de l'[exécution #64 d'Actions](https://github.com/jxzvyy/GarlicTransfer-iOS/actions/runs/51930207036). Vous pouvez le télécharger depuis la [préversion finale](https://github.com/jxzvyy/GarlicTransfer-iOS/releases/tag/v0.4.30-beta.1). Le fichier est signé de façon ad hoc, vous devez donc le re-signer avant de l'installer.
>
> J'ai laissé [.github/MAINTAINER_GUIDE.md](https://github.com/jxzvyy/GarlicTransfer-iOS/blob/developer/.github/MAINTAINER_GUIDE.md) sur la branche `developer` pour que n'importe qui puisse reprendre le projet. Merci pour toute l'aide et la patience. Je répondrai volontiers aux questions quand je serai là, mais je ne maintiendrai plus cette adaptation.

<p align="center">
  <a href="https://github.com/jxzvyy/GarlicTransfer-ios/releases"><img src="https://img.shields.io/github/v/release/jxzvyy/GarlicTransfer-ios?style=flat" alt="Release"></a>
  <a href="https://github.com/jxzvyy/GarlicTransfer-ios/releases"><img src="https://img.shields.io/github/downloads/jxzvyy/GarlicTransfer-ios/total?style=flat&amp;color=brightgreen" alt="Downloads"></a>
  <img src="https://img.shields.io/badge/iOS%20%2F%20iPadOS-17%2B-3478F6?style=flat" alt="iOS and iPadOS 17+">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/jxzvyy/GarlicTransfer-ios?style=flat&amp;color=blueviolet" alt="License"></a>
</p>

<p align="center">
  <a href="https://github.com/jxzvyy/GarlicTransfer-ios/releases"><img src="https://img.shields.io/badge/Download-IPA-24292f?style=for-the-badge" alt="Download IPA from Releases"></a>
  <a href="https://garlicsaves.com"><img src="https://img.shields.io/badge/GarlicSaves-Website-475569?style=for-the-badge" alt="GarlicSaves"></a>
</p>

<p align="center">
  <a href="https://altdirect.app/?url=https%3A%2F%2Fgithub.com%2Fjxzvyy%2FGarlicTransfer-ios%2Freleases%2Flatest%2Fdownload%2Fsideload-source.json&amp;r=feather"><img src="https://img.shields.io/badge/Feather-Add%20Source-3478F6?style=flat-square" alt="Add source to Feather"></a>
  <a href="https://altdirect.app/?url=https%3A%2F%2Fgithub.com%2Fjxzvyy%2FGarlicTransfer-ios%2Freleases%2Flatest%2Fdownload%2Fsideload-source.json&amp;r=sidestore"><img src="https://img.shields.io/badge/SideStore-Add%20Source-6854D9?style=flat-square" alt="Add source to SideStore"></a>
  <a href="https://altdirect.app/?url=https%3A%2F%2Fgithub.com%2Fjxzvyy%2FGarlicTransfer-ios%2Freleases%2Flatest%2Fdownload%2Fsideload-source.json&amp;r=altstore"><img src="https://img.shields.io/badge/AltStore%20Classic-Add%20Source-198754?style=flat-square" alt="Add source to AltStore Classic"></a>
  <a href="https://altdirect.app/?url=https%3A%2F%2Fgithub.com%2Fjxzvyy%2FGarlicTransfer-ios%2Freleases%2Flatest%2Fdownload%2Fsideload-source.json&amp;r=livecontainer"><img src="https://img.shields.io/badge/LiveContainer-Add%20Source-475569?style=flat-square" alt="Add source to LiveContainer"></a>
</p>

<p align="center">
  <a href="https://ko-fi.com/G3D32BVGRW"><img src="https://ko-fi.com/img/githubbutton_sm.svg" alt="Support jxzvyy on Ko-fi"></a>
</p>

<p align="center">
  <a href="#installation">Installation</a> · <a href="#features">Fonctionnalités</a> · <a href="#getting-started">Premiers pas</a> · <a href="#credits">Crédits</a>
  <br>
  <sub><a href="README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.fr.md">Français</a> · <a href="README.pt-BR.md">Português (Brasil)</a> · <a href="README.zh-CN.md">简体中文</a></sub>
</p>

<a id="features"></a>
## Fonctionnalités

| Fonctionnalité | Description |
| --- | --- |
| **Transferts PS5** | Détecter et associer votre PS5, télécharger les sauvegardes d'origine et envoyer des sauvegardes compatibles. |
| **Traitement** | Déchiffrer, chiffrer et réattribuer les sauvegardes avec des services autorisés. |
| **Bibliothèque** | Classer les sauvegardes, importer et exporter des ZIP, modifier les sauvegardes déchiffrées dans Fichiers et conserver les originaux. |
| **Comptes PSN** | Détecter les profils, enregistrer les identifiants de compte et choisir le compte de destination. |
| **ReRegion** | Préparer les sauvegardes pour différents identifiants de titre PPSA. |
| **Worker JB local (expérimental)** | Utiliser une PS5 jailbreakée compatible pour traiter les sauvegardes ou obtenir des clés de transfert. |
| **Personnalisation** | Skins, polices, apparence et mode Confidentialité. |
| **Mises à jour et activité** | Rechercher des mises à jour, gérer la file et consulter les journaux et diagnostics. |

<a id="installation"></a>
## Installation

> [!WARNING]
> **Conditions de micrologiciel et de réseau PS5**
>
> Le transfert de données PS5 fonctionne avec les micrologiciels **14.40** et **14.42**, y compris si le blocage DNS des mises à jour PlayStation est activé.
>
> Si vous utilisez un blocage DNS :
>
> - **Autorisez :** `fus01.ps5.update.playstation.net`
> - **Laissez bloqué :** `dXX01.ps5.update.playstation.net` (URL de téléchargement du micrologiciel)
>
> Ne mettez pas à jour une autre console jailbreakée utilisée comme worker uniquement pour remplir ces conditions.

### Configuration requise

- Un iPhone ou un iPad sous iOS ou iPadOS 17 ou une version ultérieure.
- Une PS5 compatible sur le même réseau local, par Wi-Fi ou Ethernet.
- Un compte GarlicSaves avec les autorisations nécessaires pour les services distants.
- Une application de signature fiable, comme [SideStore](https://sidestore.io/), [AltStore Classic](https://faq.altstore.io/altstore-classic/your-altstore) ou [Sideloadly](https://sideloadly.io/).

La console utilisée pour le transfert n'a pas besoin d'être jailbreakée. Le worker local expérimental nécessite une PS5 jailbreakée compatible.

### Installation manuelle

1. Téléchargez l'IPA depuis [Releases](https://github.com/jxzvyy/GarlicTransfer-ios/releases).
2. Signez-le et installez-le avec la méthode de signature de votre choix.
3. Ouvrez GarlicTransfer et autorisez l'accès au réseau local.

L'IPA nécessite une signature valide pour votre appareil. Lors d'une mise à jour, conservez les données de l'application pour garder vos sauvegardes et réglages.

### Sources d'installation alternative

Utilisez les boutons en haut de la page pour ajouter la source via [AltDirect](https://github.com/StikDebug/altdirect), ou copiez l'URL suivante dans une application compatible :

```text
https://github.com/jxzvyy/GarlicTransfer-ios/releases/latest/download/sideload-source.json
```

La source liste les versions stables publiées. La compatibilité avec ESign, KSign, Scarlet, LiveContainer et d'autres applications peut varier.

**AltStore PAL :** non pris en charge. Cette source est destinée à AltStore Classic et aux autres applications compatibles.

<a id="getting-started"></a>
## Premiers pas

### 1. Se connecter et autoriser

Recherchez votre PS5 ou saisissez son adresse IP. Suivez les instructions d'association de la console.

Ouvrez **Settings → Oracle** et autorisez GarlicSaves avec votre compte et le code d'approbation affiché.

Le traitement local et l'Oracle de transfert peuvent être configurés séparément.

### 2. Télécharger les sauvegardes

Ouvrez **Download Saves**, sélectionnez les sauvegardes à copier et suivez les instructions de la PS5. Terminez la session lorsque le téléchargement est achevé.

Les sauvegardes d'origine sont conservées dans la bibliothèque et accessibles par Fichiers. Vous pouvez également enregistrer des profils PSN sans télécharger les sauvegardes.

### 3. Traiter les sauvegardes

Dans **Saves**, choisissez une opération :

- **Decrypt :** déchiffrer une sauvegarde chiffrée pour la modifier.
- **Encrypt :** chiffrer une sauvegarde déchiffrée pour un compte PSN de destination.
- **Resign :** réattribuer une sauvegarde chiffrée compatible à un autre compte.

> [!TIP]
> Il est **inutile** de réattribuer une sauvegarde après l'avoir chiffrée avec votre identifiant PSN.

Importez des fichiers compatibles ou sélectionnez les sauvegardes existantes, choisissez le compte cible si nécessaire, puis démarrez la file dans **Activity**. Les sauvegardes déchiffrées sont modifiables dans Fichiers.

Les tâches GarlicSaves compatibles sont regroupées automatiquement, jusqu'à 20 sauvegardes par lot. Les tâches du worker local sont traitées séparément.

| Limites de traitement | Maximum |
| --- | --- |
| Entrée du traitement distant | 1 Gio |
| Entrée du worker JB local | 80 Mio |

Les entrées distantes supérieures à 80 Mio utilisent un envoi par blocs. Les serveurs peuvent imposer des limites inférieures.

#### File de traitement distante

La disponibilité de GarlicSaves dépend de la capacité du serveur et des droits de votre compte.

Gérez les tâches et reprenez les files interrompues dans **Activity**. Les tâches acceptées et les sauvegardes locales sont conservées pour la récupération.

### 4. Envoyer les sauvegardes

Consultez les [conditions de micrologiciel et de réseau](#installation) avant le transfert.

Ouvrez **Upload Saves** et choisissez les sauvegardes chiffrées ou réattribuées compatibles avec le compte de destination, ou les copies originales admissibles de la même session de téléchargement.

Vous pouvez également importer directement des images PS5 chiffrées ou des ZIP chiffrés (jusqu'à 80 Mio par image). L'importation directe conserve les données chiffrées, mais ne vérifie ni le compte ni le titre et ne réattribue pas les sauvegardes. Vérifiez la propriété et la compatibilité avant l'envoi.

Vérifiez le titre et le compte de destination, puis suivez les instructions de la PS5 dans **Settings → System → System Software → Data Transfer**. Gardez GarlicTransfer ouvert jusqu'à la fin du transfert.

> **Important :** un envoi peut écraser ou supprimer les sauvegardes de la console. Conservez des copies et vérifiez le résultat dans le jeu avant de supprimer les originaux.

## ReRegion

Choisissez une sauvegarde déchiffrée, un identifiant de titre PPSA et un compte de destination. L'application crée un espace de travail indépendant et programme son chiffrement tout en conservant l'original.

La méthode par défaut modifie les métadonnées de région et conserve la keystone source. Un échantillon ou une keystone de destination peut être fourni si nécessaire.

La compatibilité de ReRegion varie selon les jeux et ne garantit pas une conversion pour tous les titres.

## Fonctions expérimentales

<details>
<summary><strong>Configuration et compatibilité du worker JB local</strong></summary>

Le [worker serveur GarlicSaves](https://github.com/earthonion/garlic-worker) (`garlic-worker-ps5.elf`) n'est pas l'outil local. GarlicTransfer iOS intègre l'[outil local GarlicTransfer](https://github.com/earthonion/GarlicTransfer/tree/dad7aa1d01efaa408ffa85910e44985a1c5a0b11/poc/local_worker) (`garlic-local-worker.elf`). Charger uniquement le worker serveur ne rend pas le backend local détectable. Le worker volontaire officiel reste inchangé.

1. Lancez un chargeur ELF sur votre PS5 jailbreakée compatible.
2. Ouvrez **Configure JB Worker**, recherchez la console ou saisissez son IP et son micrologiciel, puis sélectionnez **Connect directly by IP**.
3. Activez le déploiement automatique et choisissez **Start local helper**. L'application déploie l'outil intégré lorsque la connexion au worker est refusée.
4. Relancez les diagnostics JB. Le port TCP 9023 vérifie le protocole du worker, tandis que TCP 9022 et 9024 contrôlent l'Oracle et l'arrêt.

Si TCP 9021 (ou le port du chargeur configuré) répond mais que TCP 9023 n'est pas vérifié, le chargeur est accessible, mais l'outil local correct n'est pas confirmé. Les diagnostics ne déploient pas de fichiers exécutables. Exportez le rapport avec le résultat du démarrage en cas de problème.

Le réglage **Local save processing** contrôle le déchiffrement, le chiffrement et la réattribution. **Local transfer Oracle** contrôle l'association et la dérivation des clés pour les transferts. Sa désactivation utilise GarlicSaves autorisé pour les clés tout en conservant le traitement local.

Sur le micrologiciel 5.50, le déchiffrement et la réattribution locaux sont vérifiés, ainsi que l'envoi vers une PS5 officielle à l'aide des clés GarlicSaves. La dérivation locale et le chiffrement CoW ne sont pas vérifiés. Aucun basculement distant automatique n'est effectué.

</details>

## Compatibilité et confidentialité

- Tous les modèles, micrologiciels et jeux ne sont pas vérifiés. Les fonctions expérimentales peuvent avoir des restrictions.
- Gardez l'application ouverte pendant les transferts. iOS limite son exécution en arrière-plan.
- **Privacy Mode** masque certaines données sensibles dans l'interface et les rapports, mais ne chiffre pas les sauvegardes et ne protège pas les écrans externes.
- Supprimer une sauvegarde locale ne supprime pas sa copie PS5, les fichiers exportés ni les tâches distantes.
- Les journaux d'Activity sont conservés trois heures par défaut, avec l'option **Keep Forever**. Sauvegardes, historique d'envoi et récupération de file sont gérés séparément.

[Politique de confidentialité](PRIVACY.md) · [Conditions d'utilisation](TERMS.md) · [Sécurité](SECURITY.md) · [Mentions tierces](THIRD_PARTY_NOTICES.md)

## Assistance

Signalez les problèmes sur [GitHub Issues](https://github.com/jxzvyy/GarlicTransfer-ios/issues). Indiquez la version de l'application, le système de l'appareil, le micrologiciel PS5, l'opération et les journaux expurgés pertinents.

Ne partagez pas d'identifiants, de numéros de compte ou de console ni d'adresses IP. Signalez les failles de sécurité en privé via [SECURITY.md](SECURITY.md).

<a id="credits"></a>
## Crédits

- [GarlicSaves](https://garlicsaves.com) — Service et API de traitement des sauvegardes.
- [GarlicTransfer](https://github.com/earthonion/GarlicTransfer) — Projet original d'earthonion et de ses contributeurs.
- [GarlicTransfer iOS](https://github.com/jxzvyy/GarlicTransfer-ios) — Adaptation iOS et iPadOS par jxzvyy.
- [GarlicTransfer Enhanced](https://github.com/Rival99900/GarlicTransferEnhanced) — Source d'inspiration pour le projet et la distribution.
- [ReRegion Web](https://github.com/m2k7m/re-region-web) — Inspiration du flux ReRegion.
- [PlayStation-Titles](https://github.com/andshrew/PlayStation-Titles) — Métadonnées des jeux PS5.

## Licence

GarlicTransfer iOS est distribué sous [GPL-3.0](LICENSE). Les composants intégrés conservent leurs licences et mentions. Voir [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

Les jaquettes, illustrations, logos et marques appartiennent à leurs propriétaires. GarlicTransfer iOS est un projet communautaire non officiel sans affiliation à Sony Interactive Entertainment.

<details>
<summary><strong>Compiler depuis les sources</strong></summary>

Le projet utilise SwiftUI et un paquet Swift contenant la logique partagée des protocoles, archives, comptes et files.

| Chemin | Utilisation |
| --- | --- |
| `App/` | Application iOS, transferts natifs et vues SwiftUI |
| `Sources/GarlicCore/` | Bibliothèque Swift des protocoles et du traitement |
| `Tests/GarlicCoreTests/` | Tests automatisés |
| `Scripts/` | Génération des ressources |
| `project.yml` | Projet XcodeGen |
| `.github/` | Modèles de signalement et métadonnées de contribution |

Sous macOS avec Xcode et XcodeGen compatibles :

```sh
swift test
brew install xcodegen
swift Scripts/GenerateAppIcon.swift
xcodegen generate
xcodebuild -project GarlicTransferIOS.xcodeproj -scheme GarlicTransferIOS \
  -configuration Release -sdk iphoneos -destination 'generic/platform=iOS' \
  CODE_SIGNING_ALLOWED=NO CODE_SIGNING_REQUIRED=NO ARCHS=arm64 build
```

Les scripts de compilation intègrent l'outil local sous GPL et vérifient son SHA-256. Les licences et les notices sont incluses. La commande ci-dessus compile sans signature.

L'intégration initiale place iOS aux côtés des versions ordinateur et Android. Toute modification autonome doit être examinée avant de revendiquer une synchronisation avec l'amont.

</details>
