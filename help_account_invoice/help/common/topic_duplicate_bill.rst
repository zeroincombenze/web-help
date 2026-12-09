.. _duplicate:

How to duplicate a bill
-----------------------

**Purpose**: create a new draft bill starting from a copy of an existing one.

**Steps**

#. Open the bill to copy and use
   :version:`<17|**Action ‣ Duplicate**;*|the gear icon ‣ **Duplicate**`: Odoo
   saves the copy at once and opens it.
#. Check the copy:

   .. help-version:: <13

      The copy is a draft bill with the same vendor, payment terms and lines;
      the invoice date, the due date, the number and the reference are empty:
      Odoo sets the number when the bill is validated. Write the vendor
      reference of the new bill.

   .. help-version:: >=13

      The copy is a draft with the same vendor, payment terms and lines,
      without number; the invoice date, the due date and the references are
      empty: Odoo sets the number when the bill is confirmed. Write the vendor
      reference of the new bill.

   .. help-version:: >=14

      When the date of the original is in a locked period, the accounting date
      of the copy is moved after the lock date.

#. Check the lines and the amounts, then go on as in *How to update a bill*.
