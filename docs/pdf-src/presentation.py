"""mPIE, document « Présentation » (FR | EN)."""
from socle_pdf import *

d = Doc("presentation", ("Présentation", "Overview"), "cover-presentation.jpg")
d.cover(("Un menu circulaire sous le pointeur pour lancer, changer d'appli et piloter vos applis et votre musique.",
         "A ring menu under the pointer to launch, switch and control your apps and your music."))
d.toc()

# 1 ------------------------------------------------------------------------------------------------------------------
d.opener("1", ("Pourquoi mPIE", "Why mPIE"),
         ("Le Dock est au bord de l'écran, les raccourcis s'oublient. mPIE met les deux à un geste du pointeur.",
          "The Dock sits at the edge of the screen and shortcuts get forgotten. mPIE puts both one gesture away from the pointer."),
         "why.jpg", ("Présentation", "Overview"))

d.add(title(("Présentation", "Overview"), ("Quatre modules, un cercle", "Four modules, one ring")) +
      cards([("Lanceur", "Jusqu'à 16 applis, dossiers ou fichiers, dans l'ordre que vous choisissez.",
              "Launcher", "Up to 16 apps, folders or files, in the order you choose."),
             ("Applis ouvertes", "Revenir à une appli en cours, la plus récente d'abord. Les applis indésirables s'excluent.",
              "Open apps", "Get back to a running app, most recent first. You can leave some out."),
             ("Contrôleur", "Les raccourcis de l'appli au premier plan, affichés avec leurs noms : Finder, Safari, DaVinci Resolve, Xcode et d'autres.",
              "Controller", "The frontmost app's shortcuts, shown by name: Finder, Safari, DaVinci Resolve, Xcode and more."),
             ("Musique", "Lecture, piste suivante ou précédente, répétition et aléatoire pour Apple Musique et Spotify.",
              "Music", "Playback, next or previous track, repeat and shuffle for Apple Music and Spotify.")]) +
      '<div style="height:3mm"></div>' +
      shot_side("menu-launcher", "<p>Le Lanceur ouvert, la part visée en bleu et son nom au centre.</p>",
                "<p>The Launcher open, with the targeted slice in blue and its name in the center.</p>", width="68mm"),
      ("Présentation", "Overview"))

# 2 ------------------------------------------------------------------------------------------------------------------
d.opener("2", ("Comment ça marche", "How it works"),
         ("Maintenir, viser, relâcher. Au clavier ou à la souris.", "Hold, aim, release. With the keyboard or the mouse."),
         "open.jpg", ("Fonctionnement", "How it works"), right=True)

d.add(title(("Fonctionnement", "How it works"), ("En trois gestes", "In three moves")) +
      steps([("<b>Maintenir</b> <kbd>⌥</kbd> <kbd>Espace</kbd>, ou <kbd>⌥</kbd> et le bouton du milieu.", "<b>Hold</b> <kbd>⌥</kbd> <kbd>Space</kbd>, or <kbd>⌥</kbd> and the middle button."),
             ("<b>Viser</b> une part. <kbd>⇥</kbd>, la molette ou <kbd>1</kbd> à <kbd>4</kbd> changent de module.", "<b>Aim</b> at a slice. <kbd>⇥</kbd>, the scroll wheel or <kbd>1</kbd> to <kbd>4</kbd> switch module."),
             ("<b>Relâcher</b> pour valider, <kbd>Échap</kbd> pour renoncer.", "<b>Release</b> to confirm, <kbd>Esc</kbd> to back out.")]) +
      shot_side("menu-controller", "<p>Le Contrôleur sur le Finder : chaque part dit ce qu'elle fait et quel raccourci elle envoie.</p>",
                "<p>The Controller on the Finder: each slice says what it does and which shortcut it sends.</p>", width="68mm"),
      ("Fonctionnement", "How it works"))

d.add(title(("Réglages", "Settings"), ("Prêt à l'emploi", "Ready to use")) +
      shot("reglages-presets", ("Des préréglages remplissent le lanceur avec les applis installées et règlent la façon d'ouvrir le menu.",
                                "Presets fill the launcher with installed apps and set how the menu opens."), width="112mm"),
      ("Fonctionnement", "How it works"))

# 3 ------------------------------------------------------------------------------------------------------------------
d.chapter("3", ("En bref", "At a glance"))
d.add(title(("En bref", "At a glance"), ("Fiche technique", "Facts and limits")) +
      table((["Sujet", "Détail"], ["Topic", "Detail"]),
            [(["Version", "1.0.4 · licence MIT"], ["Version", "1.0.4 · MIT license"]),
             (["Système", "macOS 14 ou plus"], ["System", "macOS 14 or later"]),
             (["Langues", "français, anglais, espagnol, italien"], ["Languages", "French, English, Spanish, Italian"]),
             (["Autorisations", "Contrôle du Mac (Contrôleur), Automatisation (Musique, Spotify)"], ["Permissions", "Control of the Mac (Controller), Automation (Music, Spotify)"]),
             (["Limites", "16 éléments par cercle, 12 actions par jeu de raccourcis"], ["Limits", "16 items per ring, 12 actions per shortcut set"])]) +
      h3(("Vie privée et origine", "Privacy and origin")) +
      bullets([("Seuls la recherche de mises à jour (GitHub) et la pochette Spotify passent par Internet.", "Only the update check (GitHub) and Spotify artwork go over the Internet."),
               ("Inspiré de Pieoneer (App ahead), sans lien avec ses auteurs ; aucun élément ni code repris.", "Inspired by Pieoneer (App ahead), with no affiliation; no asset or code taken from it.")]) +
      identity("mPIE fait partie du DESKTOP MAC TOOLKIT.", "mPIE is part of the DESKTOP MAC TOOLKIT.") +
      note(("Gratuit, fourni tel quel, sans garantie. <b>♥ Soutenir le projet</b> (facultatif) : github.com/sponsors/starbudweiser.",
            "Free, provided as is, without warranty. <b>♥ Support the project</b> (optional): github.com/sponsors/starbudweiser.")),
      ("En bref", "At a glance"))
