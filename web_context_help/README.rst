=================================================
|icon| Context help/Aiuto contestuale 18.0.1.0.16
=================================================

**Context help button**

.. |icon| image:: https://raw.githubusercontent.com/zeroincombenze/web_help/18.0/web_context_help/static/description/icon.png


.. contents::



Overview | Panoramica
=====================

|en| Adds a |sos| button to the control panel of every view: it opens the help of the
current view in a separate window, so the Odoo tab stays usable.

The help pages are on two levels:

* **Standard level**: the pages supplied by the help modules (e.g.
  help_account_invoice, help_sale_order), which show the help of the standard
  Odoo modules. They have a priority of 64 or more (96 by default), so they are
  the last fallback, always available
* **Customized level**: the pages built for the custom modules, or the copies
  of the standard pages changed to fit the company. They have a priority lower
  than 64 (32 by default), and 1 is the highest: a customized page is shown in
  place of the standard page of the same view. Editors write them in *Help ‣
  Help Editor ‣ Help Pages*, or in the ``help/`` directory of the custom module

* Administrators can edit a help page from the Odoo interface, with the editor
  of the page form: in the database a page is HTML, so no RST is needed. The
  edited version is kept when the module is upgraded, and a warning appears
  when the RST source changes afterwards, so the edit can be checked against
  the new source
* The source of a help page is an RST file, written by the developer in the
  ``help/`` directory of the module (one file per language); the server turns
  it into the HTML page of the database, when it starts and when the source
  changes
  tours need the *Context help tours* module (``web_context_help_tour``)
* The help window follows the navigation (*Follow Odoo*), highlights the fields
  named by the page and can start a guided tour
* Questions are answered by a full-text search over the help sections; every
  question is logged for the administrator
* A page can be chosen by a field of the open record, many2one included: by
  the ``:when:`` of its RST source or by rules set by the administrator, e.g. a
  different sale order help for each order type
* Views without a page get an automatic page built from the fields help
* The **Help** menu opens the help home page; its **Summary** button lists the
  pages of every installed help module (e.g. help_account_invoice,
  help_sale_order)

.. |sos| unicode:: U+1F6DF


|it| Aggiunge un pulsante |sos| al pannello di controllo di ogni vista: apre l'aiuto
della vista corrente in una finestra separata, così la scheda di Odoo resta
utilizzabile.

Le pagine di aiuto sono su due livelli:

* **Livello standard**: le pagine fornite dai moduli di aiuto (ad es.
  help_account_invoice, help_sale_order), che mostrano l'aiuto dei moduli
  standard di Odoo. Hanno una priorità di 64 o più (96 per default), quindi sono
  l'ultima alternativa, sempre disponibile
* **Livello personalizzato**: le pagine costruite per i moduli custom, o le
  copie delle pagine standard modificate per adattarle all'azienda. Hanno una
  priorità minore di 64 (32 per default), dove 1 è la più alta: una pagina
  personalizzata è mostrata al posto della pagina standard della stessa vista.
  Gli editor le scrivono in *Aiuto ‣ Editor dell'aiuto ‣ Pagine di aiuto*, o
  nella cartella ``help/`` del modulo custom

* Gli amministratori possono modificare una pagina di aiuto dall'interfaccia
  di Odoo, con l'editor della scheda della pagina: nel database una pagina è
  HTML, quindi non serve RST. La versione modificata è mantenuta quando il
  modulo è aggiornato, e un avviso compare quando in seguito cambia la
  sorgente RST, così la modifica può essere verificata rispetto alla nuova
  sorgente
* La sorgente di una pagina di aiuto è un file RST, scritto dallo sviluppatore
  nella cartella ``help/`` del modulo (un file per lingua); il server lo
  trasforma nella pagina HTML del database, all'avvio e quando la sorgente
  cambia
* La finestra di aiuto segue la navigazione (*Segui Odoo*), evidenzia i campi
  citati dalla pagina e può avviare un tour guidato
* Le domande hanno risposta da una ricerca testuale nelle sezioni di aiuto;
  ogni domanda è registrata per l'amministratore
* Una pagina può essere scelta in base a un campo del record aperto, anche
  many2one: con il ``:when:`` della sua sorgente RST o con regole impostate
  dall'amministratore, ad es. un aiuto diverso per ogni tipo di ordine di vendita
* Le viste senza pagina ricevono una pagina automatica costruita dall'aiuto dei campi
* Il menu **Aiuto** apre la pagina iniziale dell'aiuto; il suo pulsante
  **Sommario** elenca le pagine di ogni modulo di aiuto installato (ad es.
  help_account_invoice, help_sale_order)

.. |sos| unicode:: U+1F6DF


|thumbnail|

.. |thumbnail| image:: https://raw.githubusercontent.com/zeroincombenze/web_help/18.0/web_context_help/static/description/


Configuration | Configurazione
------------------------------

No configuration is needed. Pages are rebuilt at server start when a help source
changes; a help editor can force it with **Rebuild all pages** in *Help > Help
Editor > Help Pages*.

