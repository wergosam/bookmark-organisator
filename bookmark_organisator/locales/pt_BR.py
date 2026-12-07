# locales/pt_BR.py – Traduções em português do Brasil
LANG = {
    # Janela e cabeçalho
    "window_title":     "Organizador de favoritos",
    "app_title":        "🔖  Organizador de favoritos",
    "app_subtitle":     "Compare e mescle favoritos de arquivos ou navegadores",

    # Botões da barra de ferramentas
    "btn_open_file":    "Abrir arquivo",
    "btn_new_empty":    "Novo/Vazio",
    "btn_new_empty_tip":"Criar uma lista vazia – reunir favoritos do zero",
    "btn_from_browser": "Do navegador  ▾",

    # Botões centrais (dicas)
    "tip_delete_both":  "Excluir os itens/pastas selecionados nos dois lados",
    "tip_undo":         "Desfazer (Ctrl+Z)",
    "tip_redo":         "Refazer (Ctrl+Y)",

    # Barra inferior
    "btn_save_left":    "💾  Salvar esquerda",
    "btn_save_right":   "💾  Salvar direita",
    "entries":          "{n} entradas",

    # Árvore
    "col_title":        "Título",
    "col_url":          "URL",
    "col_status":       "Status",
    "search_placeholder": "Pesquisar …",
    "tree_tooltip":     ("Dica: clique duas vezes para editar o título/a URL · arraste favoritos "
                         "ou pastas entre os lados ou para reordená-los dentro de um lado."),

    # Barra de status
    "status_loaded":    "✓  {n} favoritos carregados de «{label}»",
    "status_saved":     "✓  Salvo: {path}",
    "status_saved_fmt": "✓  Salvo ({fmt}): {path}",
    "fmt_firefox":      "formato Firefox",
    "fmt_chromium":     "formato Chromium",
    "fmt_json_plain":   "JSON simples, não serve para importar no Firefox",
    "status_empty_created": "✓  Lista vazia criada – arraste ou copie favoritos para cá",
    "status_undo":      "↶  Desfeito",
    "status_redo":      "↷  Refeito",
    "status_deleted":   "🗑  {n} item(ns) excluído(s)  ·  «↶» para desfazer",
    "status_no_selection": "Selecione primeiro itens ou pastas.",
    "status_no_bookmarks": "Nenhum favorito encontrado em {label}.",
    "status_self_drop": "Uma pasta não pode ser movida para dentro de si mesma.",
    "status_copied":    "✓  Copiado para a área de transferência",
    "status_sorted":    "✓  Ordenado",
    "status_merged":    "✓  {removed} duplicatas removidas",
    "status_validation_start": "⏳  Verificando favoritos …",
    "status_validation_done":  "✓  {checked} links verificados",
    "status_validation_running": "A verificação já está em andamento …",
    "status_no_bookmarks_validate": "Nenhum favorito para verificar.",
    "status_moved_dead":      "✓  Link quebrado movido",
    "status_geometry_saved":  "✓  Tamanho da janela salvo",
    "status_geometry_reset":  "✓  Tamanho da janela redefinido",
    "status_paste_empty":     "A área de transferência está vazia.",
    "status_paste_no_url":    "Nenhuma URL válida na área de transferência.",
    "status_pasted":          "✓  Favorito colado",

    # Status da sessão
    "status_session_saved":   "✓  Sessão salva: {path}",
    "status_session_loaded":  "✓  Sessão carregada: {path}",

    # Caixas de diálogo
    "dlg_open_title":   "Abrir arquivo de favoritos",
    "dlg_open_filter":  "Favoritos (*.html *.json *.csv *.adr *.plist *.url);;Todos os arquivos (*)",
    "dlg_save_title":   "Salvar como",
    "dlg_save_default": "favoritos_{side}_{ts}.json",
    "dlg_save_filter":  "Firefox (*.json);;Chrome/Chromium (*.json);;JSON (*.json);;CSV (*.csv);;HTML (*.html);;Opera ADR (*.adr);;IE URL (*.url)",

    "dlg_new_empty_title": "Nova lista vazia",
    "dlg_new_empty_text":  ("Este lado contém entradas. Deseja mesmo esvaziá-lo e "
                            "começar uma nova lista vazia?"),
    "new_file_label":   "📄  (novo arquivo)",

    "dlg_save_empty_title": "Vazio",
    "dlg_save_empty_text":  "Nenhuma entrada para salvar.",
    "dlg_chromium_hint_title": "Aviso sobre Chrome, Brave e similares",
    "dlg_chromium_hint_text": (
        "O arquivo foi salvo no formato Chromium.\n\n"
        "Chrome, Brave, Edge e Vivaldi não têm uma função de «restaurar» para JSON "
        "na interface. O arquivo só tem efeito se você copiá-lo por cima do arquivo "
        "«Bookmarks» na pasta do perfil, com o navegador fechado.\n\n"
        "Faça antes um backup do arquivo «Bookmarks» antigo. A soma de verificação e os "
        "GUIDs não estão incluídos; o Chromium os recalcula ao carregar. Teste primeiro "
        "com um perfil sem importância."
    ),

    "dlg_close_title":  "Salvar antes de sair?",
    "dlg_close_text":   ("O lado {side_label} «{base}» tem alterações não salvas.\n"
                         "Salvar as alterações?"),
    "dlg_close_save":   "Salvar …",
    "dlg_close_discard":"Descartar",
    "dlg_close_cancel": "Cancelar",
    "side_label_left":  "esquerdo",
    "side_label_right": "direito",

    "dlg_error_load":   "Não foi possível carregar o arquivo:\n{err}",
    "dlg_error_browser":"Não foi possível carregar os favoritos de {label}:\n{err}",
    "dlg_error_title":  "Erro",

    "dlg_new_folder_title": "Criar nova pasta",
    "dlg_new_folder_label": "Nome da pasta:",
    "dlg_rename_title":     "Renomear pasta",
    "dlg_rename_label":     "Novo nome:",

    "dlg_duplicates_title":   "Duplicatas encontradas",
    "dlg_duplicates_found":   "Foram encontrados {count} grupos de duplicatas.",
    "dlg_no_duplicates_title":"Sem duplicatas",
    "dlg_no_duplicates_text": "Nenhum favorito duplicado encontrado.",

    "dlg_delete_dead_title":  "Excluir o link quebrado?",
    "dlg_delete_dead_text":   "Deseja mesmo excluir o link quebrado «{title}»?",

    # Diálogos de sessão
    "dlg_session_save_title": "Salvar sessão",
    "dlg_session_save_filter":"Sessão de favoritos (*.bmo)",
    "dlg_session_load_title": "Carregar sessão",
    "dlg_session_load_filter":"Sessão de favoritos (*.bmo)",
    "dlg_error_session_save": "Não foi possível salvar a sessão:\n{err}",
    "dlg_error_session_load": "Não foi possível carregar a sessão:\n{err}",

    # Menu do navegador
    "browser_none":     "Nenhum navegador com favoritos encontrado",
    "browser_icon":     "🌐  {label}",

    # Nomes das pastas do Firefox
    "ff_menu":          "Menu de favoritos",
    "ff_toolbar":       "Barra de favoritos",
    "ff_unsorted":      "Outros favoritos",
    "ff_mobile":        "Favoritos do celular",
    "ff_no_name":       "(sem nome)",

    # Nomes das pastas do Chromium
    "cr_toolbar":       "Barra de favoritos",
    "cr_menu":          "Menu de favoritos",
    "cr_other":         "Outros favoritos",
    "cr_mobile":        "Favoritos do celular",

    # Exportação HTML
    "html_title":       "Favoritos",
    "html_h1":          "Menu de favoritos",

    # Erros de JSON
    "err_json":         ("O JSON deve ser uma lista de objetos de favoritos "
                         "ou um arquivo de exportação de navegador."),
    "err_format":       "Formato de arquivo não suportado.",

    # Menus
    "menu_language":    "Idioma",
    "menu_view":        "Exibir",
    "menu_save_geometry": "Salvar tamanho da janela",
    "menu_reset_geometry": "Redefinir tamanho da janela",
    "menu_help":        "Ajuda",
    "menu_help_manual": "Manual do usuário",
    "menu_about":       "Sobre",

    # Menu Sessão
    "menu_session":           "Sessão",
    "menu_session_save":      "Salvar sessão…",
    "menu_session_load":      "Carregar sessão…",

    # Ajuda / Sobre
    "manual_title":     "Manual do usuário – Organizador de favoritos",
    "manual_close":     "Fechar",
    "manual_text": """
<h2>Organizador de favoritos – Manual do usuário</h2>

<p>Esta ferramenta permite carregar favoritos de várias fontes, compará-los, organizá-los e exportá-los em muitos formatos. A interface é dividida em dois painéis independentes (esquerda / direita) – cada lado pode ser preenchido e editado separadamente.</p>

<h3>📂  Carregar favoritos</h3>
<ul>
  <li><b>Abrir arquivo</b> – Formatos suportados: <code>.json</code> (Chromium, Firefox novo, lista própria), <code>.csv</code>, <code>.html</code> (formato Netscape), <code>.adr</code> (Opera antigo), <code>.plist</code> (Safari) e <code>.url</code> (Internet Explorer).</li>
  <li><b>Novo / Vazio</b> – cria uma lista vazia no lado atual.</li>
  <li><b>Do navegador ▾</b> – detecta automaticamente os navegadores instalados (Firefox, Chrome, Brave, Edge, Vivaldi, Opera, Falkon etc.) e carrega seus favoritos.</li>
</ul>

<h3>✏️  Editar e organizar</h3>
<ul>
  <li><b>Arrastar e soltar</b> – arraste favoritos ou pastas inteiras com o mouse. Você pode reordenar itens dentro de um lado ou <i>copiá-los</i> entre os lados (ou <i>movê-los</i> dentro do mesmo lado).</li>
  <li><b>Clique duplo</b> – em um título ou uma URL para editá-lo diretamente na lista.</li>
  <li><b>Excluir</b> – selecione itens e clique no botão <b>🗑</b> no centro. Eles são removidos dos dois lados ao mesmo tempo.</li>
  <li><b>Pesquisa</b> – acima de cada lista você pode filtrar por título, URL ou (opcionalmente) caminho. O ícone de engrenagem oferece opções avançadas, como diferenciar maiúsculas de minúsculas e expressões regulares.</li>
  <li><b>Menu de contexto (clique direito)</b> – dá acesso rápido a: Abrir no navegador, Copiar, Criar/renomear pasta, Ordenar (por título/URL), Localizar/mesclar duplicatas, Verificar favoritos (checagem de links) e Excluir.</li>
</ul>

<h3>🔍  Verificar favoritos (links quebrados)</h3>
<ul>
  <li><b>Verificar um único link</b> – clique direito em um favorito → «Verificar link». O código de status HTTP aparece na coluna «Status».</li>
  <li><b>Verificar vários links de uma vez</b> – selecione vários favoritos (com <b>Ctrl</b> ou <b>Shift</b>) e depois clique direito → «Verificar links selecionados».</li>
  <li><b>Verificar um lado inteiro</b> – clique direito em um espaço vazio ou em uma pasta → «Procurar links quebrados (página)». Uma janela de progresso mostra o andamento.</li>
  <li><b>Tratar links quebrados</b> – após a verificação, você pode excluir links quebrados individuais ou movê-los para a pasta «Ungültig» pelo menu de contexto.</li>
  <li>A coluna Status mostra <b>✅ 200</b> para links válidos, <b>❌ 404</b> para links com erro e <b>❌ Erro</b> para links inacessíveis. As linhas são coloridas.</li>
</ul>

<h3>↶  Desfazer / Refazer</h3>
<ul>
  <li>Os botões <b>↶</b> (Desfazer) e <b>↷</b> (Refazer) no centro permitem voltar ou avançar entre as alterações.</li>
  <li>Atalhos de teclado: <b>Ctrl+Z</b> (Desfazer) e <b>Ctrl+Y</b> (Refazer).</li>
</ul>

<h3>💾  Salvar e exportar</h3>
<ul>
  <li>Abaixo de cada lado há um botão <b>«Salvar»</b>. Você pode exportar o lado atual como <b>Firefox (JSON)</b>, <b>Chrome/Chromium (JSON)</b>, <b>JSON simples</b>, <b>CSV</b>, <b>HTML</b> (formato Netscape), <b>Opera ADR</b> ou <b>IE URL</b>.</li>
  <li>Lados modificados são marcados com um <b>●</b> antes do nome do arquivo.</li>
</ul>

<h3>☑  Seleção múltipla e toque</h3>
<ul>
  <li>O botão <b>☑ Seleção múltipla</b> (no centro, embaixo) ativa o modo de toque: tocar em uma entrada a seleciona ou desmarca, sem Ctrl nem Shift.</li>
  <li>O menu <b>Seleção ▾</b> de cada lado permite selecionar tudo, selecionar o conteúdo das pastas selecionadas, limpar a seleção e copiar a seleção para o outro lado.</li>
</ul>

<h3>⛶  Tela cheia</h3>
<ul>
  <li>Pressione <b>F11</b> para ocultar a área do cabeçalho e maximizar a janela – ideal para listas grandes. Pressione F11 novamente para restaurar a exibição.</li>
</ul>

<h3>🌐  Mudar o idioma</h3>
<ul>
  <li>Use o menu <b>Idioma</b> para alternar entre os idiomas (alemão, inglês, francês, italiano, espanhol, português do Brasil). A configuração é salva.</li>
</ul>

<h3>🪟  Salvar o tamanho da janela</h3>
<ul>
  <li>O menu <b>Exibir</b> oferece duas ações: <b>Salvar tamanho da janela</b> (guarda a posição e o tamanho atuais) e <b>Redefinir tamanho da janela</b> (restaura o tamanho padrão de 1300×750). O tamanho é salvo automaticamente ao fechar o aplicativo.</li>
</ul>

<h3>💾  Salvar e carregar sessões</h3>
<ul>
  <li>No menu <b>Sessão</b> você pode salvar o estado completo dos dois lados em um arquivo <b>.bmo</b> e carregá-lo depois – com todas as pastas, favoritos e o histórico de edição atual.</li>
</ul>

<h3>📊  Contagem por pasta</h3>
<ul>
  <li>Ao lado de cada pasta, o número de favoritos contidos (de forma recursiva, ou seja, incluindo todas as subpastas) é exibido entre parênteses, por exemplo <b>📁  Projetos (23)</b>. A contagem é atualizada automaticamente a cada alteração.</li>
</ul>

<h3>⌨️  Todos os atalhos de teclado</h3>
<table style='border-collapse:collapse; width:100%;'>
  <tr><th style='text-align:left; padding:4px 8px;'>Atalho</th><th style='text-align:left; padding:4px 8px;'>Função</th></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+O</b></td><td style='padding:4px 8px;'>Abrir arquivo (esquerda)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+Shift+O</b></td><td style='padding:4px 8px;'>Abrir arquivo (direita)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+S</b></td><td style='padding:4px 8px;'>Salvar (esquerda)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+Shift+S</b></td><td style='padding:4px 8px;'>Salvar (direita)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+N</b></td><td style='padding:4px 8px;'>Novo/Vazio (esquerda)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+Shift+N</b></td><td style='padding:4px 8px;'>Novo/Vazio (direita)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+B</b></td><td style='padding:4px 8px;'>Carregar do navegador (esquerda)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+Shift+B</b></td><td style='padding:4px 8px;'>Carregar do navegador (direita)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Del</b></td><td style='padding:4px 8px;'>Excluir a seleção (nos dois lados)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+F</b></td><td style='padding:4px 8px;'>Focar o campo de pesquisa (lado ativo)</td></tr>
  <tr><td style='padding:4px 8px;'><b>F11</b></td><td style='padding:4px 8px;'>Alternar tela cheia</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+Tab</b></td><td style='padding:4px 8px;'>Alternar o foco entre a árvore esquerda e a direita</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+Z</b></td><td style='padding:4px 8px;'>Desfazer</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+Y</b></td><td style='padding:4px 8px;'>Refazer</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+C</b></td><td style='padding:4px 8px;'>Copiar o favorito selecionado (título + URL para a área de transferência)</td></tr>
  <tr><td style='padding:4px 8px;'><b>Ctrl+V</b></td><td style='padding:4px 8px;'>Colar um favorito da área de transferência (espera uma URL, título opcional)</td></tr>
</table>

<p>Para dúvidas ou sugestões, use a função «Sobre» para ver os dados de contato (se informados).</p>
""",
    "about_title":      "Sobre o Organizador de favoritos",
    "about_text":       "<b>Organizador de favoritos</b><br>Versão {version}<br><br>Uma ferramenta para comparar e mesclar favoritos.<br>© 2026 · Código aberto",

    # Menu de contexto
    "ctx_open_in_browser": "Abrir no navegador",
    "ctx_copy":            "Copiar (título + URL)",
    "ctx_new_folder":      "Criar nova pasta",
    "ctx_rename":          "Renomear",
    "ctx_sort":            "Ordenar",
    "ctx_sort_title_asc":  "Por título (A→Z)",
    "ctx_sort_title_desc": "Por título (Z→A)",
    "ctx_sort_url_asc":    "Por URL (A→Z)",
    "ctx_sort_url_desc":   "Por URL (Z→A)",
    "ctx_find_duplicates": "Localizar duplicatas",
    "ctx_merge_duplicates":"Mesclar duplicatas",
    "ctx_validate_item":   "Verificar link",
    "ctx_validate_all":    "Procurar links quebrados (página)",
    "ctx_validate_selected": "Verificar links selecionados",
    "ctx_delete_dead":     "Excluir link quebrado",
    "ctx_move_dead":       "Mover link quebrado (para Ungültig)",
    "ctx_delete":          "Excluir",

    # Opções de pesquisa
    "search_options_tip":  "Opções avançadas de pesquisa",
    "search_case_sensitive": "Diferenciar maiúsculas de minúsculas",
    "search_regex":        "Usar expressões regulares",
    "search_path":         "Pesquisar no caminho",

    # Verificação
    "validation_progress":    "Verificando favoritos …",
    "validation_cancel":      "Cancelar",
    "validation_progress_text": "{done} de {total} verificados",

    # Dicas ampliadas
    "btn_open_file_tip":      "Abre um arquivo de favoritos (HTML, JSON, CSV, ADR, PLIST, URL) no lado esquerdo.",
    "btn_from_browser_tip":   "Detecta os navegadores instalados e carrega seus favoritos no lado atual.",
    "btn_save_left_tip":      "Salva o lado esquerdo como arquivo de favoritos (JSON, CSV, HTML, ADR, URL).",
    "btn_save_right_tip":     "Salva o lado direito como arquivo de favoritos (JSON, CSV, HTML, ADR, URL).",
    "btn_multiselect":        "☑  Seleção múltipla",
    "btn_multiselect_tip":    "Modo de toque: tocar em uma entrada a seleciona ou desmarca, sem Ctrl/Shift.",
    "status_multiselect_on":  "Seleção múltipla ativada: toque nas entradas para selecioná-las.",
    "status_multiselect_off": "Seleção múltipla desativada.",
    "btn_selection":          "Seleção ▾",
    "btn_selection_tip":      "Selecionar tudo, selecionar o conteúdo das pastas, limpar a seleção, copiar a seleção para o outro lado.",
    "sel_all":                "Selecionar todos os favoritos",
    "sel_folder_content":     "Selecionar o conteúdo das pastas selecionadas",
    "sel_none":               "Limpar a seleção",
    "sel_copy_other":         "Copiar a seleção para o outro lado",
    "status_sel_count":       "{n} favoritos selecionados.",
    "status_sel_no_folder":   "Nenhuma pasta selecionada.",
    "status_sel_none_marked": "Nada selecionado.",
    "status_sel_copied":      "{n} entradas copiadas para o outro lado.",
}
