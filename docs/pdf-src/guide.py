"""mPIE, document « Guide d'utilisation » (FR | EN)."""
from socle_pdf import *

d = Doc("guide", ("Guide d'utilisation", "User Guide"), "cover-guide.jpg")
d.cover(("Ouvrir le menu, choisir une part, et régler les quatre modules à votre façon.",
         "Open the menu, pick a slice, and set up the four modules your way."))
d.toc()

# 1 ------------------------------------------------------------------------------------------------------------------
d.opener("1", ("Démarrer", "Getting started"),
         ("Au premier lancement, mPIE pose un lanceur de départ avec les applis de base de votre Mac.",
          "On first launch, mPIE sets up a starter launcher with the basic apps on your Mac."),
         "open.jpg", ("Démarrage", "Getting started"))

d.add(title(("Démarrage", "Getting started"), ("Premier lancement", "First launch")) +
      shot_side("accueil",
                "<p>mPIE n'a pas d'icône dans le Dock : il vit dans la barre des menus.</p><p><b>Contrôle du Mac</b> : nécessaire au Contrôleur pour envoyer des raccourcis aux autres applis. Cliquez sur « Autoriser » et suivez les étapes affichées.</p><p><b>Automatisation</b> : macOS la demande au premier usage de la télécommande (Musique, Spotify).</p><p>Terminez avec « Commencer ».</p>",
                "<p>mPIE has no Dock icon: it lives in the menu bar.</p><p><b>Control of the Mac</b>: the Controller needs it to send shortcuts to other apps. Click “Allow” and follow the steps on screen.</p><p><b>Automation</b>: macOS asks for it the first time you use the remote (Music, Spotify).</p><p>Finish with “Start”.</p>",
                width="66mm") +
      note(("Vous avez macOS 14 ou plus récent ? C'est tout ce qu'il faut.", "macOS 14 or later is all you need.")),
      ("Démarrage", "Getting started"))

d.add(title(("Ouvrir le menu", "Opening the menu"), ("Viser puis relâcher", "Aim, then release")) +
      steps([("<b>Ouvrir.</b> Maintenez <kbd>⌥</kbd> <kbd>Espace</kbd>, ou <kbd>⌥</kbd> et le bouton du milieu. Le cercle apparaît sous le pointeur.",
              "<b>Open.</b> Hold <kbd>⌥</kbd> <kbd>Space</kbd>, or <kbd>⌥</kbd> and the middle button. The ring appears under the pointer."),
             ("<b>Viser.</b> Déplacez le pointeur vers une part. La part visée s'allume.",
              "<b>Aim.</b> Move the pointer toward a slice. The targeted slice lights up."),
             ("<b>Valider.</b> Relâchez la touche ou le bouton. Un appui bref laisse le menu ouvert : cliquez alors sur la part.",
              "<b>Confirm.</b> Release the key or button. A quick press keeps the menu open: then click the slice.")]) +
      table((["Geste", "Effet"], ["Action", "Result"]),
            [(["<kbd>⇥</kbd> ou molette", "module suivant (<kbd>⇧</kbd> <kbd>⇥</kbd> : précédent)"], ["<kbd>⇥</kbd> or scroll wheel", "next module (<kbd>⇧</kbd> <kbd>⇥</kbd>: previous)"]),
             (["<kbd>1</kbd> à <kbd>4</kbd>", "aller à un module"], ["<kbd>1</kbd> to <kbd>4</kbd>", "jump to a module"]),
             (["<kbd>Retour</kbd>", "valider la part visée"], ["<kbd>Return</kbd>", "confirm the targeted slice"]),
             (["<kbd>Échap</kbd>", "fermer sans rien faire"], ["<kbd>Esc</kbd>", "close without doing anything"]),
             (["Clic sur l'icône de la barre", "ouvrir le menu (clic droit : liste des commandes)"], ["Click the menu bar icon", "open the menu (right-click: command list)"])]),
      ("Ouverture", "Opening"))

# 2 ------------------------------------------------------------------------------------------------------------------
d.opener("2", ("Les quatre modules", "The four modules"),
         ("Lanceur, Applis ouvertes, Contrôleur et Musique partagent le même cercle.",
          "Launcher, Open apps, Controller and Music share the same ring."),
         "modules.jpg", ("Modules", "Modules"), right=True)

