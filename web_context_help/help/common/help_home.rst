.. help-page:: home
   :title: Help

Ready help
==========

.. _developer_mode:

Activate developer mode
-----------------------

In some menus, you are prompted to "Activate developer mode." This mode
reveals certain menus and functions that are otherwise hidden.

.. image:: /web_context_help/static/description/devel_mode.png
   :alt: Activate developer mode
   :width: 100%

.. _list_search:

Finding, filtering and grouping a list
--------------------------------------

Every list has a search bar at the top right, to find, filter and group its
records.

The video below shows, step by step, how to work with a list in the Contacts app:

* switch from the kanban view to the list view and back;
* group the records by country, expand a group and open a record, then return
  to the list with the breadcrumb;
* remove the grouping;
* create a custom filter on the country, add the *Companies* filter, and edit
  the custom filter to search on the country state and then on the state alone.

Note the difference between the two state filters used in the video:

* *Country > States > State Name contains Caserta* looks at the list of states
  of the contact's **country**. Italy has a state named Caserta, so every
  contact whose country is Italy matches, wherever it lives.
* *State contains Caserta* looks at the contact's **own state**, the one written
  in its address. Only the contacts whose state is Caserta match (here, two
  companies).

.. help-video:: /web_context_help/static/description/filtering_v4.mp4
   :alt: Example of searching, filtering and grouping the contacts
   :width: 100%

.. _search_bar:

Searching
~~~~~~~~~

Type a value in the search box: a drop-down proposes the fields where to look
for it, e.g. *Search Customer for: Rossi*. Choose one with the arrow keys and
Enter, or with a click; the small arrow next to a field lists the matching
records, to pick exactly one of them. The plain search uses the *contains*
operator, so upper and lower case do not matter.

Every search becomes a box (a *facet*) inside the search bar: remove it with
its [`×`] or with Backspace. Searches on the same field are joined by *or*,
searches on different fields by *and*.

.. _several_words:

Searching several words
~~~~~~~~~~~~~~~~~~~~~~~

Sometimes the text to find has two or more words. Suppose you are looking for
*Mario Rossi*, without knowing whether he was registered as *Mario Rossi* or
as *Rossi Mario*, and that the address book holds these contacts:

.. list-table::
   :header-rows: 1

   * - #
     - Name
     - ZIP
     - City
     - State
   * - 1
     - Dr. Rossi Mario
     - 81055
     - Santa Maria Capua Vetere
     - Caserta
   * - 2
     - Mario De Rossi
     - 81055
     - Santa Maria di C.V.
     - Caserta
   * - 3
     - Rosso Forniture
     - 81055
     - S.Maria di Capua Vetere
     - Caserta
   * - 4
     - Rossi e Bianchi
     - 81028
     - S\. Maria a Vico
     - Caserta
   * - 5
     - Mario Bianchi
     - 27047
     - S.Maria della Versa
     - Pavia
   * - 6
     - Rossini
     - 28857
     - S\. Maria Maggiore
     - Verbano Cusio Ossola

The video below shows, step by step, how the number of contacts found changes
with the search. Each search is written in the search box and confirmed with
Enter; to start the next one the previous search is removed with its [`×`] or
with Backspace.

#. In the list view, add the *State* column with the toggle of the optional
   columns, at the right of the header.
#. Search ``ross``: five contacts, 1, 2, 3, 4 and 6.
#. Search ``Rossi``: four contacts, 1, 2, 4 and 6. *Rosso Forniture* is not
   found, it contains *Rosso*, not *Rossi*.
#. Add the search ``Mario``: five contacts, 1, 2, 4, 5 and 6. The list does not
   narrow, it grows.
#. Search ``Ross_ %``: three contacts, 1, 3 and 4.
#. Build a custom filter with *and*, *Name contains Mario* and *Name contains
   Rossi*: two contacts, 1 and 2.
#. Remove the filter and search ``mario%rossi``: one contact, 2. Then search
   ``rossi%mario`` **without** removing the previous search: two contacts, 1
   and 2.