Help level of the users
~~~~~~~~~~~~~~~~~~~~~~~

Every internal user reads the help. The help level of a user is set in the user
form (*Settings > Users*, field **Context Help** in the *Other* section):

* empty: no edit, the help is only read;
* **No help**: the help is not shown to the user: no |sos| button in the
  views, no |sos| menu, and the help pages are refused;
* **User**: edits the help pages of priority lower than 64 and their rules.
  Editing a page of priority 64 or more, e.g. a page of a module (96), creates a
  copy of it with the default priority (32), and the copy is edited: being of
  higher priority, it is shown in place of the original;
* **System**: edits all the help pages.

The levels **User** and **System** need no administrator rights: they get,
opening the **Help** app, the *Help Editor* menu in the top bar (pages, rules,
questions asked) and the [`Edit`] button of the help window.

The field sets the level of the administrators too: they start as **System**
(when the module is installed, or already had it before this version), and can
be lowered to **User**, to no edit or to **No help**. A user made administrator
later gets no help level by default.

Videos
~~~~~~

The page editor lists the videos found in the ``static/`` directory of the
installed modules (``lib`` and ``node_modules`` excluded); they are served by
the static route of Odoo and travel with the module.

The videos of the directory of the system parameter ``web_help_video_path``
(default ``~/Video``, the home of the user running Odoo, subdirectories
included) are listed after them, so the pages written with the older version
keep their videos; change it in *Settings > Technical > System Parameters*.



Usage | Utilizzo
----------------

The |sos| menu, at the top of the menu tree, opens the help home page in
the help window. The **Summary** button in the header lists, grouped by module,
the pages of every installed help module; **Ready** goes back to the home page.
Users allowed to change the help pages also see **Edit**, which opens the page
in the backend: the home page itself can be adapted like any other page.
In the editor, the film button of the floating toolbar (or the */Help video*
command) lists the videos of the video directory: the chosen one is inserted
after the current paragraph, as a player started by a click. To remove a
video, press Backspace in the line after it or Delete in the line before it. In developer mode
the **</>** button shows the HTML code of the page.

Press the |sos| button in the control panel. Pages are looked up by view xmlid,
then by model and view type, then by model; otherwise an automatic page lists
the fields help.

The box in the help window header finds text in the page, like the browser
Ctrl+F (which focuses it). Case and accents are ignored, line breaks and bold or
linked words too. With several words, words of 1-2 letters are ignored and only the places where all of them are
within 12 words in the same paragraph are shown; when there is no such place,
every occurrence of every word is shown and the counter says *any word*. Text
in quotes (``"draft invoice"``) is searched as an exact phrase.
**Enter** / ▼ and **Shift+Enter** / ▲ go to the next / previous match,
**Esc** clears the search.

The *Example* and *FAQ* sections of a page and the fields help of its model
are shown on their own pages, opened by the [`Example`], [`FAQ`] and [`Fields`]
buttons in the help window header; the |sos| button goes back to the page
(on the Example, FAQ and Fields pages it is labelled [`Topic`]). The questions built by
``help-question`` ``:auto:`` are left to the **Fields** page.

Moving from page to page of the help window, the [`Topic`] button goes back to
the help page of the view open in Odoo; it is hidden when that page (or its
Example / FAQ / Fields page) is the one shown.

Writing help for a module: put RST files in ``help/common/`` or in the
directory of a group of Odoo versions (``help/v10``, ``help/v11_14``,
``help/v15``, ``help/v16_20``); a group file overrides the common one with the
same name. Italian twins are named ``page.it_IT.rst``.

Standard layout: every page has these sections, in this order, with their
label and title; some apply only to the form or only to the list view (a
kanban view follows the list rules):

* *Contents*: table of contents, built by the help window, not written in RST;
  it lists the sections left on the page, footer excepted; the sections of a
  page with several parts (titles of first level) are grouped by part
* ``description`` *Description*: summary of the view / model. Right under the
  title of the page, before this section, every page has the paragraph "Click on
  button ``[`Ready`]`` for help about how to use this help; click on button
  ``[`FAQ`]`` for the most common solved questions."
* ``statusbar`` *Statusbar*: form with a statusbar only, each status in the
  order of the bar and the button that moves to the next one
* ``notices`` *Important notices before starting*: optional, the requirements to
  meet before the action, each with a link in *See also*
* ``fields`` *Main fields and buttons*: the main fields and the buttons of the
  view; a list / kanban without buttons has *Main fields* only
* ``search`` *Suggestions for search*: list / kanban only, how to find, filter
  and group
* ``selection_actions`` *Actions on the selected records*: list / kanban only,
  the buttons and the actions available when one or more records are selected;
  for a kanban whose cards have a menu (the three dots), the entries of that
  menu
* ``new_record`` *How to insert a new record*: in the form, steps to insert a
  record; in list / kanban, a brief text about the [`New`] button ([`Create`]
  up to Odoo 15)