d.add(title(("Lanceur", "Launcher"), ("Applis, dossiers, fichiers", "Apps, folders, files")) +
      shot_side("menu-launcher",
                "<p>Jusqu'à 16 éléments, rangés dans le sens horaire depuis le haut. Le nom de l'élément visé s'affiche au centre.</p><p>Relâchez pour l'ouvrir. Si le lanceur est vide, la validation ouvre ses réglages.</p>",
                "<p>Up to 16 items, ordered clockwise from the top. The name of the targeted item shows in the center.</p><p>Release to open it. If the launcher is empty, confirming opens its settings.</p>",
                width="68mm") +
      h3(("Applis ouvertes", "Open apps")) +
      shot_side("menu-switcher",
                "<p>Les applis en cours, la plus récemment utilisée d'abord (16 au plus). Les icônes proches du pointeur grossissent quand le cercle est chargé.</p>",
                "<p>Running apps, most recently used first (16 at most). Icons near the pointer grow when the ring is crowded.</p>",
                width="62mm"),
      ("Modules", "Modules"))

d.add(title(("Contrôleur", "Controller"), ("Les raccourcis de l'appli au premier plan", "Shortcuts for the frontmost app")) +
      shot_side("menu-controller",
                "<p>Chaque part envoie un raccourci clavier à l'appli que vous utilisiez. Le centre montre son icône et le nombre d'actions.</p><p>Sans l'autorisation de contrôler le Mac, rien n'est envoyé.</p>",
                "<p>Each slice sends a keyboard shortcut to the app you were using. The center shows its icon and the number of actions.</p><p>Without permission to control the Mac, nothing is sent.</p>",
                width="68mm") +
      h3(("Musique", "Music")) +
      shot_side("menu-music",
                "<p>Lecture ou pause, suivant, précédent, répétition et aléatoire pour Apple Musique et Spotify, avec titre, artiste et pochette.</p><p>Sans lecteur ouvert, « Lecture » lance Musique.</p>",
                "<p>Play or pause, next, previous, repeat and shuffle for Apple Music and Spotify, with title, artist and artwork.</p><p>With no player open, “Play” launches Music.</p>",
                width="58mm"),
      ("Modules", "Modules"))

# 3 ------------------------------------------------------------------------------------------------------------------
d.opener("3", ("Réglages", "Settings"),
         ("Sept onglets : Général, Déclenchement, Préréglages, Lanceur, Contrôleur, Musique, Mises à jour.",
          "Seven tabs: General, Trigger, Presets, Launcher, Controller, Music, Updates."),
         "settings.jpg", ("Réglages", "Settings"))

d.add(title(("Réglages", "Settings"), ("Général", "General")) +
      shot("reglages-general", ("Icône de barre des menus, ouverture de session et applis à exclure des Applis ouvertes.",
                                "Menu bar icon, launch at login and apps to leave out of Open apps.")) +
      bullets([("Icône masquée : relancez mPIE depuis le Finder pour rouvrir les réglages.", "With the icon hidden, relaunch mPIE from the Finder to reopen settings."),
               ("Décochez une appli pour ne plus la voir dans le cercle.", "Untick an app to keep it out of the ring.")]),
      ("Réglages", "Settings"))

d.add(title(("Réglages", "Settings"), ("Déclenchement", "Trigger")) +
      shot("reglages-trigger", ("Raccourci, souris, modules actifs, apparence et raccourcis par module.",
                                "Shortcut, mouse, active modules, appearance and per-module shortcuts."), width="112mm"),
      ("Réglages", "Settings"))

