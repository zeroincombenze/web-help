.. _duplicate:

How to duplicate a record
-------------------------

#. Open the order to copy and use :version:`<17|**Action ‣ Duplicate**;*|the gear icon ‣
   **Duplicate**`: Odoo saves the copy at once
   and opens it.
#. The copy is a new quotation with its own number, dated today: it keeps
   the customer, the addresses, the pricelist, the payment terms and the
   order lines. The :field:`customer reference <client_order_ref>` and the
   expiration date of the original are not copied\ :version:`>=11|, nor are
   the down payment lines`.
#. Check the lines and the prices, then send or confirm the quotation as in
   *How to update a record*.

.. help-version:: >=17

   To copy several orders at once, select their lines in the list and use
   **Actions ‣ Duplicate**.