* ``duplicate`` *How to duplicate a record*: form only, where the
  **Duplicate** command is, what the copy keeps and what it clears or renames,
  what to check before saving it, or why the model cannot be duplicated
* ``update_record`` *How to update a record*: in the form, steps to update a
  record; in list / kanban, a brief text: click on a line (list) or on a card
  (kanban) to open its form
* ``cancel`` *How to cancel or delete record* when the model has a
  ``state`` field, else *How to archive or delete record*: form and list
  only, not in kanban pages;
  steps to cancel (or archive) a record, restore it and delete it, with the
  conditions that forbid each step
* ``mistakes`` *Common mistakes*: optional, the usual errors, their message and
  how to fix them
* ``report`` *Report and export file*: prints, pdf attachment, export
* ``actions`` *Other actions*: the actions that are not in the sections above,
  e.g. pay, send, print; form only, a list / kanban page usually has none
* ``see_also`` *See also*: links to the help pages of the objects related to
  the page
* ``example`` *Example*: useful examples, on their own page opened by the
  [`Example`] button
* ``faq`` *FAQ*: ``help-question`` blocks, on their own page opened by the
  [`FAQ`] button; the first paragraph, before the first question, is always
  "Click on button ``[`Topic`]`` to return to the specific help page."
* ``configure`` *How to set up*: settings and configuration
* ``footer`` *Footer*: date and time of the last update of the page and copyright notice,
  not in the table of contents

A section that does not apply keeps one line saying so; ``new_record`` and
``update_record`` are left out when the view does not allow to create or to
update.

::

    .. help-page:: partner
       :title: Partners
       :model: res.partner
       :view: base.view_partner_form
       :view-type: form
       :when: is_company = True
       :priority: 96

    .. help-include:: common_part.rst

    .. help-inherit:: other_module.partner
       :section: usage
       :position: after

       RST added after the section labelled "usage"

    .. help-question:: How do I add a tag?

       Use the :field:`Tags <category_id>` field.

    .. help-question::
       :auto:

``:when:`` shows the page only when the open record (its selection, boolean
and many2one fields) or the menu (its ``default_<field>`` context keys) match:
conditions ``field = value``, ``field != value``, several values joined by
comma, several conditions joined by ``and``. When the value is unknown the page
is not used, e.g. ``move_type != entry`` keeps the invoice help away from the
journal entries, which share the invoice form. A many2one value is the xmlid
or the id of the record, e.g. ``type_id = sale_order_type.normal_sale_type``;
``False`` means empty. Among the pages of the same priority that can be shown,
the one meeting more conditions wins: a page with ``:when:`` beats the page
without it.

Without writing RST, a help editor chooses which page is shown from
*Help ‣ Help Editor ‣ Help Rules* or from the **Rules** tab of
a page: field of the page model (selection, boolean or many2one), *is* or *is not*, and the values (selection), the checkbox (boolean) or the record
(many2one). A page with rules is shown when one of them is met, and the
``:when:`` of its source too.

The rules apply to the **Clear cut** pages only: a clear cut page is shown only
when one of its rules is met. Every page has a **Priority**, 1 being the
highest. The clear cut pages are checked first, in priority order: the first
one with a rule met is shown. With no rule met, the general page (not clear
cut, its rules ignored) with the highest priority is shown. The pages of the
administrator get 32 by default, the pages built from the modules 96: these are
the last fallback, always available. The priority of a module page is set by
the ``:priority:`` option of its ``help-page``, 96 when missing.

A clear cut page, or a page of priority 64 or less, shows the [`Loose help`]
button in the help window: it opens the general page of priority 64 or more
with the highest priority, for the same record, usually the page of the
module.

Visibility Policy
~~~~~~~~~~~~~~~~~

The priority tells the kind of a page: from 64 up it
is a **general** help page, under 64 it is a **custom** help page. The user can
always read both: the custom page, when it exists, is the one shown, and its
[`Loose help`] button opens the general page. These are the values to use:

* **96**: general help page of a module. It is the default of ``:priority:``.
* **48**: custom help page of a module. It is shown in place of the general
  page, which stays one click away.
* **65 to 95**: a module page which replaces the general page of another module:
  the replaced page is no longer reachable by the help buttons. This
  configuration is **deprecated**.
* **32**: page changed by hand by the end user, the default. It has precedence
  over the pages of the modules, both the 48 and the 96 ones.
* **13 to 31**: a module page which the changes of the user must not override:
  it is shown even when the user has a page of priority 32.

The precedence works among pages of the same sort: a clear cut page with a rule
met is shown before any page not clear cut, whatever their priorities.

Example: sale orders with a different help for each OCA *sale_order_type*.
Create a page per type (*Help Pages ‣ New*: key, title, model ``sale.order``,
view type ``form``, content), check *Clear cut* and add to it the rule
*Type is <the type>*.
Orders of the other types keep the standard sale order help. A page created
this way, or by **Duplicate** of the standard page (key followed by " (copy)"),
has no source: it is kept by the rebuild of the pages.

