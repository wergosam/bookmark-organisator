# locales/es.py – Traducciones al español
LANG = {
    # Ventana y encabezado
    "window_title":     "Organizador de marcadores",
    "app_title":        "🔖  Organizador de marcadores",
    "app_subtitle":     "Compara y combina marcadores de archivos o navegadores",

    # Botones de la barra de herramientas
    "btn_open_file":    "Abrir archivo",
    "btn_new_empty":    "Nuevo/Vacío",
    "btn_new_empty_tip":"Crear una lista vacía: reunir marcadores desde cero",
    "btn_from_browser": "Desde el navegador  ▾",

    # Botones centrales (sugerencias)
    "tip_delete_both":  "Eliminar los elementos/carpetas seleccionados en ambos lados",
    "tip_undo":         "Deshacer (Ctrl+Z)",
    "tip_redo":         "Rehacer (Ctrl+Y)",

    # Barra inferior
    "btn_save_left":    "💾  Guardar izquierda",
    "btn_save_right":   "💾  Guardar derecha",
    "entries":          "{n} entradas",

    # Árbol
    "col_title":        "Título",
    "col_url":          "URL",
    "col_status":       "Estado",
    "search_placeholder": "Buscar …",
    "tree_tooltip":     ("Consejo: doble clic para editar el título/la URL · arrastra marcadores "
                         "o carpetas entre los lados o para reordenarlos dentro de un lado."),

    # Barra de estado
    "status_loaded":    "✓  {n} marcadores cargados desde «{label}»",
    "status_saved":     "✓  Guardado: {path}",
    "status_saved_fmt": "✓  Guardado ({fmt}): {path}",
    "fmt_firefox":      "formato Firefox",
    "fmt_chromium":     "formato Chromium",
    "fmt_json_plain":   "JSON simple, no para importar en Firefox",
    "status_empty_created": "✓  Lista vacía creada: arrastra o copia marcadores aquí",
    "status_undo":      "↶  Deshecho",
    "status_redo":      "↷  Rehecho",
    "status_deleted":   "🗑  {n} elemento(s) eliminado(s)  ·  «↶» para deshacer",
    "status_no_selection": "Selecciona primero elementos o carpetas.",
    "status_no_bookmarks": "No se encontraron marcadores en {label}.",
    "status_self_drop": "Una carpeta no se puede mover dentro de sí misma.",
    "status_copied":    "✓  Copiado al portapapeles",
    "status_sorted":    "✓  Ordenado",
    "status_merged":    "✓  {removed} duplicados eliminados",
    "status_validation_start": "⏳  Comprobando marcadores …",
    "status_validation_done":  "✓  {checked} enlaces comprobados",
    "status_validation_running": "La comprobación ya está en curso …",
    "status_no_bookmarks_validate": "No hay marcadores que comprobar.",
    "status_moved_dead":      "✓  Enlace roto movido",
    "status_geometry_saved":  "✓  Tamaño de ventana guardado",
    "status_geometry_reset":  "✓  Tamaño de ventana restablecido",
    "status_paste_empty":     "El portapapeles está vacío.",
    "status_paste_no_url":    "No hay ninguna URL válida en el portapapeles.",
    "status_pasted":          "✓  Marcador pegado",

    # Estado de la sesión
    "status_session_saved":   "✓  Sesión guardada: {path}",
    "status_session_loaded":  "✓  Sesión cargada: {path}",

    # Cuadros de diálogo
    "dlg_open_title":   "Abrir archivo de marcadores",
    "dlg_open_filter":  "Marcadores (*.html *.json *.csv *.adr *.plist *.url);;Todos los archivos (*)",
    "dlg_save_title":   "Guardar como",
    "dlg_save_default": "marcadores_{side}_{ts}.json",
    "dlg_save_filter":  "Firefox (*.json);;Chrome/Chromium (*.json);;JSON (*.json);;CSV (*.csv);;HTML (*.html);;Opera ADR (*.adr);;IE URL (*.url)",

    "dlg_new_empty_title": "Nueva lista vacía",
    "dlg_new_empty_text":  ("Este lado contiene entradas. ¿Seguro que quieres vaciarlo y "
                            "empezar una lista nueva y vacía?"),
    "new_file_label":   "📄  (archivo nuevo)",

    "dlg_save_empty_title": "Vacío",
    "dlg_save_empty_text":  "No hay entradas que guardar.",
    "dlg_chromium_hint_title": "Aviso sobre Chrome, Brave y similares",
    "dlg_chromium_hint_text": (
        "El archivo se guardó en formato Chromium.\n\n"
        "Chrome, Brave, Edge y Vivaldi no tienen una función de «restaurar» para JSON "
        "en su interfaz. El archivo solo surte efecto si lo copias sobre el archivo "
        "«Bookmarks» de la carpeta del perfil con el navegador cerrado.\n\n"
        "Haz antes una copia de seguridad del archivo «Bookmarks» anterior. La suma de "
        "comprobación y los GUID no están incluidos; Chromium los recalcula al cargar. "
        "Pruébalo primero con un perfil sin importancia."
    ),

    "dlg_close_title":  "¿Guardar antes de salir?",
    "dlg_close_text":   ("El lado {side_label} «{base}» tiene cambios sin guardar.\n"
                         "¿Guardar los cambios?"),
    "dlg_close_save":   "Guardar …",
    "dlg_close_discard":"Descartar",
    "dlg_close_cancel": "Cancelar",
    "side_label_left":  "izquierdo",
    "side_label_right": "derecho",

    "dlg_error_load":   "No se pudo cargar el archivo:\n{err}",
    "dlg_error_browser":"No se pudieron cargar los marcadores de {label}:\n{err}",
    "dlg_error_title":  "Error",

    "dlg_new_folder_title": "Crear carpeta nueva",
    "dlg_new_folder_label": "Nombre de la carpeta:",
    "dlg_rename_title":     "Renombrar carpeta",
    "dlg_rename_label":     "Nombre nuevo:",

    "dlg_duplicates_title":   "Duplicados encontrados",
    "dlg_duplicates_found":   "Se encontraron {count} grupos de duplicados.",
    "dlg_no_duplicates_title":"Sin duplicados",
    "dlg_no_duplicates_text": "No se encontraron marcadores duplicados.",

    "dlg_delete_dead_title":  "¿Eliminar el enlace roto?",
    "dlg_delete_dead_text":   "¿Seguro que quieres eliminar el enlace roto «{title}»?",

    # Diálogos de sesión
    "dlg_session_save_title": "Guardar sesión",
    "dlg_session_save_filter":"Sesión de marcadores (*.bmo)",
    "dlg_session_load_title": "Cargar sesión",
    "dlg_session_load_filter":"Sesión de marcadores (*.bmo)",
    "dlg_error_session_save": "No se pudo guardar la sesión:\n{err}",
    "dlg_error_session_load": "No se pudo cargar la sesión:\n{err}",

    # Menú del navegador
    "browser_none":     "No se encontró ningún navegador con marcadores",
    "browser_icon":     "🌐  {label}",

    # Nombres de carpetas de Firefox
    "ff_menu":          "Menú de marcadores",
    "ff_toolbar":       "Barra de marcadores",
    "ff_unsorted":      "Otros marcadores",
    "ff_mobile":        "Marcadores móviles",
    "ff_no_name":       "(sin nombre)",

    # Nombres de carpetas de Chromium
    "cr_toolbar":       "Barra de marcadores",
    "cr_menu":          "Menú de marcadores",
    "cr_other":         "Otros marcadores",
    "cr_mobile":        "Marcadores móviles",

    # Exportación HTML
    "html_title":       "Marcadores",
    "html_h1":          "Menú de marcadores",

    # Errores JSON
    "err_json":         ("El JSON debe ser una lista de objetos de marcador "
                         "o un archivo de exportación de un navegador."),
    "err_format":       "Formato de archivo no admitido.",

    # Menús
    "menu_language":    "Idioma",
    "menu_view":        "Ver",
    "menu_save_geometry": "Guardar tamaño de ventana",
    "menu_reset_geometry": "Restablecer tamaño de ventana",
    "menu_help":        "Ayuda",
    "menu_help_manual": "Manual de usuario",
    "menu_about":       "Acerca de",

    # Menú Sesión
    "menu_session":           "Sesión",
    "menu_session_save":      "Guardar sesión…",
    "menu_session_load":      "Cargar sesión…",

    # Ayuda / Acerca de
    "manual_title":     "Manual de usuario – Organizador de marcadores",
    "manual_close":     "Cerrar",
    "manual_text": """
<h2>Organizador de marcadores – Manual de usuario</h2>

<p>Esta herramienta permite cargar marcadores de varias fuentes, compararlos, organizarlos y exportarlos en muchos formatos. La interfaz se divide en dos paneles independientes (izquierda / derecha); cada lado se puede rellenar y editar por separado.</p>

<h3>📂  Cargar marcadores</h3>
<ul>
  <li><b>Abrir archivo</b> – Formatos admitidos: <code>.json</code> (Chromium, Firefox nuevo, lista propia), <code>.csv</code>, <code>.html</code> (formato Netscape), <code>.adr</code> (Opera antiguo), <code>.plist</code> (Safari) y <code>.url</code> (Internet Explorer).</li>
  <li><b>Nuevo / Vacío</b> – crea una lista vacía en el lado actual.</li>
  <li><b>Desde el navegador ▾</b> – detecta automáticamente los navegadores instalados (Firefox, Chrome, Brave, Edge, Vivaldi, Opera, Falkon, etc.) y carga sus marcadores.</li>
</ul>

<h3>✏️  Editar y organizar</h3>
<ul>
  <li><b>Arrastrar y soltar</b> – arrastra marcadores o carpetas enteras con el ratón. Puedes reordenar elementos dentro de un lado o <i>copiarlos</i> entre lados (o <i>moverlos</i> dentro del mismo lado).</li>
  <li><b>Doble clic</b> – sobre un título o una URL para editarlo directamente en la lista.</li>
  <li><b>Eliminar</b> – selecciona elementos y haz clic en el botón <b>🗑</b> del centro. Se eliminan de ambos lados a la vez.</li>
  <li><b>Búsqueda</b> – encima de cada lista puedes filtrar por título, URL o (opcionalmente) ruta. El icono de engranaje ofrece opciones avanzadas como distinguir mayúsculas y minúsculas y expresiones regulares.</li>
  <li><b>Menú contextual (clic derecho)</b> – da acceso rápido a: Abrir en el navegador, Copiar, Crear/renombrar carpeta, Ordenar (por título/URL), Buscar/combinar duplicados, Comprobar marcadores (verificación de enlaces) y Eliminar.</li>
</ul>

<h3>🔍  Comprobar marcadores (enlaces rotos)</h3>
<ul>
  <li><b>Comprobar un solo enlace</b> – clic derecho sobre un marcador → «Comprobar enlace». El código de estado HTTP aparece en la columna «Estado».</li>
  <li><b>Comprobar varios enlaces a la vez</b> – selecciona varios marcadores (con <b>Ctrl</b> o <b>Mayús</b>) y luego clic derecho → «Comprobar enlaces seleccionados».</li>
  <li><b>Comprobar un lado entero</b> – clic derecho en un espacio vacío o en una carpeta → «Buscar enlaces rotos (página)». Un cuadro de progreso muestra el estado.</li>
  <li><b>Tratar los enlaces rotos</b> – tras la comprobación puedes eliminar enlaces rotos concretos o moverlos a la carpeta «Ungültig» mediante el menú contextual.</li>
  <li>La columna Estado muestra <b>✅ 200</b> para los válidos, <b>❌ 404</b> para los erróneos y <b>❌ Error</b> para los inaccesibles. Las filas se colorean.</li>
</ul>

<h3>↶  Deshacer / Rehacer</h3>
<ul>
  <li>Los botones <b>↶</b> (Deshacer) y <b>↷</b> (Rehacer) del centro permiten retroceder o avanzar entre los cambios.</li>
  <li>Atajos de teclado: <b>Ctrl+Z</b> (Deshacer) y <b>Ctrl+Y</b> (Rehacer).</li>
</ul>

<h3>💾  Guardar y exportar</h3>
<ul>
  <li>Debajo de cada lado hay un botón <b>«Guardar»</b>. Puedes exportar el lado actual como <b>Firefox (JSON)</b>, <b>Chrome/Chromium (JSON)</b>, <b>JSON simple</b>, <b>CSV</b>, <b>HTML</b> (formato Netscape), <b>Opera ADR</b> o <b>IE URL</b>.</li>
  <li>Los lados modificados se marcan con un <b>●</b> delante del nombre del archivo.</li>
</ul>

<h3>☑  Selección múltiple y pantalla táctil</h3>
<ul>
  <li>El botón <b>☑ Selección múltiple</b> (en el centro, abajo) activa el modo táctil: al tocar una entrada se selecciona o se deselecciona, sin Ctrl ni Mayús.</li>
  <li>El menú <b>Selección ▾</b> de cada lado permite seleccionar todo, seleccionar el contenido de las carpetas seleccionadas, borrar la selección y copiar la selección al otro lado.</li>
</ul>

<h3>⛶  Pantalla completa</h3>
<ul>
  <li>Pulsa <b>F11</b> para ocultar la zona del encabezado y maximizar la ventana; ideal para listas grandes. Vuelve a pulsar F11 para restaurar la vista.</li>
</ul>

<h3>🌐  Cambiar de idioma</h3>
<ul>
  <li>Usa el menú <b>Idioma</b> para cambiar de idioma (alemán, inglés, francés, italiano, español, portugués de Brasil). El ajuste se guarda.</li>
</ul>

<h3>🪟  Guardar el tamaño de la ventana</h3>
<ul>
  <li>El menú <b>Ver</b> ofrece dos acciones: <b>Guardar tamaño de ventana</b> (guarda la posición y el tamaño actuales) y <b>Restablecer tamaño de ventana</b> (restaura el tamaño predeterminado de 1300×750). El tamaño se guarda automáticamente al cerrar la aplicación.</li>
</ul>

<h3>💾  Guardar y cargar sesiones</h3>
<ul>
  <li>En el menú <b>Sesión</b> puedes guardar el estado completo de ambos lados en un archivo <b>.bmo</b> y cargarlo más tarde, con todas las carpetas, los marcadores y el historial de edición actual.</li>
</ul>

<h3>📊  Recuento por carpeta</h3>
<ul>
  <li>Junto a cada carpeta se muestra entre paréntesis el número de marcadores que contiene (de forma recursiva, es decir, incluidas todas las subcarpetas), p. ej. <b>📁  Proyectos (23)</b>. El recuento se actualiza automáticamente con cada cambio.</li>
</ul>

<h3>⌨️  Todos los atajos de teclado</h3>
<table style='border-collapse:collapse; width:100%;'>
  <tr><th style='text-align:left; padding:4px 8px;'>Atajo</th><th style='text-align:left; padding:4px 8px;'>Función</th></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+O</b></td><td style='padding:4px 8px;'>Abrir archivo (izquierda)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+Mayús+O</b></td><td style='padding:4px 8px;'>Abrir archivo (derecha)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+S</b></td><td style='padding:4px 8px;'>Guardar (izquierda)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+Mayús+S</b></td><td style='padding:4px 8px;'>Guardar (derecha)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+N</b></td><td style='padding:4px 8px;'>Nuevo/Vacío (izquierda)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+Mayús+N</b></td><td style='padding:4px 8px;'>Nuevo/Vacío (derecha)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+B</b></td><td style='padding:4px 8px;'>Cargar desde el navegador (izquierda)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+Mayús+B</b></td><td style='padding:4px 8px;'>Cargar desde el navegador (derecha)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Supr</b></td><td style='padding:4px 8px;'>Eliminar la selección (ambos lados)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+F</b></td><td style='padding:4px 8px;'>Enfocar el campo de búsqueda (lado activo)</td></tr>
  <tr><td style='padding:4px 8px;'><b>F11</b></td><td style='padding:4px 8px;'>Activar/desactivar pantalla completa</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+Tab</b></td><td style='padding:4px 8px;'>Cambiar el foco entre el árbol izquierdo y el derecho</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+Z</b></td><td style='padding:4px 8px;'>Deshacer</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+Y</b></td><td style='padding:4px 8px;'>Rehacer</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+C</b></td><td style='padding:4px 8px;'>Copiar el marcador seleccionado (título + URL al portapapeles)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+V</b></td><td style='padding:4px 8px;'>Pegar un marcador del portapapeles (espera una URL, título opcional)</td></tr>
</table>

<p>Para preguntas o sugerencias, usa la función «Acerca de» para ver los datos de contacto (si se indican).</p>
""",
    "about_title":      "Acerca de Organizador de marcadores",
    "about_text":       "<b>Organizador de marcadores</b><br>Versión {version}<br><br>Una herramienta para comparar y combinar marcadores.<br>© 2026 · Código abierto",

    # Menú contextual
    "ctx_open_in_browser": "Abrir en el navegador",
    "ctx_copy":            "Copiar (título + URL)",
    "ctx_new_folder":      "Crear carpeta nueva",
    "ctx_rename":          "Renombrar",
    "ctx_sort":            "Ordenar",
    "ctx_sort_title_asc":  "Por título (A→Z)",
    "ctx_sort_title_desc": "Por título (Z→A)",
    "ctx_sort_url_asc":    "Por URL (A→Z)",
    "ctx_sort_url_desc":   "Por URL (Z→A)",
    "ctx_find_duplicates": "Buscar duplicados",
    "ctx_merge_duplicates":"Combinar duplicados",
    "ctx_validate_item":   "Comprobar enlace",
    "ctx_validate_all":    "Buscar enlaces rotos (página)",
    "ctx_validate_selected": "Comprobar enlaces seleccionados",
    "ctx_delete_dead":     "Eliminar enlace roto",
    "ctx_move_dead":       "Mover enlace roto (a Ungültig)",
    "ctx_delete":          "Eliminar",

    # Opciones de búsqueda
    "search_options_tip":  "Opciones de búsqueda avanzadas",
    "search_case_sensitive": "Distinguir mayúsculas y minúsculas",
    "search_regex":        "Usar expresiones regulares",
    "search_path":         "Buscar en la ruta",

    # Comprobación
    "validation_progress":    "Comprobando marcadores …",
    "validation_cancel":      "Cancelar",
    "validation_progress_text": "{done} de {total} comprobados",

    # Sugerencias ampliadas
    "btn_open_file_tip":      "Abre un archivo de marcadores (HTML, JSON, CSV, ADR, PLIST, URL) en el lado izquierdo.",
    "btn_from_browser_tip":   "Detecta los navegadores instalados y carga sus marcadores en el lado actual.",
    "btn_save_left_tip":      "Guarda el lado izquierdo como archivo de marcadores (JSON, CSV, HTML, ADR, URL).",
    "btn_save_right_tip":     "Guarda el lado derecho como archivo de marcadores (JSON, CSV, HTML, ADR, URL).",
    "btn_multiselect":        "☑  Selección múltiple",
    "btn_multiselect_tip":    "Modo táctil: al tocar una entrada se selecciona o se deselecciona, sin Ctrl/Mayús.",
    "status_multiselect_on":  "Selección múltiple activada: toca las entradas para seleccionarlas.",
    "status_multiselect_off": "Selección múltiple desactivada.",
    "btn_selection":          "Selección ▾",
    "btn_selection_tip":      "Seleccionar todo, seleccionar el contenido de las carpetas, borrar la selección, copiar la selección al otro lado.",
    "sel_all":                "Seleccionar todos los marcadores",
    "sel_folder_content":     "Seleccionar el contenido de las carpetas seleccionadas",
    "sel_none":               "Borrar la selección",
    "sel_copy_other":         "Copiar la selección al otro lado",
    "status_sel_count":       "{n} marcadores seleccionados.",
    "status_sel_no_folder":   "Ninguna carpeta seleccionada.",
    "status_sel_none_marked": "Nada seleccionado.",
    "status_sel_copied":      "{n} entradas copiadas al otro lado.",
}
