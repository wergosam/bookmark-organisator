# locales/it.py – Traduzioni italiane
LANG = {
    # Finestra e intestazione
    "window_title":     "Organizzatore di segnalibri",
    "app_title":        "🔖  Organizzatore di segnalibri",
    "app_subtitle":     "Confronta e unisci segnalibri da file o browser",

    # Pulsanti della barra degli strumenti
    "btn_open_file":    "Apri file",
    "btn_new_empty":    "Nuovo/Vuoto",
    "btn_new_empty_tip":"Crea un elenco vuoto – raccogli i segnalibri da zero",
    "btn_from_browser": "Dal browser  ▾",

    # Pulsanti centrali (suggerimenti)
    "tip_delete_both":  "Elimina gli elementi/le cartelle selezionati su entrambi i lati",
    "tip_undo":         "Annulla (Ctrl+Z)",
    "tip_redo":         "Ripeti (Ctrl+Y)",

    # Barra inferiore
    "btn_save_left":    "💾  Salva a sinistra",
    "btn_save_right":   "💾  Salva a destra",
    "entries":          "{n} voci",

    # Albero
    "col_title":        "Titolo",
    "col_url":          "URL",
    "col_status":       "Stato",
    "search_placeholder": "Cerca …",
    "tree_tooltip":     ("Suggerimento: doppio clic per modificare titolo/URL · trascina segnalibri "
                         "o cartelle da un lato all’altro o per riordinarli all’interno dello stesso lato."),

    # Barra di stato
    "status_loaded":    "✓  {n} segnalibri caricati da «{label}»",
    "status_saved":     "✓  Salvato: {path}",
    "status_saved_fmt": "✓  Salvato ({fmt}): {path}",
    "fmt_firefox":      "formato Firefox",
    "fmt_chromium":     "formato Chromium",
    "fmt_json_plain":   "JSON semplice, non per l’importazione in Firefox",
    "status_empty_created": "✓  Elenco vuoto creato – trascina o copia qui i segnalibri",
    "status_undo":      "↶  Annullato",
    "status_redo":      "↷  Ripetuto",
    "status_deleted":   "🗑  {n} elemento/i eliminato/i  ·  «↶» per annullare",
    "status_no_selection": "Seleziona prima degli elementi o delle cartelle.",
    "status_no_bookmarks": "Nessun segnalibro trovato in {label}.",
    "status_self_drop": "Una cartella non può essere spostata in se stessa.",
    "status_copied":    "✓  Copiato negli appunti",
    "status_sorted":    "✓  Ordinato",
    "status_merged":    "✓  {removed} duplicati rimossi",
    "status_validation_start": "⏳  Controllo dei segnalibri …",
    "status_validation_done":  "✓  {checked} link controllati",
    "status_validation_running": "Controllo già in corso …",
    "status_no_bookmarks_validate": "Nessun segnalibro da controllare.",
    "status_moved_dead":      "✓  Link non funzionante spostato",
    "status_geometry_saved":  "✓  Dimensione della finestra salvata",
    "status_geometry_reset":  "✓  Dimensione della finestra ripristinata",
    "status_paste_empty":     "Gli appunti sono vuoti.",
    "status_paste_no_url":    "Nessun URL valido negli appunti.",
    "status_pasted":          "✓  Segnalibro incollato",

    # Stato della sessione
    "status_session_saved":   "✓  Sessione salvata: {path}",
    "status_session_loaded":  "✓  Sessione caricata: {path}",

    # Finestre di dialogo
    "dlg_open_title":   "Apri file di segnalibri",
    "dlg_open_filter":  "Segnalibri (*.html *.json *.csv *.adr *.plist *.url);;Tutti i file (*)",
    "dlg_save_title":   "Salva con nome",
    "dlg_save_default": "segnalibri_{side}_{ts}.json",
    "dlg_save_filter":  "Firefox (*.json);;Chrome/Chromium (*.json);;JSON (*.json);;CSV (*.csv);;HTML (*.html);;Opera ADR (*.adr);;IE URL (*.url)",

    "dlg_new_empty_title": "Nuovo elenco vuoto",
    "dlg_new_empty_text":  ("Questo lato contiene delle voci. Vuoi davvero svuotarlo e "
                            "iniziare un nuovo elenco vuoto?"),
    "new_file_label":   "📄  (nuovo file)",

    "dlg_save_empty_title": "Vuoto",
    "dlg_save_empty_text":  "Nessuna voce da salvare.",
    "dlg_chromium_hint_title": "Nota su Chrome, Brave e simili",
    "dlg_chromium_hint_text": (
        "Il file è stato salvato in formato Chromium.\n\n"
        "Chrome, Brave, Edge e Vivaldi non hanno una funzione di «ripristino» per il JSON "
        "nella loro interfaccia. Il file ha effetto solo se lo copi al posto del file "
        "«Bookmarks» nella cartella del profilo, a browser chiuso.\n\n"
        "Fai prima una copia di sicurezza del vecchio file «Bookmarks». Checksum e GUID "
        "non sono inclusi; Chromium li ricalcola al caricamento. Prova prima con "
        "un profilo non importante."
    ),

    "dlg_close_title":  "Salvare prima di uscire?",
    "dlg_close_text":   ("Il lato {side_label} «{base}» contiene modifiche non salvate.\n"
                         "Salvare le modifiche?"),
    "dlg_close_save":   "Salva …",
    "dlg_close_discard":"Scarta",
    "dlg_close_cancel": "Annulla",
    "side_label_left":  "sinistro",
    "side_label_right": "destro",

    "dlg_error_load":   "Impossibile caricare il file:\n{err}",
    "dlg_error_browser":"Impossibile caricare i segnalibri da {label}:\n{err}",
    "dlg_error_title":  "Errore",

    "dlg_new_folder_title": "Crea nuova cartella",
    "dlg_new_folder_label": "Nome della cartella:",
    "dlg_rename_title":     "Rinomina cartella",
    "dlg_rename_label":     "Nuovo nome:",

    "dlg_duplicates_title":   "Duplicati trovati",
    "dlg_duplicates_found":   "Trovati {count} gruppi di duplicati.",
    "dlg_no_duplicates_title":"Nessun duplicato",
    "dlg_no_duplicates_text": "Nessun segnalibro duplicato trovato.",

    "dlg_delete_dead_title":  "Eliminare il link non funzionante?",
    "dlg_delete_dead_text":   "Vuoi davvero eliminare il link non funzionante «{title}»?",

    # Finestre di dialogo della sessione
    "dlg_session_save_title": "Salva sessione",
    "dlg_session_save_filter":"Sessione di segnalibri (*.bmo)",
    "dlg_session_load_title": "Carica sessione",
    "dlg_session_load_filter":"Sessione di segnalibri (*.bmo)",
    "dlg_error_session_save": "Impossibile salvare la sessione:\n{err}",
    "dlg_error_session_load": "Impossibile caricare la sessione:\n{err}",

    # Menu del browser
    "browser_none":     "Nessun browser con segnalibri trovato",
    "browser_icon":     "🌐  {label}",

    # Nomi delle cartelle di Firefox
    "ff_menu":          "Menu segnalibri",
    "ff_toolbar":       "Barra dei segnalibri",
    "ff_unsorted":      "Altri segnalibri",
    "ff_mobile":        "Segnalibri da mobile",
    "ff_no_name":       "(senza nome)",

    # Nomi delle cartelle di Chromium
    "cr_toolbar":       "Barra dei segnalibri",
    "cr_menu":          "Menu segnalibri",
    "cr_other":         "Altri segnalibri",
    "cr_mobile":        "Segnalibri da mobile",

    # Esportazione HTML
    "html_title":       "Segnalibri",
    "html_h1":          "Menu segnalibri",

    # Errori JSON
    "err_json":         ("Il JSON deve essere un elenco di oggetti segnalibro "
                         "oppure un file di esportazione di un browser."),
    "err_format":       "Formato di file non supportato.",

    # Menu
    "menu_language":    "Lingua",
    "menu_view":        "Visualizza",
    "menu_save_geometry": "Salva dimensione della finestra",
    "menu_reset_geometry": "Ripristina dimensione della finestra",
    "menu_help":        "Aiuto",
    "menu_help_manual": "Manuale utente",
    "menu_about":       "Informazioni",

    # Menu Sessione
    "menu_session":           "Sessione",
    "menu_session_save":      "Salva sessione…",
    "menu_session_load":      "Carica sessione…",

    # Aiuto / Informazioni
    "manual_title":     "Manuale utente – Organizzatore di segnalibri",
    "manual_close":     "Chiudi",
    "manual_text": """
<h2>Organizzatore di segnalibri – Manuale utente</h2>

<p>Questo strumento permette di caricare segnalibri da varie fonti, confrontarli, organizzarli ed esportarli in molti formati. L’interfaccia è divisa in due pannelli indipendenti (sinistra / destra): ogni lato può essere riempito e modificato separatamente.</p>

<h3>📂  Caricare i segnalibri</h3>
<ul>
  <li><b>Apri file</b> – Formati supportati: <code>.json</code> (Chromium, nuovo Firefox, elenco proprio), <code>.csv</code>, <code>.html</code> (formato Netscape), <code>.adr</code> (vecchio Opera), <code>.plist</code> (Safari) e <code>.url</code> (Internet Explorer).</li>
  <li><b>Nuovo / Vuoto</b> – crea un elenco vuoto sul lato corrente.</li>
  <li><b>Dal browser ▾</b> – rileva automaticamente i browser installati (Firefox, Chrome, Brave, Edge, Vivaldi, Opera, Falkon ecc.) e ne carica i segnalibri.</li>
</ul>

<h3>✏️  Modificare e organizzare</h3>
<ul>
  <li><b>Trascinamento</b> – trascina segnalibri o intere cartelle con il mouse. Puoi riordinare gli elementi all’interno di un lato o <i>copiarli</i> da un lato all’altro (oppure <i>spostarli</i> all’interno dello stesso lato).</li>
  <li><b>Doppio clic</b> – su un titolo o un URL per modificarlo direttamente nell’elenco.</li>
  <li><b>Elimina</b> – seleziona gli elementi e fai clic sul pulsante <b>🗑</b> al centro. Vengono rimossi da entrambi i lati contemporaneamente.</li>
  <li><b>Ricerca</b> – sopra ogni elenco puoi filtrare per titolo, URL o (opzionalmente) percorso. L’icona a forma di ingranaggio offre opzioni avanzate come la distinzione tra maiuscole e minuscole e le espressioni regolari.</li>
  <li><b>Menu contestuale (clic destro)</b> – offre un accesso rapido a: Apri nel browser, Copia, Crea/rinomina cartella, Ordina (per titolo/URL), Trova/unisci duplicati, Controlla segnalibri (verifica dei link) ed Elimina.</li>
</ul>

<h3>🔍  Controllare i segnalibri (link non funzionanti)</h3>
<ul>
  <li><b>Controllare un singolo link</b> – clic destro su un segnalibro → «Controlla link». Il codice di stato HTTP appare nella colonna «Stato».</li>
  <li><b>Controllare più link contemporaneamente</b> – seleziona più segnalibri (con <b>Ctrl</b> o <b>Maiusc</b>), poi clic destro → «Controlla i link selezionati».</li>
  <li><b>Controllare un intero lato</b> – clic destro su uno spazio vuoto o su una cartella → «Cerca link non funzionanti (pagina)». Una finestra di avanzamento mostra lo stato.</li>
  <li><b>Gestire i link non funzionanti</b> – dopo il controllo puoi eliminare i singoli link non funzionanti o spostarli nella cartella «Ungültig» tramite il menu contestuale.</li>
  <li>La colonna Stato mostra <b>✅ 200</b> per i link validi, <b>❌ 404</b> per quelli errati e <b>❌ Errore</b> per quelli irraggiungibili. Le righe sono colorate.</li>
</ul>

<h3>↶  Annulla / Ripeti</h3>
<ul>
  <li>I pulsanti <b>↶</b> (Annulla) e <b>↷</b> (Ripeti) al centro permettono di tornare indietro o avanti tra le modifiche.</li>
  <li>Scorciatoie da tastiera: <b>Ctrl+Z</b> (Annulla) e <b>Ctrl+Y</b> (Ripeti).</li>
</ul>

<h3>💾  Salvare ed esportare</h3>
<ul>
  <li>Sotto ogni lato c’è un pulsante <b>«Salva»</b>. Puoi esportare il lato corrente come <b>Firefox (JSON)</b>, <b>Chrome/Chromium (JSON)</b>, <b>JSON semplice</b>, <b>CSV</b>, <b>HTML</b> (formato Netscape), <b>Opera ADR</b> o <b>IE URL</b>.</li>
  <li>I lati modificati sono contrassegnati da un <b>●</b> davanti al nome del file.</li>
</ul>

<h3>☑  Selezione multipla e touch</h3>
<ul>
  <li>Il pulsante <b>☑ Selezione multipla</b> (al centro, in basso) attiva la modalità touch: toccando una voce la si seleziona o deseleziona, senza Ctrl né Maiusc.</li>
  <li>Il menu <b>Selezione ▾</b> di ogni lato permette di selezionare tutto, selezionare il contenuto delle cartelle selezionate, annullare la selezione e copiare la selezione sull’altro lato.</li>
</ul>

<h3>⛶  Schermo intero</h3>
<ul>
  <li>Premi <b>F11</b> per nascondere l’area di intestazione e ingrandire la finestra – ideale per elenchi lunghi. Premi di nuovo F11 per ripristinare la vista.</li>
</ul>

<h3>🌐  Cambiare lingua</h3>
<ul>
  <li>Usa il menu <b>Lingua</b> per passare da una lingua all’altra (tedesco, inglese, francese, italiano, spagnolo, portoghese brasiliano). L’impostazione viene salvata.</li>
</ul>

<h3>🪟  Salvare la dimensione della finestra</h3>
<ul>
  <li>Il menu <b>Visualizza</b> offre due azioni: <b>Salva dimensione della finestra</b> (memorizza posizione e dimensione attuali) e <b>Ripristina dimensione della finestra</b> (ripristina la dimensione predefinita di 1300×750). La dimensione viene salvata automaticamente alla chiusura dell’applicazione.</li>
</ul>

<h3>💾  Salvare e caricare le sessioni</h3>
<ul>
  <li>Nel menu <b>Sessione</b> puoi salvare lo stato completo di entrambi i lati in un file <b>.bmo</b> e ricaricarlo in seguito – incluse tutte le cartelle, i segnalibri e la cronologia delle modifiche attuale.</li>
</ul>

<h3>📊  Conteggio per cartella</h3>
<ul>
  <li>Accanto a ogni cartella, tra parentesi, viene mostrato il numero di segnalibri contenuti (in modo ricorsivo, cioè incluse tutte le sottocartelle), ad es. <b>📁  Progetti (23)</b>. Il conteggio viene aggiornato automaticamente a ogni modifica.</li>
</ul>

<h3>⌨️  Tutte le scorciatoie da tastiera</h3>
<table style='border-collapse:collapse; width:100%;'>
  <tr><th style='text-align:left; padding:4px 8px;'>Scorciatoia</th><th style='text-align:left; padding:4px 8px;'>Funzione</th></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+O</b></td><td style='padding:4px 8px;'>Apri file (sinistra)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+Maiusc+O</b></td><td style='padding:4px 8px;'>Apri file (destra)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+S</b></td><td style='padding:4px 8px;'>Salva (sinistra)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+Maiusc+S</b></td><td style='padding:4px 8px;'>Salva (destra)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+N</b></td><td style='padding:4px 8px;'>Nuovo/Vuoto (sinistra)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+Maiusc+N</b></td><td style='padding:4px 8px;'>Nuovo/Vuoto (destra)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+B</b></td><td style='padding:4px 8px;'>Carica dal browser (sinistra)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+Maiusc+B</b></td><td style='padding:4px 8px;'>Carica dal browser (destra)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Canc</b></td><td style='padding:4px 8px;'>Elimina la selezione (su entrambi i lati)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+F</b></td><td style='padding:4px 8px;'>Sposta il focus sul campo di ricerca (lato attivo)</td></tr>
  <tr><td style='padding:4px 8px;'><b>F11</b></td><td style='padding:4px 8px;'>Attiva/disattiva lo schermo intero</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+Tab</b></td><td style='padding:4px 8px;'>Passa il focus tra l’albero sinistro e destro</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+Z</b></td><td style='padding:4px 8px;'>Annulla</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+Y</b></td><td style='padding:4px 8px;'>Ripeti</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+C</b></td><td style='padding:4px 8px;'>Copia il segnalibro selezionato (titolo + URL negli appunti)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+V</b></td><td style='padding:4px 8px;'>Incolla un segnalibro dagli appunti (richiede un URL, titolo facoltativo)</td></tr>
</table>

<p>Per domande o suggerimenti, usa la funzione «Informazioni» per i dati di contatto (se presenti).</p>
""",
    "about_title":      "Informazioni su Organizzatore di segnalibri",
    "about_text":       "<b>Organizzatore di segnalibri</b><br>Versione {version}<br><br>Uno strumento per confrontare e unire segnalibri.<br>© 2026 · Open Source",

    # Menu contestuale
    "ctx_open_in_browser": "Apri nel browser",
    "ctx_copy":            "Copia (titolo + URL)",
    "ctx_new_folder":      "Crea nuova cartella",
    "ctx_rename":          "Rinomina",
    "ctx_sort":            "Ordina",
    "ctx_sort_title_asc":  "Per titolo (A→Z)",
    "ctx_sort_title_desc": "Per titolo (Z→A)",
    "ctx_sort_url_asc":    "Per URL (A→Z)",
    "ctx_sort_url_desc":   "Per URL (Z→A)",
    "ctx_find_duplicates": "Trova duplicati",
    "ctx_merge_duplicates":"Unisci duplicati",
    "ctx_validate_item":   "Controlla link",
    "ctx_validate_all":    "Cerca link non funzionanti (pagina)",
    "ctx_validate_selected": "Controlla i link selezionati",
    "ctx_delete_dead":     "Elimina link non funzionante",
    "ctx_move_dead":       "Sposta link non funzionante (in Ungültig)",
    "ctx_delete":          "Elimina",

    # Opzioni di ricerca
    "search_options_tip":  "Opzioni di ricerca avanzate",
    "search_case_sensitive": "Distingui maiuscole/minuscole",
    "search_regex":        "Usa espressioni regolari",
    "search_path":         "Cerca nel percorso",

    # Controllo
    "validation_progress":    "Controllo dei segnalibri …",
    "validation_cancel":      "Annulla",
    "validation_progress_text": "{done} di {total} controllati",

    # Suggerimenti estesi
    "btn_open_file_tip":      "Apre un file di segnalibri (HTML, JSON, CSV, ADR, PLIST, URL) sul lato sinistro.",
    "btn_from_browser_tip":   "Rileva i browser installati e ne carica i segnalibri sul lato corrente.",
    "btn_save_left_tip":      "Salva il lato sinistro come file di segnalibri (JSON, CSV, HTML, ADR, URL).",
    "btn_save_right_tip":     "Salva il lato destro come file di segnalibri (JSON, CSV, HTML, ADR, URL).",
    "btn_multiselect":        "☑  Selezione multipla",
    "btn_multiselect_tip":    "Modalità touch: toccando una voce la si seleziona o deseleziona, senza Ctrl/Maiusc.",
    "status_multiselect_on":  "Selezione multipla attiva: tocca le voci per selezionarle.",
    "status_multiselect_off": "Selezione multipla disattivata.",
    "btn_selection":          "Selezione ▾",
    "btn_selection_tip":      "Seleziona tutto, seleziona il contenuto delle cartelle, annulla la selezione, copia la selezione sull’altro lato.",
    "sel_all":                "Seleziona tutti i segnalibri",
    "sel_folder_content":     "Seleziona il contenuto delle cartelle selezionate",
    "sel_none":               "Annulla la selezione",
    "sel_copy_other":         "Copia la selezione sull’altro lato",
    "status_sel_count":       "{n} segnalibri selezionati.",
    "status_sel_no_folder":   "Nessuna cartella selezionata.",
    "status_sel_none_marked": "Nulla di selezionato.",
    "status_sel_copied":      "{n} voci copiate sull’altro lato.",
}