d.add(title(("Déclenchement", "Trigger"), ("Ce que chaque réglage change", "What each setting changes")) +
      table((["Réglage", "Comportement"], ["Setting", "Behavior"]),
            [(["Ouvrir le menu", "raccourci global, avec <kbd>⌘</kbd>, <kbd>⌥</kbd> ou <kbd>⌃</kbd> (ou une touche de fonction) ; <kbd>⌫</kbd> l'efface"], ["Open the menu", "global shortcut with <kbd>⌘</kbd>, <kbd>⌥</kbd> or <kbd>⌃</kbd> (or a function key); <kbd>⌫</kbd> clears it"]),
             (["Mode", "Maintenir (relâcher pour valider) ou Appuyer (cliquer pour valider)"], ["Mode", "Hold (release to confirm) or Tap (click to confirm)"]),
             (["Souris", "bouton du milieu, ou tout bouton trouvé par « Détecter… », avec une touche à tenir"], ["Mouse", "middle button, or any button found by “Detect…”, with a key to hold"]),
             (["Modules", "activer ou couper chacun (un reste toujours actif) et choisir celui d'ouverture"], ["Modules", "turn each on or off (one always stays on) and pick the one shown on open"]),
             (["Apparence", "taille de 70 à 130 %, sous le pointeur ou au centre, nom au centre, son, animations"], ["Appearance", "size from 70 to 130%, under the pointer or centered, name in the center, sound, animations"]),
             (["Raccourcis par module", "ouvrir directement un module"], ["Shortcuts per module", "open a module directly"])]) +
      note(("Le clic de la souris est aussi reçu par l'appli sous le pointeur. Garder une touche à tenir évite les clics parasites. Si le bouton n'est pas détecté, le logiciel de la souris le capte : attribuez-lui un autre clic.",
            "The mouse click also reaches the app under the pointer. A key to hold avoids stray clicks. If a button is not detected, your mouse software is capturing it: assign it another click.")),
      ("Réglages", "Settings"))

d.add(title(("Réglages", "Settings"), ("Préréglages", "Presets")) +
      shot("reglages-presets", ("Lanceurs tout prêts et façons d'ouvrir le menu. Le nombre d'applis dépend de ce qui est installé.",
                                "Ready-made launchers and ways to open the menu. App counts depend on what is installed."), width="96mm") +
      bullets([("« Remplacer » écrase le lanceur après confirmation ; « Ajouter » complète la liste. Aucun fichier n'est modifié.", "“Replace” overwrites the launcher after a confirmation; “Add” extends the list. No file is changed."),
               ("« Mes applis » lit <code>~/Applications/Applications Personnelles</code> et « Skyrim Tools » le dossier du même nom.", "“My apps” reads <code>~/Applications/Applications Personnelles</code> and “Skyrim Tools” the folder of the same name.")]),
      ("Réglages", "Settings"))

d.add(title(("Réglages", "Settings"), ("Lanceur", "Launcher")) +
      shot("reglages-launcher", ("Les éléments dans l'ordre du cercle.", "Items in ring order.")) +
      bullets([("Ajoutez avec « Ajouter… » ou glissez des applis, dossiers ou fichiers dans la fenêtre.", "Add with “Add…” or drag apps, folders or files into the window."),
               ("Les flèches déplacent un élément dans le cercle, la croix le retire du lanceur sans toucher au fichier.", "The arrows move an item around the ring; the cross removes it from the launcher and leaves the file alone."),
               ("Un élément dont le fichier a disparu est marqué « Introuvable ».", "An item whose file is gone is marked “Not found”.")]),
      ("Réglages", "Settings"))

d.add(title(("Réglages", "Settings"), ("Contrôleur", "Controller")) +
      shot("reglages-controller", ("Le jeu générique, utilisé par les applis sans jeu dédié.", "The generic set, used by apps without their own."), width="108mm") +
      bullets([("12 actions au plus par jeu : un nom et un raccourci.", "Up to 12 actions per set: a name and a shortcut."),
               ("« Ajouter une appli… » crée son jeu à partir d'une copie du générique.", "“Add an app…” creates its set from a copy of the generic one."),
               ("Un jeu modifié peut être rétabli ; un jeu ajouté peut être retiré.", "A changed set can be reset; an added set can be removed.")]),
      ("Réglages", "Settings"))

