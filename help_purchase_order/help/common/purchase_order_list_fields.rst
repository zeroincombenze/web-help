.. _fields:

Main fields
-----------

**Main fields**: the columns of the list; click a row to open the order.

.. help-version:: <13

   * :field:`Reference <name>`, :field:`order date <date_order>` and
     :field:`vendor <partner_id>`: the number of the request or of the order,
     when it was made and who supplies the goods.
   * **Company**, in a multi-company database.
   * :field:`Source document <origin>`: the document the order comes from, e.g.
     a sale order or a reordering rule.
     :version:`>=12|The :field:\`buyer <user_id>\` follows the order.`
   * *Untaxed* and :field:`total <amount_total>`: the amounts of the order.
   * :field:`Status <state>`: where the order stands, see the form help.

.. help-version:: >=13

   * :field:`Reference <name>` and :field:`vendor <partner_id>`: the number of
     the request or of the order and who supplies the goods.
     :version:`>=14|The star of the *Priority* column marks the orders to
     handle first.`
   * :field:`Buyer <user_id>` and :field:`source document <origin>`: who
     follows the order and the document it comes from, e.g. a sale order or a
     reordering rule.
   * **Company**, in a multi-company database.
   * :field:`Total <amount_total>`: the amount of the order, taxes included.
   * :field:`Status <state>` in the *Requests for Quotation* list;
     :field:`billing status <invoice_status>` in the *Purchase Orders* list
     (*Nothing to Bill*, *Waiting Bills*, *Fully Billed*).
   * :version:`>=14|**Activities**: the next activity planned on the order.`
   * Hidden columns, shown from the menu at the right of the headers:
     :field:`vendor reference <partner_ref>` and :field:`untaxed amount
     <amount_untaxed>`\ :version:`>=18|, and the total in the currency of the
     company`.

* **Other fields**: click on button [`Fields`] for the help of all the other
  fields of the view.