``Rossi`` and ``Mario`` are searched in the same field, and this is how Odoo
joins several searches: searches on the same field are joined by *or* (the box
in the search bar shows *Rossi or Mario*), searches on different fields by
*and*. So the second search adds the contacts with *Mario* instead of keeping
only those with both words.

There are two ways to narrow the search.

**1. A custom filter with "and".** The most precise way, but it takes some
typing:

.. help-version:: >=17

   in **Filters ‣ Add Custom Filter** write a rule *Name contains Mario* and a
   second rule *Name contains Rossi*, choose *Match all of the following
   rules* and press [`Add`].

.. help-version:: <17

   the conditions of a single custom filter are joined by *or*, so apply two
   custom filters: **Filters ‣ Add Custom Filter**, condition *Name contains
   Mario*, [`Apply`]; then again [`Add Custom Filter`], condition *Name
   contains Rossi*, [`Apply`]. Two custom filters are joined by *and*.

The result is the contacts 1 and 2.

**2. The wildcard.** Quicker to type, it takes advantage of the *or* between
searches on the same field: search ``mario%rossi`` and then ``rossi%mario``.

The ``_`` (underscore) stands for exactly one character: ``Ross_ %`` means
*Ross*, one more letter, a space and any text, so it finds *Dr. Rossi Mario*,
*Rosso Forniture* and *Rossi e Bianchi* (contacts 1, 3 and 4), but neither
*Mario De Rossi*, where *Rossi* ends the name, nor *Rossini*. For the same
reason a ``%`` or ``_`` typed in a search is never taken as a plain character.

.. help-video:: /web_context_help/static/description/search_words_v3.mp4
   :alt: Example of searching several words in the contacts
   :width: 100%

.. help-include:: search_wildcard.rst

Filters, groups and favorites
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. help-version:: >=17

   The toggle **▾** at the right of the search box opens three columns:
   **Filters**, **Group By** and **Favorites**.

.. help-version:: <17

   The [`Filters`], [`Group By`] and [`Favorites`] buttons under the search box
   open their menus.

* **Filters**: ready-made selections of the records. Filters of the same group
  (between two separator lines) are joined by *or*, filters of different groups
  by *and*. [`Add Custom Filter`] builds a condition with a field, an operator
  and a value\ :version:`>=17|, joined by *any* or *all* of the rules, and can
  include the archived records`. Archived records are hidden: the *Archived*
  filter, when present, shows them.
* **Group By**: groups the rows by a field, e.g. by customer; choosing a
  second grouping divides every group again. Click a group heading to open or
  close it: it shows the number of records and the totals of the number
  columns. :version:`<=10|[\`Add custom group\`];*|[\`Add Custom Group\`]` groups
  by any field.
* **Favorites**: **Save current search** keeps the search, filters and
  groups under a name; :version:`<=10|*Use by default*;*|*Default filter*`
  applies it every time the menu opens and
  :version:`<=10|*Share with all users*;*|*Shared*` makes it visible to
  everyone.

.. _navigation:

Moving around
~~~~~~~~~~~~~

* **Breadcrumbs**, at the top left: the path of the views opened, e.g.
  *Sales Orders / S00042*. Click a step to go back to it; better than the Back
  button of the browser, which may lose the search.
* **View switcher**, at the top right: shows the same records as kanban
  cards, list or, where available, calendar, pivot and graph, keeping the
  search.
* **Pager**, next to the view switcher: *1-80 / 97* means records 1 to 80
  of 97. The arrows go to the next or previous page; click the numbers to
  change them, e.g. *1-200* to see more rows. In a form the pager shows the
  position of the record, and the arrows open the next or previous record of
  the list.

.. help-version:: >=13

   Some lists have a side panel on the left (e.g. the categories of the
   **Apps**): a click on an item filters the list.

.. _import_export:

Import and Export data
----------------------

Every list can be saved to a spreadsheet file and filled from one: to take
the data elsewhere, to load many records at once or to change many records
together.

.. _export:

Export
~~~~~~

