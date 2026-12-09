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