``:position:`` is one of ``before``, ``after``, ``replace``, ``remove``.
``:auto:`` builds the questions from the fields help of the page model.

A page shows only the text of the running Odoo version: put version specific
blocks in ``help-version`` and version specific words in the ``:version:``
role; the version directories remain for whole files that differ.

::

    .. help-version:: >=17

       RST shown on Odoo 17 and later (sections allowed)

    Press :version:`16|**Create and View Invoice**;17|**Create Draft Invoice**;>=18|**Create Draft**`.

Conditions: ``16``, ``16-18``, ``>=17``, ``>17``, ``<=16``, ``<17``, or a star
(the star: any version), several joined by comma (``10,16``). The role shows the text of
the first matching condition, inline markup allowed, roles not allowed; write
``\ `` before the role when it is glued to the previous word.
Roles ``:field:`` and ``:tour:`` highlight a field or run a tour in the Odoo tab.

A button is written between ``[`` and ``]`` with the label between backquotes,
and is shown as a [`button`], the label inside a frame. A tab of a form is
written with double backquotes and is shown as a [``Tab``], the label inside a
frame without bottom line. Inside ``:version:`` the backquotes are escaped with
a backslash::

    [`Save`]
    [``General``]
    :version:`<16|[\`Create\`];>=16|[\`New\`]`

An action, e.g. an entry of the **Actions** menu, is written between ``[:`` and
``:]`` and is shown as [:Reverse:], the label with the upper and lower border.
It needs no escape inside ``:version:``::

    [:Reverse:]

Roles cannot be nested, and a role, a button or a tab cannot be written inside
italic or bold text. Italic and bold are written with one or two stars around
the words (*italic*, **bold**); in a code block the stars stay as written.
The help pages write every button this way; menu paths (``**Sales ‣
Orders**``), menu items after ‣ and titles stay in bold.

Text that makes sense only with another module goes in ``help-if``: it is
shown only when the module is installed, or the model exists. The pages are
rebuilt when a module or model named by a condition is installed or removed,
in whatever order the modules are installed.

::

    .. help-if:: module = sale

       Invoicing from sale order
       -------------------------

       RST shown only when sale is installed (sections allowed)

    .. help-if:: model = sale.order and module != purchase

       RST shown when sale.order exists and purchase is not installed

Conditions: ``module`` or ``model``, ``=`` (any of the names joined by comma
is installed / exists) or ``!=`` (none of them), several joined by ``and``.

Images and videos
~~~~~~~~~~~~~~~~~

**Images** are written in the RST source of the page with the ``image``
directive. The file is in the ``static/`` directory of a module, e.g.
``static/description/`` of the module, and the path is the URL of the
file, which starts with the technical name of the module::

    .. image:: /web_context_help/static/description/devel_mode.png
       :alt: Activate developer mode
       :width: 100%

Put a description in ``:alt:``, and ``:width: 100%`` to fit the image to the
help window. The image is part of the source, so every language of the page
shows it. An image can also be added to the page in the Odoo page editor, as
in any other HTML field.

**Videos** from the static directory of a module are written in the RST source
with the ``help-video`` directive, like images; the argument is the URL of the
file (``.mp4``, ``.m4v``, ``.webm``, ``.ogv``, ``.ogg``, ``.mov``), which starts
with the technical name of the module::

    .. help-video:: /web_context_help/static/description/demo.mp4
       :alt: How to create a contact
       :width: 100%

``:alt:`` is the title of the player, ``:width:`` its maximum width (960px when
missing). The player is the one of the page editor, started by a click. The
file travels with the module, so every server has it and every language of the
page shows it.

A help editor can also insert a video in the HTML page from the Odoo interface.
In the page editor press the film button of the floating toolbar (or type
*/Help video*): the list shows the videos found in the ``static/`` directory of
the installed modules (and, for older pages, those of the directory of the
``web_help_video_path`` system parameter, see *Configuration*); the chosen one
is inserted after the current paragraph, with the same URL the ``help-video``
directive uses. The page keeps the video when the module
is upgraded, like any other edit of the page.

**Guided tours** are written in the RST source of the page too (see below) but
need another module: they are shown only when *Context help tours*
(``web_context_help_tour``) is installed.

Status flows
~~~~~~~~~~~~

``help-flow`` draws a status flow, one arrow a line as in Mermaid:
``From --> To : label``. Each state is a name without spaces and symbols
(``Draft``), or any text written as a button (``[`In Payment`]``), or a text
with a link (``[`Cancelled|#cancel`]``). A label written as a button or as an
action is shown framed in the same way. The first state and the arrows that follow it make the
main line, the other states go below. The colours follow the help window.

::

    .. help-flow::
       :alt: Statuses of an invoice

       Draft --> Posted : [`Confirm`]
       Posted --> Draft : [`Reset to Draft`]
       Draft --> Cancelled : [`Cancel`]

Put the flows that differ by version or module in ``help-version`` or
``help-if`` blocks, around the whole directive.