#. Open the list, search and filter the records you need and tick them. The
   box in the header ticks all the records of the page\ :version:`<=12|, and
   with it all the records found are exported;*|, then **Select all** ticks
   all the records found`.
#. Press :version:`<=16|**Action ‣ Export**;*|**⚙ Actions ‣ Export**`.
   :version:`>=17|With no record ticked, **⚙ ‣ Export All** (the gear next to
   the view title) exports all the records found.`
#. Choose the fields: search them in *Available fields* and add them to
   *Fields to export*, then drag them to change their order. A field list used
   often can be saved and picked again:
   :version:`<=12|**Save fields list**;*|**Template ‣ New template**`.
#. Tick :version:`<=12|*Import-Compatible Export*;*|*I want to update data
   (import-compatible export)*` when the file will be imported back: only the
   fields that can be imported are offered, and the record identifier
   (*External ID*) is exported too.
#. Choose the format, :version:`<=10|*CSV* or *Excel*;*|*XLSX* or *CSV*`, and
   press [`Export`]: the browser downloads the file.

.. _import:

Import
~~~~~~

#. Open the list where the records go and press
   :version:`<=12|the [\`Import\`] button next to [\`Create\`];13-16|**Favorites ‣
   Import records**;*|**⚙ ‣ Import records** (the gear next to the view
   title)`.
#. Press :version:`<=10|[\`Load File\`];*|[\`Upload Data File\`]` and choose the
   file, :version:`<=10|CSV or Excel;*|XLSX, XLS, ODS or CSV`. For a CSV file
   check the encoding, the separator and the text delimiter
   (:version:`<=10|options;*|**Formatting**`): Odoo expects commas and double
   quotes.
#. Odoo matches every column of the file with a field by its title: check the
   matches and choose the field of the columns not recognised; a column with no
   field is not imported. The fields of the related records are shown by
   *Show fields of relation fields (advanced)*.
#. Press :version:`<=10|[\`Validate\`];*|[\`Test\`]`: Odoo checks the whole file
   without saving anything and lists the errors with their lines. Correct the
   file and load it again.
#. Press [`Import`].

⚠ **Caution!** An import cannot be undone. To find the records just imported,
group or filter the list by *Created on*.

Good to know:

* **Changing many records**: export them as import-compatible, change the
  columns in the spreadsheet, keep the *External ID* column (``id``) and
  import the file back. The rows with an ID update their record, the rows with
  no ID create new records: an import without IDs repeated twice creates every
  record twice.
* **Related records** (customer, country, product, …) are found by their name,
  or by their identifier in a column titled e.g. ``Country/External ID``. Import
  the related records first.
* **Dates** are read without doubts in the form ``YYYY-MM-DD`` (e.g.
  ``2026-03-01``); in an Excel file use real date cells.
* **Large files** may stop for a time-out: split them into smaller files.

Help on help
============

.. _description:

Welcome
-------

This is the help of your Odoo. Press [`Summary`] in the header to see every
help page available: the list grows with each help module installed (e.g.
invoices, sale orders, payment terms).

.. _usage:

Help of the current view
------------------------

Press the |sos| button in the control panel of any view: the help window opens
the page explaining that view. The Odoo tab stays usable and, with
*Follow Odoo* checked, the help window follows you from view to view.
When a view has no page, an automatic page lists the help of its fields.

.. |sos| unicode:: U+1F6DF

.. _navigate:

Moving inside the help
----------------------

A long page starts with its **Contents**: click a title to jump to that
section. Inside the text:

* a link to another page or section opens it in the help window; the Back
  button of the browser returns to the previous page;
* a field name shown as a link (e.g. on the **Fields** page) highlights that
  field in the Odoo tab, so you can see where it is in the form.

.. _buttons:

The buttons in the header
-------------------------

The header shows only the buttons that make sense for the page you are
reading:

* **Follow Odoo**: checked, the help window changes page every time you open
  another view in Odoo; unchecked, it stays on the page you are reading, e.g.
  to keep it open while you work elsewhere.
* [`Topic`]: on a page, it appears when the Odoo view has a page other than
  the one you are reading (e.g. after opening the **Summary**, or with *Follow
  Odoo* unchecked): it brings you back to the help of the current view. On the
  [`FAQ`], [`Example`] and [`Fields`] pages it brings you back to the page they
  belong to.
* [`Ready`]: opens this page, the general help, from any page.
* **Loose help**: shown on the pages written for a special case, e.g. one type
  of order: it opens the general help of the same record.
* **Example**: opens a worked example of the page, on a page of its own.
* [`FAQ`]: opens the frequently asked questions of the page, see below.
* **Fields**: lists every field of the form with its explanation; click a
  field name to highlight it in Odoo.
* **Summary**: lists all the help pages, grouped by module; click a title to
  open it.
* [`Edit`]: help editors only, see *Changing this page*.

.. _faq_button:

Frequently asked questions (FAQ)
--------------------------------

The questions about a page are kept apart, so the page stays short: the
[`FAQ`] button appears only when the page has questions. Press it to open
them on a page of their own: every question is a box with the question in bold
and its answer underneath. Scroll the list, or type a word of your doubt in the
find box (e.g. *rebuild*) to go straight to the question that answers it. Press
[`Topic`] to go back to the page.

This page has its FAQ too: try the [`FAQ`] button.

.. _search:

Finding text inside help
------------------------

The box in the header finds text in the page, like the browser Ctrl+F (which
moves to this box). Case and accents are ignored; text in quotes is searched
as an exact phrase. With more words, the places where they are near each other
are shown first; when there is none, the counter shows *any word* and every
word is found on its own.

The counter shows the current match and the total, e.g. *2/5*. Press Enter or
▼ for the next match, Shift+Enter or ▲ for the previous one, Esc to clear the
search. The search looks only in the page you are reading: to search the
questions, open the [`FAQ`] first.

.. _configure:

Changing this page
------------------

The help editors see the [`Edit`] button in the header: it opens the page in
*Help > Help Editor > Help Pages*, where its content can be adapted to your
company, this page included. An edited page keeps your version when the
module is upgraded. A help editor of level **User** edits a copy of the pages
of priority 64 or more, e.g. this page: [`Edit`] creates the copy, with the
default priority, and opens it.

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

Visibility policy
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

.. _write_rst:

How to write RST source
-----------------------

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
    :version:`<16|[\`Create\`];*|[\`New\`]`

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

.. _help_configuration:

Help configuration
------------------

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

.. _faq:

Questions
---------

Click on button [`Topic`] to return to the specific help page.

.. help-question:: Pressing the help button, no window opens. Why?

   The browser has blocked the pop-up window: allow pop-ups for the Odoo
   site (the icon at the right of the address bar) and press the button again.

.. help-question:: The help window shows a page that is not about my view. Why?

   *Follow Odoo* is unchecked, or you have opened another page from the help.
   Press [`Topic`] to go back to the help of the current view, or check
   *Follow Odoo*.

.. help-question:: Why don't I see the FAQ button?

   The page you are reading has no questions. The [`FAQ`], [`Example`],
   [`Fields`] and [`Loose help`] buttons appear only on the pages that have
   them.

.. help-question:: The page lists only the fields of the form. Why?

   Nobody has written a page for this view yet: the help shows an automatic
   page with the explanation of its fields.

.. help-question:: Why a user cannot see the help button?

   The help level of the user is **No help**. Open the user form (*Settings >
   Users*, field **Context Help** in the *Other* section) and choose empty
   (the help is only read), **User** or **System**: the user sees the |sos|
   button after reloading the page. See *Help level of the users*.

.. help-question:: How to avoid user updates standard help page?

   Leave the field **Context Help** of the user empty: the user reads the help
   and cannot edit it. A user of level **User** cannot change a standard page,
   that is a page of priority 64 or more (the pages of the modules have 96):
   [`Edit`] creates a copy with its own priority and the original stays as it
   is. Only the users of level **System** edit every page, so give that level
   to few people.

.. _footer:

Footer
------

Last update on 2026-12-09 06:44 · © 2026 Zeroincombenze srls <https://www.zeroincombenze.it>