d.add(title(("Contrôleur", "Controller"), ("Jeux fournis", "Built-in sets")) +
      table((["Appli", "Actions"], ["App", "Actions"]),
            [(["Toutes les autres", "nouveau, fermer la fenêtre, réduire, plein écran, rechercher, réglages"], ["All other apps", "new, close window, minimize, full screen, find, settings"]),
             (["Finder", "vue en liste, aller à, téléchargements, nouveau dossier, vider la corbeille, options"], ["Finder", "list view, go to, downloads, new folder, empty Trash, view options"]),
             (["Safari", "nouvel onglet, fermer, rouvrir, recharger, barre latérale, navigation privée"], ["Safari", "new tab, close, reopen, reload, sidebar, private window"]),
             (["Chrome", "nouvel onglet, fermer, rouvrir, recharger, outils de développement, navigation privée"], ["Chrome", "new tab, close, reopen, reload, developer tools, incognito"]),
             (["Mail", "nouveau message, répondre, répondre à tous, transférer, archiver, relever"], ["Mail", "new message, reply, reply all, forward, archive, get mail"]),
             (["Notes", "nouvelle note, nouveau dossier, liste de contrôle, gras, rechercher"], ["Notes", "new note, new folder, checklist, bold, find"]),
             (["Terminal", "nouvel onglet, nouvelle fenêtre, effacer, fermer l'onglet, diviser"], ["Terminal", "new tab, new window, clear, close tab, split"]),
             (["DaVinci Resolve", "lame, suppression avec décalage, repère, magnétisme, annuler, rétablir"], ["DaVinci Resolve", "blade, ripple delete, marker, snapping, undo, redo"]),
             (["Blender", "mode édition, rendu, enregistrer, annuler, rétablir"], ["Blender", "edit mode, render, save, undo, redo"]),
             (["Xcode", "compiler, lancer, tester, nettoyer, ouverture rapide, enregistrer"], ["Xcode", "build, run, test, clean, quick open, save"]),
             (["VS Code", "palette, ouverture rapide, panneau, barre latérale, recherche, tout enregistrer"], ["VS Code", "command palette, quick open, panel, sidebar, search, save all"])]),
      ("Réglages", "Settings"))

d.add(title(("Réglages", "Settings"), ("Musique et mises à jour", "Music and updates")) +
      shot("reglages-music", ("Automatique : le lecteur ouvert, de préférence celui qui joue.", "Automatic: the open player, preferably the one playing."), width="112mm") +
      shot("reglages-updates", ("La case des mises à jour et la recherche manuelle.", "The update checkbox and the manual check."), width="112mm") +
      note(("Recherche sur GitHub au plus une fois par jour. Case cochée, la nouvelle version s'installe quand mPIE n'est pas au premier plan et l'appli se relance sans prendre le focus ; sinon une fenêtre la propose. Décocher la case arrête la recherche.",
            "GitHub is checked at most once a day. With the box ticked, a new version installs when mPIE is not in the foreground and the app relaunches without taking focus; otherwise a window offers it. Unticking the box stops the check.")),
      ("Réglages", "Settings"))

d.chapter("4", ("Dépannage et données", "Troubleshooting and data"))
d.add(title(("Dépannage", "Troubleshooting"), ("Si quelque chose coince", "If something goes wrong")) +
      table((["Problème", "À vérifier"], ["Problem", "Check"]),
            [(["Le Contrôleur n'agit pas", "Réglages de mPIE, page Contrôleur : cliquez sur « Autoriser »"], ["The Controller does nothing", "mPIE settings, Controller page: click “Allow”"]),
             (["La télécommande n'agit pas", "Confidentialité et sécurité > Automatisation : Musique ou Spotify autorisés"], ["The remote does nothing", "Privacy & Security > Automation: Music or Spotify allowed"]),
             (["La souris n'ouvre rien", "onglet Déclenchement : appuyez sur le bouton, son numéro doit s'afficher"], ["The mouse opens nothing", "Trigger tab: press the button, its number should appear"]),
             (["L'icône a disparu", "relancez mPIE depuis le Finder"], ["The icon is gone", "relaunch mPIE from the Finder"])]) +
      h3(("Données et vie privée", "Data and privacy")) +
      bullets([("Lanceur et raccourcis : <code>~/Library/Application Support/mPIE</code>.", "Launcher and shortcuts: <code>~/Library/Application Support/mPIE</code>."),
               ("Seuls la recherche de mises à jour (GitHub) et la pochette Spotify passent par Internet.", "Only the update check (GitHub) and Spotify artwork go over the Internet.")]) +
      identity("mPIE fait partie du DESKTOP MAC TOOLKIT. Licence MIT, fourni tel quel, sans garantie.",
               "mPIE is part of the DESKTOP MAC TOOLKIT. MIT license, provided as is, without warranty."),
      ("Dépannage", "Troubleshooting"))
