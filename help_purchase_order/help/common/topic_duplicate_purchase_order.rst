.. _duplicate:

How to duplicate a record
-------------------------

#. Open the order to copy and use :version:`<17|**Action ‣ Duplicate**;*|the gear icon ‣
   **Duplicate**`: Odoo saves the copy at once
   and opens it.
#. The copy is a new request for quotation with its own number, dated today:
   it keeps the vendor and the order lines, whose scheduled dates are
   computed again. The :field:`vendor reference <partner_ref>` is not copied.
#. Check the lines, the prices and the dates, then send or confirm the
   request as in *How to update a record*.

.. help-version:: >=17

   To copy several orders at once, select their lines in the list and use
   **Actions ‣ Duplicate**.
