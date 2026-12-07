# locales/fr.py – Traductions françaises
LANG = {
    # Fenêtre & en-tête
    "window_title":     "Organisateur de favoris",
    "app_title":        "🔖  Organisateur de favoris",
    "app_subtitle":     "Comparer et fusionner des favoris depuis des fichiers ou des navigateurs",

    # Boutons de la barre d'outils
    "btn_open_file":    "Ouvrir un fichier",
    "btn_new_empty":    "Nouveau/Vide",
    "btn_new_empty_tip":"Créer une liste vide – collecter des favoris à partir de zéro",
    "btn_from_browser": "Depuis le navigateur  ▾",

    # Boutons centraux (info-bulles)
    "tip_delete_both":  "Supprimer les éléments/dossiers sélectionnés des deux côtés",
    "tip_undo":         "Annuler (Ctrl+Z)",
    "tip_redo":         "Rétablir (Ctrl+Y)",

    # Barre du bas
    "btn_save_left":    "💾  Enregistrer à gauche",
    "btn_save_right":   "💾  Enregistrer à droite",
    "entries":          "{n} entrées",

    # Arborescence
    "col_title":        "Titre",
    "col_url":          "URL",
    "col_status":       "Statut",
    "search_placeholder": "Rechercher …",
    "tree_tooltip":     ("Astuce : double-clic pour modifier le titre/l’URL · faites glisser des favoris "
                         "ou des dossiers d’un côté à l’autre ou pour les réorganiser d’un même côté."),

    # Barre d'état
    "status_loaded":    "✓  {n} favoris chargés depuis «{label}»",
    "status_saved":     "✓  Enregistré : {path}",
    "status_saved_fmt": "✓  Enregistré ({fmt}) : {path}",
    "fmt_firefox":      "format Firefox",
    "fmt_chromium":     "format Chromium",
    "fmt_json_plain":   "JSON simple, pas pour l’import dans Firefox",
    "status_empty_created": "✓  Liste vide créée – faites glisser ou copiez des favoris ici",
    "status_undo":      "↶  Annulé",
    "status_redo":      "↷  Rétabli",
    "status_deleted":   "🗑  {n} élément(s) supprimé(s)  ·  «↶» pour annuler",
    "status_no_selection": "Veuillez d’abord sélectionner des éléments ou des dossiers.",
    "status_no_bookmarks": "Aucun favori trouvé dans {label}.",
    "status_self_drop": "Un dossier ne peut pas être déplacé dans lui-même.",
    "status_copied":    "✓  Copié dans le presse-papiers",
    "status_sorted":    "✓  Trié",
    "status_merged":    "✓  {removed} doublons supprimés",
    "status_validation_start": "⏳  Vérification des favoris …",
    "status_validation_done":  "✓  {checked} liens vérifiés",
    "status_validation_running": "Vérification déjà en cours …",
    "status_no_bookmarks_validate": "Aucun favori à vérifier.",
    "status_moved_dead":      "✓  Lien mort déplacé",
    "status_geometry_saved":  "✓  Taille de la fenêtre enregistrée",
    "status_geometry_reset":  "✓  Taille de la fenêtre réinitialisée",
    "status_paste_empty":     "Le presse-papiers est vide.",
    "status_paste_no_url":    "Aucune URL valide dans le presse-papiers.",
    "status_pasted":          "✓  Favori collé",

    # Statut de la session
    "status_session_saved":   "✓  Session enregistrée : {path}",
    "status_session_loaded":  "✓  Session chargée : {path}",

    # Boîtes de dialogue
    "dlg_open_title":   "Ouvrir un fichier de favoris",
    "dlg_open_filter":  "Favoris (*.html *.json *.csv *.adr *.plist *.url);;Tous les fichiers (*)",
    "dlg_save_title":   "Enregistrer sous",
    "dlg_save_default": "favoris_{side}_{ts}.json",
    "dlg_save_filter":  "Firefox (*.json);;Chrome/Chromium (*.json);;JSON (*.json);;CSV (*.csv);;HTML (*.html);;Opera ADR (*.adr);;IE URL (*.url)",

    "dlg_new_empty_title": "Nouvelle liste vide",
    "dlg_new_empty_text":  ("Ce côté contient des entrées. Voulez-vous vraiment le vider et "
                            "commencer une nouvelle liste vide ?"),
    "new_file_label":   "📄  (nouveau fichier)",

    "dlg_save_empty_title": "Vide",
    "dlg_save_empty_text":  "Aucune entrée à enregistrer.",
    "dlg_chromium_hint_title": "Remarque sur Chrome, Brave et autres",
    "dlg_chromium_hint_text": (
        "Le fichier a été enregistré au format Chromium.\n\n"
        "Chrome, Brave, Edge et Vivaldi n’ont pas de fonction « restaurer » pour le JSON "
        "dans leur interface. Le fichier n’a d’effet que si vous le copiez à la place du "
        "fichier « Bookmarks » dans le dossier du profil, navigateur fermé.\n\n"
        "Sauvegardez d’abord l’ancien fichier « Bookmarks ». La somme de contrôle et les GUID "
        "ne sont pas inclus ; Chromium les recalcule au chargement. Essayez d’abord avec "
        "un profil sans importance."
    ),

    "dlg_close_title":  "Enregistrer avant de quitter ?",
    "dlg_close_text":   ("Le côté {side_label} «{base}» contient des modifications non enregistrées.\n"
                         "Enregistrer les modifications ?"),
    "dlg_close_save":   "Enregistrer …",
    "dlg_close_discard":"Ignorer",
    "dlg_close_cancel": "Annuler",
    "side_label_left":  "gauche",
    "side_label_right": "droit",

    "dlg_error_load":   "Impossible de charger le fichier :\n{err}",
    "dlg_error_browser":"Impossible de charger les favoris de {label} :\n{err}",
    "dlg_error_title":  "Erreur",

    "dlg_new_folder_title": "Créer un nouveau dossier",
    "dlg_new_folder_label": "Nom du dossier :",
    "dlg_rename_title":     "Renommer le dossier",
    "dlg_rename_label":     "Nouveau nom :",

    "dlg_duplicates_title":   "Doublons trouvés",
    "dlg_duplicates_found":   "{count} groupes de doublons trouvés.",
    "dlg_no_duplicates_title":"Aucun doublon",
    "dlg_no_duplicates_text": "Aucun favori en double trouvé.",

    "dlg_delete_dead_title":  "Supprimer le lien mort ?",
    "dlg_delete_dead_text":   "Voulez-vous vraiment supprimer le lien mort «{title}» ?",

    # Boîtes de dialogue de session
    "dlg_session_save_title": "Enregistrer la session",
    "dlg_session_save_filter":"Session de favoris (*.bmo)",
    "dlg_session_load_title": "Charger la session",
    "dlg_session_load_filter":"Session de favoris (*.bmo)",
    "dlg_error_session_save": "Impossible d’enregistrer la session :\n{err}",
    "dlg_error_session_load": "Impossible de charger la session :\n{err}",

    # Menu du navigateur
    "browser_none":     "Aucun navigateur avec des favoris trouvé",
    "browser_icon":     "🌐  {label}",

    # Noms des dossiers Firefox
    "ff_menu":          "Menu des favoris",
    "ff_toolbar":       "Barre de favoris",
    "ff_unsorted":      "Autres favoris",
    "ff_mobile":        "Favoris mobiles",
    "ff_no_name":       "(sans nom)",

    # Noms des dossiers Chromium
    "cr_toolbar":       "Barre de favoris",
    "cr_menu":          "Menu des favoris",
    "cr_other":         "Autres favoris",
    "cr_mobile":        "Favoris mobiles",

    # Export HTML
    "html_title":       "Favoris",
    "html_h1":          "Menu des favoris",

    # Erreurs JSON
    "err_json":         ("Le JSON doit être une liste d’objets de favoris "
                         "ou un fichier d’export de navigateur."),
    "err_format":       "Format de fichier non pris en charge.",

    # Menus
    "menu_language":    "Langue",
    "menu_view":        "Affichage",
    "menu_save_geometry": "Enregistrer la taille de la fenêtre",
    "menu_reset_geometry": "Réinitialiser la taille de la fenêtre",
    "menu_help":        "Aide",
    "menu_help_manual": "Manuel d’utilisation",
    "menu_about":       "À propos",

    # Menu Session
    "menu_session":           "Session",
    "menu_session_save":      "Enregistrer la session…",
    "menu_session_load":      "Charger la session…",

    # Aide / À propos
    "manual_title":     "Manuel d’utilisation – Organisateur de favoris",
    "manual_close":     "Fermer",
    "manual_text": """
<h2>Organisateur de favoris – Manuel d’utilisation</h2>

<p>Cet outil permet de charger des favoris depuis différentes sources, de les comparer, de les organiser et de les exporter dans de nombreux formats. L’interface est divisée en deux panneaux indépendants (gauche / droite) – chaque côté peut être rempli et modifié séparément.</p>

<h3>📂  Charger des favoris</h3>
<ul>
  <li><b>Ouvrir un fichier</b> – Formats pris en charge : <code>.json</code> (Chromium, nouveau Firefox, liste propre), <code>.csv</code>, <code>.html</code> (format Netscape), <code>.adr</code> (ancien Opera), <code>.plist</code> (Safari) et <code>.url</code> (Internet Explorer).</li>
  <li><b>Nouveau / Vide</b> – crée une liste vide du côté actuel.</li>
  <li><b>Depuis le navigateur ▾</b> – détecte automatiquement les navigateurs installés (Firefox, Chrome, Brave, Edge, Vivaldi, Opera, Falkon, etc.) et charge leurs favoris.</li>
</ul>

<h3>✏️  Modifier et organiser</h3>
<ul>
  <li><b>Glisser-déposer</b> – faites glisser des favoris ou des dossiers entiers avec la souris. Vous pouvez réorganiser les éléments d’un même côté ou les <i>copier</i> d’un côté à l’autre (ou les <i>déplacer</i> au sein du même côté).</li>
  <li><b>Double-clic</b> – sur un titre ou une URL pour le modifier directement dans la liste.</li>
  <li><b>Supprimer</b> – sélectionnez des éléments et cliquez sur le bouton <b>🗑</b> au centre. Ils sont supprimés des deux côtés simultanément.</li>
  <li><b>Recherche</b> – au-dessus de chaque liste, vous pouvez filtrer par titre, URL ou (en option) chemin. L’icône d’engrenage propose des options avancées comme la casse et les expressions régulières.</li>
  <li><b>Menu contextuel (clic droit)</b> – donne un accès rapide à : Ouvrir dans le navigateur, Copier, Créer/renommer un dossier, Trier (par titre/URL), Chercher/fusionner les doublons, Vérifier les favoris (contrôle des liens) et Supprimer.</li>
</ul>

<h3>🔍  Vérifier les favoris (liens morts)</h3>
<ul>
  <li><b>Vérifier un seul lien</b> – clic droit sur un favori → « Vérifier le lien ». Le code d’état HTTP apparaît dans la colonne « Statut ».</li>
  <li><b>Vérifier plusieurs liens à la fois</b> – sélectionnez plusieurs favoris (avec <b>Ctrl</b> ou <b>Maj</b>), puis clic droit → « Vérifier les liens sélectionnés ».</li>
  <li><b>Vérifier tout un côté</b> – clic droit sur une zone vide ou un dossier → « Chercher les liens morts (page) ». Une boîte de progression affiche l’état.</li>
  <li><b>Traiter les liens morts</b> – après la vérification, vous pouvez supprimer chaque lien mort ou le déplacer dans le dossier « Ungültig » via le menu contextuel.</li>
  <li>La colonne Statut affiche <b>✅ 200</b> pour un lien valide, <b>❌ 404</b> pour un lien erroné et <b>❌ Erreur</b> pour un lien inaccessible. Les lignes sont colorées.</li>
</ul>

<h3>↶  Annuler / Rétablir</h3>
<ul>
  <li>Les boutons <b>↶</b> (Annuler) et <b>↷</b> (Rétablir) au centre permettent de revenir en arrière ou d’avancer dans vos modifications.</li>
  <li>Raccourcis clavier : <b>Ctrl+Z</b> (Annuler) et <b>Ctrl+Y</b> (Rétablir).</li>
</ul>

<h3>💾  Enregistrer et exporter</h3>
<ul>
  <li>Sous chaque côté se trouve un bouton <b>« Enregistrer »</b>. Vous pouvez exporter le côté actuel en <b>Firefox (JSON)</b>, <b>Chrome/Chromium (JSON)</b>, <b>JSON simple</b>, <b>CSV</b>, <b>HTML</b> (format Netscape), <b>Opera ADR</b> ou <b>IE URL</b>.</li>
  <li>Les côtés modifiés sont signalés par un <b>●</b> devant le nom du fichier.</li>
</ul>

<h3>☑  Sélection multiple et écran tactile</h3>
<ul>
  <li>Le bouton <b>☑ Sélection multiple</b> (au centre, en bas) active le mode tactile : un appui sélectionne ou désélectionne une entrée, sans Ctrl ni Maj.</li>
  <li>Le menu <b>Sélection ▾</b> de chaque côté permet de tout sélectionner, de sélectionner le contenu des dossiers sélectionnés, d’effacer la sélection et de copier la sélection de l’autre côté.</li>
</ul>

<h3>⛶  Plein écran</h3>
<ul>
  <li>Appuyez sur <b>F11</b> pour masquer la zone d’en-tête et maximiser la fenêtre – idéal pour les grandes listes. Appuyez de nouveau sur F11 pour restaurer l’affichage.</li>
</ul>

<h3>🌐  Changer de langue</h3>
<ul>
  <li>Utilisez le menu <b>Langue</b> pour passer d’une langue à l’autre (allemand, anglais, français, italien, espagnol, portugais du Brésil). Le choix est enregistré.</li>
</ul>

<h3>🪟  Enregistrer la taille de la fenêtre</h3>
<ul>
  <li>Le menu <b>Affichage</b> propose deux actions : <b>Enregistrer la taille de la fenêtre</b> (mémorise la position et la taille actuelles) et <b>Réinitialiser la taille de la fenêtre</b> (rétablit la taille par défaut de 1300×750). La taille est enregistrée automatiquement à la fermeture de l’application.</li>
</ul>

<h3>💾  Enregistrer et charger des sessions</h3>
<ul>
  <li>Dans le menu <b>Session</b>, vous pouvez enregistrer l’état complet des deux côtés dans un fichier <b>.bmo</b> et le recharger plus tard – avec tous les dossiers, les favoris et l’historique de modification actuel.</li>
</ul>

<h3>📊  Nombre d’éléments par dossier</h3>
<ul>
  <li>À côté de chaque dossier, le nombre de favoris qu’il contient (de façon récursive, c’est-à-dire sous-dossiers inclus) est affiché entre parenthèses, p. ex. <b>📁  Projets (23)</b>. Le nombre est mis à jour automatiquement à chaque modification.</li>
</ul>

<h3>⌨️  Tous les raccourcis clavier</h3>
<table style='border-collapse:collapse; width:100%;'>
  <tr><th style='text-align:left; padding:4px 8px;'>Raccourci</th><th style='text-align:left; padding:4px 8px;'>Fonction</th></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+O</b></td><td style='padding:4px 8px;'>Ouvrir un fichier (gauche)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+Maj+O</b></td><td style='padding:4px 8px;'>Ouvrir un fichier (droite)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+S</b></td><td style='padding:4px 8px;'>Enregistrer (gauche)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+Maj+S</b></td><td style='padding:4px 8px;'>Enregistrer (droite)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+N</b></td><td style='padding:4px 8px;'>Nouveau/Vide (gauche)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+Maj+N</b></td><td style='padding:4px 8px;'>Nouveau/Vide (droite)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+B</b></td><td style='padding:4px 8px;'>Charger depuis le navigateur (gauche)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+Maj+B</b></td><td style='padding:4px 8px;'>Charger depuis le navigateur (droite)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Suppr</b></td><td style='padding:4px 8px;'>Supprimer la sélection (des deux côtés)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+F</b></td><td style='padding:4px 8px;'>Placer le focus sur le champ de recherche (côté actif)</td></tr>
  <tr><td style='padding:4px 8px;'><b>F11</b></td><td style='padding:4px 8px;'>Basculer en plein écran</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+Tab</b></td><td style='padding:4px 8px;'>Passer le focus entre l’arborescence de gauche et de droite</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+Z</b></td><td style='padding:4px 8px;'>Annuler</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+Y</b></td><td style='padding:4px 8px;'>Rétablir</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+C</b></td><td style='padding:4px 8px;'>Copier le favori sélectionné (titre + URL dans le presse-papiers)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+V</b></td><td style='padding:4px 8px;'>Coller un favori depuis le presse-papiers (attend une URL, titre facultatif)</td></tr>
</table>

<p>Pour toute question ou suggestion, utilisez la fonction « À propos » pour les coordonnées de contact (le cas échéant).</p>
""",
    "about_title":      "À propos de l’Organisateur de favoris",
    "about_text":       "<b>Organisateur de favoris</b><br>Version {version}<br><br>Un outil pour comparer et fusionner des favoris.<br>© 2026 · Open Source",

    # Menu contextuel
    "ctx_open_in_browser": "Ouvrir dans le navigateur",
    "ctx_copy":            "Copier (titre + URL)",
    "ctx_new_folder":      "Créer un nouveau dossier",
    "ctx_rename":          "Renommer",
    "ctx_sort":            "Trier",
    "ctx_sort_title_asc":  "Par titre (A→Z)",
    "ctx_sort_title_desc": "Par titre (Z→A)",
    "ctx_sort_url_asc":    "Par URL (A→Z)",
    "ctx_sort_url_desc":   "Par URL (Z→A)",
    "ctx_find_duplicates": "Chercher les doublons",
    "ctx_merge_duplicates":"Fusionner les doublons",
    "ctx_validate_item":   "Vérifier le lien",
    "ctx_validate_all":    "Chercher les liens morts (page)",
    "ctx_validate_selected": "Vérifier les liens sélectionnés",
    "ctx_delete_dead":     "Supprimer le lien mort",
    "ctx_move_dead":       "Déplacer le lien mort (vers Ungültig)",
    "ctx_delete":          "Supprimer",

    # Options de recherche
    "search_options_tip":  "Options de recherche avancées",
    "search_case_sensitive": "Respecter la casse",
    "search_regex":        "Utiliser les expressions régulières",
    "search_path":         "Rechercher dans le chemin",

    # Vérification
    "validation_progress":    "Vérification des favoris …",
    "validation_cancel":      "Annuler",
    "validation_progress_text": "{done} sur {total} vérifiés",

    # Info-bulles étendues
    "btn_open_file_tip":      "Ouvre un fichier de favoris (HTML, JSON, CSV, ADR, PLIST, URL) du côté gauche.",
    "btn_from_browser_tip":   "Détecte les navigateurs installés et charge leurs favoris du côté actuel.",
    "btn_save_left_tip":      "Enregistre le côté gauche comme fichier de favoris (JSON, CSV, HTML, ADR, URL).",
    "btn_save_right_tip":     "Enregistre le côté droit comme fichier de favoris (JSON, CSV, HTML, ADR, URL).",
    "btn_multiselect":        "☑  Sélection multiple",
    "btn_multiselect_tip":    "Mode tactile : un appui sélectionne ou désélectionne une entrée, sans Ctrl/Maj.",
    "status_multiselect_on":  "Sélection multiple activée : touchez des entrées pour les sélectionner.",
    "status_multiselect_off": "Sélection multiple désactivée.",
    "btn_selection":          "Sélection ▾",
    "btn_selection_tip":      "Tout sélectionner, sélectionner le contenu des dossiers, effacer la sélection, copier la sélection de l’autre côté.",
    "sel_all":                "Sélectionner tous les favoris",
    "sel_folder_content":     "Sélectionner le contenu des dossiers sélectionnés",
    "sel_none":               "Effacer la sélection",
    "sel_copy_other":         "Copier la sélection de l’autre côté",
    "status_sel_count":       "{n} favoris sélectionnés.",
    "status_sel_no_folder":   "Aucun dossier sélectionné.",
    "status_sel_none_marked": "Rien de sélectionné.",
    "status_sel_copied":      "{n} entrées copiées de l’autre côté.",
}
