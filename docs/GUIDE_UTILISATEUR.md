# mPIE, guide utilisateur

Version 1.0.4 · macOS 14 ou plus · DESKTOP MAC TOOLKIT

## Présentation

mPIE est un menu circulaire qui s'ouvre sous le pointeur. Il sert à lancer des applis, à revenir à une appli ouverte, à envoyer les raccourcis de l'appli au premier plan et à piloter Apple Musique ou Spotify. Il n'a pas d'icône dans le Dock : il vit dans la barre des menus.

![Le Lanceur](img/menu-launcher-fr.png)

## Premier lancement

La fenêtre de bienvenue pose un lanceur de départ avec les applis de base de votre Mac.

- **Contrôle du Mac** : nécessaire au Contrôleur. Cliquez sur « Autoriser ».
- **Automatisation** : macOS la demande au premier usage de la télécommande.

Terminez avec « Commencer ».

### Autoriser le contrôle du Mac

Avec macOS 27.3 ou plus récent, un petit panneau affiche les étapes. Cliquez sur « Ouvrir Réglages Système » : le volet « Ignorer les protections du système et des apps » s'ouvre et le panneau reste à côté.

1. Cliquez sur +, puis sur mPIE sous « Demande récente ».
2. Choisissez « Ignorer les protections système ». « Choisir des apps » ne suffit pas : le Contrôleur n'enverrait aucun raccourci.
3. Validez chaque avertissement rouge, puis cliquez sur « Permettre d'ignorer les protections du système et des apps ».
4. Entrez votre mot de passe si macOS le demande.

Avant macOS 27.3, activez mPIE dans Réglages Système > Confidentialité et sécurité > Accessibilité. Une autorisation donnée avant la mise à jour vers macOS 27.3 reste valable.

## Ouvrir le menu

1. Maintenez ⌥ Espace, ou ⌥ et le bouton du milieu de la souris.
2. Déplacez le pointeur vers une part.
3. Relâchez pour valider. Un appui bref laisse le menu ouvert : cliquez alors sur la part.

| Geste | Effet |
| --- | --- |
| ⇥ ou molette | module suivant (⇧ ⇥ : précédent) |
| 1 à 4 | aller à un module |
| Retour | valider la part visée |
| Échap | fermer |
| Clic sur l'icône de la barre des menus | ouvrir le menu (clic droit : liste des commandes) |

## Les modules

### Lanceur

Jusqu'à 16 applis, dossiers ou fichiers, dans le sens horaire depuis le haut. Le nom de l'élément visé s'affiche au centre. Si le lanceur est vide, la validation ouvre ses réglages.

### Applis ouvertes

Les applis en cours, la plus récemment utilisée d'abord, 16 au plus. Les icônes proches du pointeur grossissent quand le cercle est chargé.

![Applis ouvertes](img/menu-switcher-fr.png)

### Contrôleur

Chaque part envoie un raccourci à l'appli que vous utilisiez. Des jeux sont fournis pour Finder, Safari, Chrome, Mail, Notes, Terminal, DaVinci Resolve, Blender, Xcode et VS Code, plus un jeu générique pour les autres applis. Sans l'autorisation de contrôler le Mac, rien n'est envoyé.

![Contrôleur sur le Finder](img/menu-controller-fr.png)

### Musique

Lecture ou pause, suivant, précédent, répétition et aléatoire, avec titre, artiste et pochette. Sans lecteur ouvert, « Lecture » lance Musique.

![Musique](img/menu-music-fr.png)

## Réglages

### Général

Icône dans la barre des menus, ouverture à l'ouverture de session, applis à exclure du module Applis ouvertes. Si l'icône est masquée, relancez mPIE depuis le Finder pour rouvrir les réglages.

![Général](img/reglages-general-fr.png)

### Déclenchement

- Raccourci global, avec ⌘, ⌥ ou ⌃ (ou une touche de fonction). ⌫ l'efface.
- Mode : Maintenir (relâcher pour valider) ou Appuyer (cliquer pour valider).
- Souris : bouton du milieu ou tout bouton trouvé par « Détecter… », avec une touche à tenir. Le clic arrive aussi à l'appli sous le pointeur, d'où l'intérêt de la touche. Si un bouton n'est pas détecté, le logiciel de la souris le capte : attribuez-lui un autre clic.
- Modules actifs (au moins un) et module montré à l'ouverture.
- Taille de 70 à 130 %, ouverture sous le pointeur ou au centre, nom au centre, son, animations.
- Un raccourci par module pour l'ouvrir directement.

![Déclenchement](img/reglages-trigger-fr.png)

### Préréglages

Des lanceurs prêts à l'emploi (essentiels macOS, vidéo, développement, bureautique, design, communication, vos applis) ne retiennent que les applis installées. « Remplacer » demande confirmation, « Ajouter » complète la liste. « Mes applis » lit `~/Applications/Applications Personnelles` et « Skyrim Tools » le dossier du même nom. L'onglet règle aussi la façon d'ouvrir le menu : clavier et souris, clavier seul, souris seule, appuyer puis cliquer.

![Préréglages](img/reglages-presets-fr.png)

### Lanceur

Ajoutez des éléments avec « Ajouter… » ou par glisser-déposer. Les flèches les déplacent dans le cercle, la croix les retire du lanceur sans toucher aux fichiers. Un fichier disparu est marqué « Introuvable ».

![Lanceur](img/reglages-launcher-fr.png)

### Contrôleur

12 actions au plus par jeu, chacune avec un nom et un raccourci. « Ajouter une appli… » crée son jeu à partir d'une copie du générique. Un jeu fourni modifié peut être rétabli, un jeu ajouté peut être retiré.

![Contrôleur](img/reglages-controller-fr.png)

### Musique et mises à jour

Le lecteur piloté est Automatique (le lecteur ouvert, de préférence celui qui joue), Musique ou Spotify. mPIE interroge les versions publiées sur GitHub au plus une fois par jour. Case de l'onglet Mises à jour cochée, la nouvelle version s'installe toute seule quand l'appli n'est pas au premier plan, puis mPIE se relance sans prendre le focus ; si vous êtes en train de vous en servir, elle vous est proposée dans une fenêtre. Décocher la case arrête la recherche.

## Dépannage

| Problème | À vérifier |
| --- | --- |
| Le Contrôleur n'agit pas | Voir « Autoriser le contrôle du Mac » |
| La télécommande n'agit pas | Confidentialité et sécurité > Automatisation |
| La souris n'ouvre rien | Onglet Déclenchement : le numéro du bouton doit s'afficher quand vous appuyez |
| L'icône a disparu | Relancez mPIE depuis le Finder |

## Données et vie privée

Le lanceur et les raccourcis sont dans `~/Library/Application Support/mPIE`. Seules la recherche de mises à jour (GitHub) et la pochette Spotify passent par Internet.

## À propos

Starbudweiser & Claude Code (Anthropic). Licence MIT, © 2026 Starbudweiser. Fourni tel quel, sans garantie. Inspiré de [Pieoneer](https://appahead.studio/apps/pieoneer/) (App ahead), sans lien avec ses auteurs. Soutien facultatif : [GitHub Sponsors](https://github.com/sponsors/starbudweiser).
