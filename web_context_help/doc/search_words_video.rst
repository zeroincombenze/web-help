ImagineProcedure to record the "Searching several words" video (search_words_vN.mp4)
=============================================================================

Shown by the chapter *Searching several words* (label ``several_words``) of the help
home page (``help/common/help_home.rst`` and ``.it_IT``) with the ``help-video``
directive. Same method, pitfalls, coordinates, file-name rule and build script as
``filtering_video.rst``; only the data and the steps differ.

Before recording
----------------

* Chrome visible, user logged in, English interface, app *Contacts* in **kanban** view,
  no search facet, optional column *State* off.
* Demo contacts (all type Company, country Italy; created through the form, press Escape
  after typing the name: Partner Autocomplete opens a drop-down under it and a click on
  Street can pick a suggestion and rewrite the record):

  =================== ================ ===== ========================= =====================
  Name                Street           ZIP   City                      State
  =================== ================ ===== ========================= =====================
  Dr. Rossi Mario     V. Appia 1993    81055 Santa Maria Capua Vetere  Caserta
  Mario De Rossi      Via Appia 2017   81055 Santa Maria di C.V.       Caserta
  Rosso Forniture     Via Appia 2020   81055 S.Maria di Capua Vetere   Caserta
  Rossi e Bianchi     Via Appia 1960   81028 S. Maria a Vico           Caserta
  Mario Bianchi       Via Roma 59      27047 S.Maria della Versa       Pavia
  Rossini             Via del lago 59  28857 S. Maria Maggiore         Verbano Cusio Ossola
  =================== ================ ===== ========================= =====================

  plus *Good Water S.p.A.* (not in the help table any more, see ``filtering_video.rst``). The state "Verbania" does not
  exist: Odoo has "Verbano Cusio Ossola (IT)".

Steps and expected results
--------------------------

1. List view, add the *State* column (optional columns toggle at the right of the header,
   (1538,110); *State* (1432,322); close with Escape).
2. Search ``ross`` (click the search box (800,62), type, Enter): 5 records.
3. Remove the facet with Backspace, search ``Rossi``: 4 records.
4. Search ``Mario`` too (same field, joined by *or*, facet "Rossi or Mario"): 5 records.
5. Backspace, search ``Ross_ %``: 3 records (Dr. Rossi Mario, Rossi e Bianchi, Rosso
   Forniture).
6. Backspace, custom filter (dropdown (1024,62), *Add Custom Filter* (509,302)): field
   *Name* (type "Name" in the path popup, pick the first item (650,251)), operator
   "contains" and value Mario; *New Rule* (392,372), second rule *Name contains Rossi*
   (second field path (490,362), item (650,268)); change *any* (433,296) to *all*
   (426,328); Add (387,444): 2 records.
7. Remove the two facets (Backspace twice after clicking in the search input), search
   ``mario%rossi`` (1 record), then ``rossi%mario`` **without** removing the first: 2 records.

Pitfalls specific to this video
-------------------------------

* After selecting a field the operator select is re-rendered: run ``find`` *after* the
  selection to get the fresh ref, then ``form_input`` "contains"; with one rule the value
  box is at y=345, with two rules the rows are at y=326 and y=362 and the dialog is
  higher. The *New Rule* link needs the focus out of the value box: if the second rule
  does not appear, click it again.
* Clip 1 = steps 1-5 (18 frames), clip 2 = step 6 (first 37 frames, up to the 2-record
  result of the custom filter), clip 3 = step 7 (5 frames, recorded from a clean list).
  The build script also accepts a directory of numbered png frames instead of a gif, to
  use a trimmed clip.
* Subtitles ``doc/search_words_video.subs``, credits ``doc/search_words_video.credits``
  (frame numbers of the first clip map to 1.4 s each; check them on a contact sheet).
* Steps 1-5 (the first 18 frames) last 2.4 s per frame, the rest 1.4 s: build with
  ``SLOW_FRAMES=18 SLOW_SPF=2.4``; the subtitle times in the ``.subs`` file already
  include it (a slowed frame k starts at 2.4*k seconds).
* Build: ``SLOW_FRAMES=18 SLOW_SPF=2.4 SUBS=doc/search_words_video.subs CREDITS=doc/search_words_video.credits
  doc/build_help_video.sh static/description/search_words_v3.mp4 CLIP1.gif CLIP2_DIR CLIP3.gif``.
