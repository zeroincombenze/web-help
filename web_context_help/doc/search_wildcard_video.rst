Procedure to record the "Searching with the wildcard" video (search_wildcard_vN.mp4)
====================================================================================

Shown at the end of the chapter *Searching with the wildcard* (label ``wildcard``,
``help/common/search_wildcard.rst`` and ``.it_IT``, included in the help home page) with
the ``help-video`` directive. Same method, pitfalls, coordinates, file-name rule and
build script as ``filtering_video.rst``; same demo contacts as ``search_words_video.rst``.

Before recording
----------------

Chrome visible, Contacts in **list** view, no facet; the demo contacts of ``search_words_video.rst`` exist, plus *Alpha*, Via Grazia
Deledda, 090010, Domus De Maria, Cagliari (IT), Company, Italy (Partner Autocomplete
rewrites the name and the tax codes: fix them and save).

Steps and expected results
--------------------------

The filter is **modified**, never removed and rebuilt.

1. Dropdown (1024,62), *Add Custom Filter* (509,302), field path (490,345): the popup
   search box (700,216) must be clicked before typing "City" (typing right after opening
   goes nowhere); wait 2 s for the list, pick "City" (660,251); run ``find`` to get the
   operator select and ``form_input`` "contains"; value box (900,345) ``maria``; Add
   (387,426): 8 records.
2. Hover the facet (640,62), click its gear icon (571,62): dialog *Modify Condition*;
   triple-click the value (900,345), type ``S%Maria``, *Confirm* (399,426): 8 records.
3. Same, value ``S%Maria%C%V``: 4 records (Dr. Rossi Mario, Mario De Rossi, Rosso
   Forniture, Good Water S.p.A.).

Pitfalls
--------

* Never type into the page when the dialog did not open: a click that misses the dropdown
  opens a contact and the typing edits it (discard it with *Discard all changes*).
* Frames: 1-19 build the filter, 20-24 result 1, 25-30 edit, 31-35 result 2, 36-41 edit,
  42-43 result 3. Build at 2.2 s per frame: ``SEC_PER_FRAME=2.2
  SUBS=doc/search_wildcard_video.subs CREDITS=doc/search_wildcard_video.credits
  doc/build_help_video.sh static/description/search_wildcard_v2.mp4 CLIP.gif``.
