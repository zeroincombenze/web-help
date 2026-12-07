Procedure to record the help-home video (filtering_vN.mp4)
==========================================================

The help home page (``help/common/help_home.rst`` and its ``.it_IT`` twin, section
"Finding, filtering and grouping a list") shows ``static/description/filtering_vN.mp4``
with the ``help-video`` directive. The Odoo user interface changes with every version,
so the video must be recorded again for each Odoo version. Claude drives Chrome
(``mcp__claude-in-chrome__*`` tools) and the user does not act in the browser.
First done on Odoo 18.0 (db ``demo18``, ``http://localhost:8178``).

Before recording
----------------

* Chrome window visible (not minimised), user already logged in, **English**
  interface, app *Contacts* (``/odoo/contacts``, not the CRM menu).
* Demo data: two companies, type Company, country Italy, state "Caserta (IT)", with logo
  (hidden file input: ``find`` its ref, then ``file_upload``):

  * Good Water S.p.A. - Via Appia 1959, 81055, S. Maria di Capua Vetere
  * JC Basket S.p.A. - Via delle Vittorie 1991, 81100, Caserta

Steps to execute (in this order)
--------------------------------

1. Show how to activate the list view.
2. Group by Country.
3. Expand country Italy.
4. Click on *IT Company*.
5. Return to the list with the breadcrumb.
6. Activate the kanban view.
7. Remove the group.
8. Custom filter: Country contains "it" (keep it), then add the *Companies* filter.
9. Edit the custom filter: Country > States > State Name contains "Caserta"
   (this matches every Italian company: ``country_id.state_ids`` is the list of states
   of the country, not the state of the contact).
10. Edit it again: State contains "Caserta" (the contact's own ``state_id``: the two
    demo companies).

Subtitles (burned in, seconds)
------------------------------

0 Choice list view / 7 Group by countries / 13 Expand group Italy /
16 Look at record details / 19 Return to previous list / 23 Choice kanban view /
27 Remove group Italy / 33 Add custom filter / 47 Update just created custom filter /
53 Two levels custom filter / 77 Update again custom filter /
90 Odoo filters are very simple to use (until the end of the main clip).

Times are for 1.4 s per frame and clips of 15 + 20 + 35 frames (file ``doc/filtering_video.subs``); recompute them from
the frames when a clip changes. Browsers do not show soft subtitles of an mp4 in a
plain video tag: burn them in.

Credits (scrolling, white on black, one line each, real Odoo version)
---------------------------------------------------------------------

* Example for filtering Odoo records
* Showed actions can be replied on any Odoo 18.0 both EE and CE
* Created by AI Claude under Antonio Maria Vigliotti supervisioning
* From project web_help on github.com
* (C) 2026 Zeroincombenze s.r.l.s

How to record (pitfalls)
------------------------

* Never use ffmpeg ``x11grab`` (black screen). Use ``gif_creator`` and convert with
  ffmpeg.
* ``gif_creator`` keeps only the last 50 frames; every click, type, wait and screenshot
  is a frame, identical consecutive screenshots are dropped. Record 3 clips (steps 1-4,
  5-8, 9-10), replaying the earlier steps unrecorded to reach each start state; export
  each with ``download: true`` (lands in ``~/Downloads``). ``find`` and ``form_input``
  add no frame. The clips chain: clip 1 ends on the IT Company form, clip 2 starts there.
* Screenshots time out after a full ``navigate`` or with a hidden window: wait about
  10 s and retry once, then ask the user to make Chrome visible.
* The operator ``<select>`` ignores clicks: ``find`` for its ref, then ``form_input``
  "contains" (default is "is in" / "=").
* In the field-path popup the path reopens at its last level: click the back arrow twice
  to reach the top, then type the field name.
* Do not click the search box to remove facets (clicks may land on a card and open a
  record): use the facet "x".
* After step 9 the *Companies* facet moves first, so the facet to edit changes position.
* Odoo 18 coordinates (viewport 1568x695, Contacts app), to be rechecked on each version:
  kanban (1475,62), list (1507,62), search dropdown toggle (1024,62), Group By Country
  (658,186), Companies filter (490,163), Add Custom Filter (509,302), field path (490,345),
  Country arrow (836,376), States arrow (847,280), State Name (666,477), value box
  (930,345), Add (387,426), Confirm (398,426), facet gear (571,62 first facet, 626,62
  when second), back arrow (640,189), IT Company row in the group (72,307), breadcrumb
  (86,52).

Build
-----

``SUBS=doc/filtering_video.subs CREDITS=doc/filtering_video.credits
doc/build_help_video.sh OUT.mp4 CLIP1.gif CLIP2.gif CLIP3.gif`` extracts the frames,
builds the main clip with the subtitles of the ``.subs`` file (lines
``seconds|text``), builds the scrolling credits clip from the ``.credits`` file and joins
them. The script is generic: ``doc/search_words_video.rst`` uses it too. Edit the
``.subs`` / ``.credits`` files when the Odoo version or the clip lengths change.

Publish
-------

* Odoo serves static files with ``Cache-Control: max-age=604800`` (7 days): a new
  recording MUST get a new file name (``filtering_v5.mp4``, ...); delete the old file.
* Update ``help-video`` in ``help/common/help_home.rst`` and ``help_home.it_IT.rst``
  (or the per-version help directory, e.g. ``help/v16_20``, if the page differs), the
  explanation text before it and the CHANGELOG.
* Upgrade the module and hard-reload to see it.
