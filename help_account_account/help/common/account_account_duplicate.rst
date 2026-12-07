.. _duplicate:

How to duplicate a record
-------------------------

Open the account to copy and use
:version:`<17|**Action ‣ Duplicate**;*|the gear icon ‣ **Duplicate**`:
Odoo saves the copy at once and opens it.

.. help-version:: 10-11

   The copy has the code *<code> (copy)* and the same name: change the
   :field:`code <code>` and the :field:`name <name>`.

.. help-version:: 12-17

   When the code is a number, the copy gets the first free code going up by
   10 (e.g. *101000* gives *101010*) and the name *<name> (copy)*; any other
   code becomes :version:`<16|*<code> (copy)*;*|*<code>.copy*`, with the same
   name. Change the :field:`code <code>` and the :field:`name <name>`.

.. help-version:: >=18

   The copy gets the first free code after the original (e.g. *102100* gives
   *102101*) and the name *<name> (copy)*: change the :field:`code <code>`
   and the :field:`name <name>`.