A button written ``[`Label|link`]`` or an action written ``[:Label|link:]``
is a link too, in the text and in the flows. The link is a section of the page (``#cancel``), another help page
(``/web_context_help/page/<module>.<name>``) or a web address.

Guided tours
~~~~~~~~~~~~

``help-tour`` writes a guided tour in the page, where it is needed, e.g. in
*How to insert a new record*. With the *Context help tours* module
(``web_context_help_tour``) installed, the help window shows a button: pressed,
it plays the steps in the Odoo tab, one at a time, dimming the screen around
the element of the step, with the **Previous**, **Next** and **Stop**
buttons. Without that module the tour is not shown. The steps are written in
the page, so the Italian twin has its own text and ``help-version`` /
``help-if`` work inside the tour too.

::

    .. help-tour:: res_partner_new
       :label: Show me how to create a contact

       .. help-step:: new
          :click:

          Press **New** to open an empty contact form.

       .. help-step:: field:name
          :position: right

          Type the name: it is the only required field.

``:label:`` is the text of the button, *Show me how* when missing.
Targets of ``help-step``: ``field:<field name>`` (the field and its label;
the column in a list), ``button:<button name>``, ``tab:<notebook page
name>``, ``menu:<menu xmlid>``, ``css:<selector>``, or ``new``, ``save``,
``discard``, ``search``, ``filters``, ``actions`` (gear menu),
``breadcrumb``, ``statusbar``. ``:click:``: **Next** presses the target for
the user, e.g. **New**; ``:position:`` places the popover (``auto``,
``top``, ``bottom``, ``left``, ``right``). A step whose target is not on
screen waits for it: the user opens the screen, or does what the previous
step asks. The targets are those of the Odoo version: put the tour in a
``help-version`` block of the versions it was checked on.

.. |sos| unicode:: U+1F6DF



Getting started | Primi passi
=============================

|Try Me|


Prerequisites | Prerequisiti
----------------------------

::

    cd $HOME
    # Follow statements activate deployment, installation and upgrade tools
    cd $HOME
    [[ ! -d ./tools ]] && git clone https://github.com/zeroincombenze/tools.git
    cd ./tools
    ./install_tools.sh -pUT
    source $HOME/devel/activate_tools



Installation | Installazione
----------------------------

+---------------------------------+------------------------------------------+
| |en|                            | |it|                                     |
+---------------------------------+------------------------------------------+
| These instructions are just an  | Istruzioni di esempio valide solo per    |
| example; use on Linux CentOS 7+ | distribuzioni Linux CentOS 7+,           |
| Ubuntu 14+ and Debian 8+        | Ubuntu 14+ e Debian 8+                   |
|                                 |                                          |
| Installation is built with:     | L'installazione è costruita con:         |
+---------------------------------+------------------------------------------+
| `Zeroincombenze Tools <https://zeroincombenze-tools.readthedocs.io/>`__ |
+---------------------------------+------------------------------------------+
| Suggested deployment is:        | Posizione suggerita per l'installazione: |
+---------------------------------+------------------------------------------+
| $HOME/18.0 |
+----------------------------------------------------------------------------+

::

    # Odoo repository installation; OCB repository must be installed
    deploy_odoo clone -r web_help -b 18.0 -G zero -p $HOME/18.0
    # Upgrade virtual environment
    vem amend $HOME/18.0/venv_odoo



Upgrade | Aggiornamento
-----------------------

::

    deploy_odoo update -r web_help -b 18.0 -G zero -p $HOME/18.0
    vem amend $HOME/18.0/venv_odoo
    # Adjust following statements as per your system
    sudo systemctl restart odoo



Support | Supporto
------------------

|Zeroincombenze| This module is supported by the `SHS-AV s.r.l. <https://www.zeroincombenze.it/>`__



Get involved | Ci mettiamo in gioco
===================================

Bug reports are welcome! You can use the issue tracker to report bugs,
and/or submit pull requests on `GitHub Issues
<https://github.com/zeroincombenze/web_help/issues>`_.

In case of trouble, please check there if your issue has already been reported.



Proposals for enhancement
-------------------------

|en| If you have a proposal to change this module, you may want to send an email to <cc@shs-av.com> for initial feedback.
An Enhancement Proposal may be submitted if your idea gains ground.

|it| Se hai proposte per migliorare questo modulo, puoi inviare una mail a <cc@shs-av.com> per un iniziale contatto.



ChangeLog History | Cronologia modifiche
----------------------------------------

18.0.1.0.16 (2026-12-09)
~~~~~~~~~~~~~~~~~~~~~~~~

* [IMP] Visibility policy: effects of the priority explained, with the values to use for modules and users
* [IMP] Manifest website set to https://www.zeroincombenze.it/il-software-migliora-azienda
* [IMP] Help page *Help on help*: new chapter *How to write RST source*, from *Writing help for a module* on; the chapter *Rules*, renamed *Visibility policy*, stays in *Changing this page*
* [FIX] help-include: a page with more than 11 includes failed with *recursive include*; recursion is now checked on the chain of including files
* [QUA] Test coverage 95% (1606: 86+1520) [0 TestPoints] - quality rating 53 (target 100)
* [NEW] Help page *Help on help*, FAQ: why a user cannot see the help button, how to avoid user updates standard help page
* [IMP] Help page *Help on help*: the chapter *Changing this page* now holds the USAGE content from *Writing help for a module* and the new chapter *Help configuration* the CONFIGURATION content, English and Italian
* [IMP] USAGE: standard layout updated (statusbar, fields, search, actions on the selected records, other actions, see also; set up at the end; duplicate for forms only)
* [NEW] Hover text (tooltip) on every button of the help window header
* [IMP] The buttons Ready and Topic of the help window header are filled with the accent colour, as the main buttons; the Topic button of the FAQ, Example and Fields pages too
* [NEW] help-flow directive: status flow written as in Mermaid, drawn as SVG in the page; a state is a name, [`any text`] or [`any text|link`]
* [NEW] Button written [`Label|link`] and action written [:Label|link:] in the help sources: they are links, in the text and in the flows
* [NEW] Action label written [:Label:] in the help sources: shown with the upper and lower border
* [NEW] Tab label written [``Label``] in the help sources: shown in a frame without bottom line, like [`Label`] for the buttons
* [NEW] help-video directive: video of the static directory of a module written in the RST source, like the image directive (options alt and width)
* [IMP] Help home page: video (static/description/filtering_v4.mp4) showing how to group and filter a list, with the help-video directive
* [IMP] Procedures (doc/filtering_video.rst, doc/search_words_video.rst) and generic build script (doc/build_help_video.sh) to record the help-home videos again for each Odoo version
* [IMP] Help home page, chapter *Searching several words*: rewritten with the table of the example contacts and the video static/description/search_words_v3.mp4
* [IMP] Chapter *Searching with the wildcard*: example with the eight contacts and the video static/description/search_wildcard_v2.mp4 (doc/search_wildcard_video.rst)
* [IMP] Page editor, Help video: the list shows the videos of the static directory of the installed modules, then those of the web_help_video_path directory (kept for the older pages)
* [IMP] Documentation: new standard section *How to duplicate a record* (label ``duplicate``), right after *How to insert a new record*
* [IMP] Documentation: the menu on the cards of a kanban (three dots) is explained in the section *Actions on the selected records*
* [IMP] Documentation: *How to insert a new record* and *How to update a record* are left out when the view does not allow them
* [IMP] Documentation: no section *How to cancel or archive and delete* in the kanban pages

18.0.1.0.15 (2026-11-22)
~~~~~~~~~~~~~~~~~~~~~~~~

* [IMP] Documentation: how to add images (image directive, file in the static directory of a module) and videos (page editor), and the guided tours that need the web_context_help_tour module
* [IMP] Module category changed from Hidden/Tools to Tutorial, as the apps of odoo.com
* [QUA] Test coverage 95% (1356: 70+1286) [0 TestPoints] - quality rating 54 (target 100)
* [NEW] Help level *No help* (user form, field Context Help): the help is hidden to the user, with no Help button, no Help menu and no help pages (the User and System levels keep the help)
* [IMP] Description: the help pages are on two levels, standard (supplied by the help modules, priority 64 or more) and customized (priority lower than 64)
* [FIX] Code cleanup for flake8 (unused loop variables, loop variable bound in a lambda, specific exception in a test)

18.0.1.0.14 (2026-11-22)
~~~~~~~~~~~~~~~~~~~~~~~~

* [QUA] Test coverage 95% (1316: 64+1252) [0 TestPoints] - quality rating 54 (target 100)
* [IMP] Help window: text column limited to 860px; on windows 1200px wide or more the Contents box hangs in the right margin, always in view while scrolling (before it was above the text)

18.0.1.0.13 (2026-11-14)
~~~~~~~~~~~~~~~~~~~~~~~~

* [NEW] Guided tours: help-tour / help-step directives write the steps in the page, shown as a button by web_context_help_tour; the help window sends the steps to the Odoo tab and its find box skips them
* [IMP] Tour button: while its tour plays it reads *Return to record view* and brings the Odoo tab back; the original label returns when the tour ends
* [IMP] Standard layout: new section cancel, *How to cancel or delete record* (model with state) or *How to archive or delete record*, after How to update a record
* [IMP] Standard layout: list and kanban pages have the sections How to insert a new record (brief: button New / Create) and How to update a record (brief: click on a line or a card)
* [NEW] Button frames: [`Save`] in the RST shows the label as a button, inside a frame, in the help window and in the page editor
* [QUA] Test coverage 95% (1316: 64+1252) [0 TestPoints] - quality rating 54 (target 100)
* [IMP] Help home and help editor pages: buttons written [`Label`], shown inside a frame; the mandatory Ready / FAQ / Topic sentences use it too

18.0.1.0.12 (2026-11-08)
~~~~~~~~~~~~~~~~~~~~~~~~

* [FIX] Odoo tab loaded in the help window (expired session, login): the help pages no more replace the Odoo views, e.g. the Invoicing dashboard
* [IMP] Help pages: the Help pages page starts with the hint to the Ready and FAQ buttons; every FAQ page starts with the hint to the Topic button; the rules are in USAGE
* [IMP] Help on help: how to move inside the help, the header buttons, the FAQ, the find box; FAQ of the main page
* [IMP] Help edit authorization in 3 levels, field Context Help of the user form, now in the Other section: empty (no edit), User (new: edits the pages of priority lower than 64; editing a page of priority 64 or more edits a copy of it with the default priority) and System (edits all the pages, the former Help Editor group); the administrators are no more System by default: the field sets their level too, the existing ones keep System

18.0.1.0.11 (2026-11-07)
~~~~~~~~~~~~~~~~~~~~~~~~

* [QUA] Test coverage 95% (1194: 60+1134) [0 TestPoints] - quality rating 54 (target 100)
* [IMP] Help window: admonitions (``.. important::``, ``.. warning::``, ``.. admonition::``) shown as a highlighted box

18.0.1.0.10 (2026-11-01)
~~~~~~~~~~~~~~~~~~~~~~~~

* [QUA] Test coverage 95% (1194: 60+1134) [0 TestPoints] - quality rating 54 (target 100)
* [IMP] Help sources: new ``help-if`` directive: content shown only when a module is installed or a model exists (``module = sale``, ``model != sale.order``); the pages are rebuilt when a module or model named by a condition is installed or removed

18.0.1.0.9 (2026-10-31)
~~~~~~~~~~~~~~~~~~~~~~~

* [IMP] Help pages: standard layout: Contents, Description, How to insert a new record (form only), Suggestions for search (list and kanban only), How to update a record (form only), How to set up, Report and export file; Example and FAQ on their own pages, footer last
* [IMP] Help window: the page starts with its table of contents (Indice in Italian), built from its sections, footer excepted
* [IMP] Help window: new **Example** button (Esempio in Italian): the Example section is shown on its own page, like the FAQ
* [IMP] Help window: Font Awesome icons on the header buttons: Topic (anchor), Ready (life saver), FAQ (question), Loose help (globe), Example (eye), Fields (map), Summary (table), Edit (edit)
* [IMP] Help window: on the Example, FAQ and Fields pages the button back to the page is labelled **Topic** (Argomento in Italian), and the Loose help button is not shown
* [QUA] Test coverage 95% (1135: 59+1076) [0 TestPoints] - quality rating 54 (target 100)
* [IMP] Help window: new **Topic** button (Argomento in Italian), back to the help page of the current Odoo view after moving to other pages; hidden when that page, or its FAQ / Fields page, is shown

18.0.1.0.8 (2026-10-30)
~~~~~~~~~~~~~~~~~~~~~~~

* [IMP] List pages no longer get the "Searching with the wildcard" text at the end of their How to search section: the wildcard search is explained once, in the "Ready help" part of the help home page
* [FIX] Documentation: the Usage section is shown again in the module page (index.html)
* [IMP] Help window: the Home button is renamed Ready (Pronto in Italian)
* [IMP] Help home page: new part "Ready help", before "Help on help", with the chapters "Activate developer mode" (with picture), "Finding, filtering and grouping a list" (search bar picture, searching, searching several words, wildcard search, filters, groups, favorites, breadcrumbs, view switcher and pager) and "Import and Export data" (export, import, updating records by External ID)
* [FIX] Page keys quoted in the URLs: a duplicated page (key ending with " (copy)") opens
* [IMP] RST engine aligned with 10.0
* [IMP] Help page of the Help pages form for Odoo 10 (help/v10), shared with 10.0

18.0.1.0.7 (2026-10-29)
~~~~~~~~~~~~~~~~~~~~~~~

* [IMP] The Help Editor menus are in the Help app, no longer an app of their own: the Help app still opens the help window and, for the help editors, shows the Help Editor menu in the top bar

18.0.1.0.6 (2026-10-22)
~~~~~~~~~~~~~~~~~~~~~~~

* [IMP] help-page :when: condition on many2one fields too, the record named by xmlid or id, e.g. type_id = sale_order_type.normal_sale_type
* [IMP] Help rules (Settings ‣ Technical ‣ Context Help ‣ Help Rules, or the Rules tab of a page): the administrator chooses which page is shown by a selection, boolean or many2one field of the record, no RST source needed; several rules of a page are alternatives; in the rule form field, operator and value are shown together
* [IMP] Help lookup by page Priority (1 the highest) and Clear cut flag: the clear cut pages come first, the first one with a rule met is shown; otherwise the general page (not clear cut, its rules ignored) with the highest priority: pages of the administrator (default 32) before the pages of the modules (96), the last fallback; same priority, the page meeting more :when: conditions wins
* [IMP] Help pages created by the administrator are kept by the rebuild of the pages and their sections are built from their content
* [IMP] Help Editor group: writes the help pages, their rules and reads the questions asked, with no administrator rights, from the new Help Editor app; the administrators are help editors too
* [IMP] help-page :priority: option, the priority of a module page (96 when missing)
* [IMP] Help window: Loose help button on a clear cut page or a page of priority 64 or less: opens the general page of priority 64 or more with the highest priority, for the same record (usually the page of the module)
* [FIX] Odoo 18 form views: the help sees the fields of the open record (the form view did not share its record with the control panel), so the :when: conditions and the rules work on the record; the help window follows the record when it is saved or the pager moves to another one
* [FIX] Help pages: Duplicate no longer fails on the duplicate key: the copy key ends with " (copy)" (" (copy 2)" and so on for further copies); the copy has no source file, so it is a page of the administrator kept by the rebuild

18.0.1.0.5 (2026-10-14)
~~~~~~~~~~~~~~~~~~~~~~~

* [IMP] Help pages: Help video button in the floating toolbar of the editor (and /Help video command): inserts a video of the directory set by the system parameter web_help_video_path (default ~/Video), played on click; Backspace or Delete next to a video removes it
* [UPD] Help pages: HTML code view (</>) shown only in developer mode, as in standard Odoo; the custom field widget is removed
* [FIX] Help pages: the Sections of a page edited by the administrator (editor or HTML code view) are rebuilt from its content, so the added headings and text are listed and found by the search; a reset to source rebuilds them too



Credits | Ringraziamenti
========================

Copyright
---------

Odoo is a trademark of `Odoo S.A. <https://www.odoo.com/>`__ (formerly OpenERP)


Authors | Autori
----------------

* `Zeroincombenze srls <https://www.zeroincombenze.it>`__



Contributors | Partecipanti
---------------------------

* `Antonio Maria Vigliotti <antoniomaria.vigliotti@gmail.com>`__



Maintainer | Manutenzione
-------------------------

* `Antonio M. Vigliotti <antoniomaria.vigliotti@gmail.com>`__



----------------

|en| **zeroincombenze®** is a trademark of `SHS-AV s.r.l. <https://www.shs-av.com/>`__
which distributes and promotes ready-to-use **Odoo** on own cloud infrastructure.
`Zeroincombenze® distribution of Odoo <https://www.zeroincombenze.it/>`__
is mainly designed to cover Italian law and markeplace.

|it| **zeroincombenze®** è un marchio registrato da `SHS-AV s.r.l. <https://www.shs-av.com/>`__
che distribuisce e promuove **Odoo** pronto all'uso sulla propria infrastuttura.
La distribuzione `Zeroincombenze® <https://www.zeroincombenze.it/>`__ è progettata per le esigenze del mercato italiano.


|
|

This module is part of web_help project.

Last Update / Ultimo aggiornamento: 2026-12-09

.. |Maturity| image:: https://img.shields.io/badge/maturity-Alfa-black.png
    :target: https://odoo-community.org/page/development-status
    :alt: 
.. |license gpl| image:: https://img.shields.io/badge/licence-LGPL--3-7379c3.svg
    :target: http://www.gnu.org/licenses/lgpl-3.0-standalone.html
    :alt: License: LGPL-3
.. |license opl| image:: https://img.shields.io/badge/licence-OPL-7379c3.svg
    :target: https://www.odoo.com/documentation/user/14.0/legal/licenses/licenses.html
    :alt: License: OPL
.. |Try Me| image:: https://www.zeroincombenze.it/wp-content/uploads/ci-ct/prd/button-try-it-18.svg
    :target: https://erp18.zeroincombenze.it
    :alt: Try Me
.. |Zeroincombenze| image:: https://avatars0.githubusercontent.com/u/6972555?s=460&v=4
   :target: https://www.zeroincombenze.it/
   :alt: Zeroincombenze
.. |en| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/flags/en_US.png
   :target: https://www.facebook.com/Zeroincombenze-Software-gestionale-online-249494305219415/
.. |it| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/flags/it_IT.png
   :target: https://www.facebook.com/Zeroincombenze-Software-gestionale-online-249494305219415/
.. |check| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/check.png
.. |no_check| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/no_check.png
.. |menu| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/menu.png
.. |right_do| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/right_do.png
.. |exclamation| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/exclamation.png
.. |warning| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/warning.png
.. |same| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/same.png
.. |late| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/late.png
.. |halt| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/halt.png
.. |info| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/info.png
.. |xml_schema| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/certificates/iso/icons/xml-schema.png
   :target: https://github.com/zeroincombenze/grymb/blob/master/certificates/iso/scope/xml-schema.md
.. |DesktopTelematico| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/certificates/ade/icons/DesktopTelematico.png
   :target: https://github.com/zeroincombenze/grymb/blob/master/certificates/ade/scope/Desktoptelematico.md
.. |FatturaPA| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/certificates/ade/icons/fatturapa.png
   :target: https://github.com/zeroincombenze/grymb/blob/master/certificates/ade/scope/fatturapa.md
