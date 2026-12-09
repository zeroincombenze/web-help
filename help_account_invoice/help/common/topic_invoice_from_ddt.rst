.. help-if:: module = l10n_it_delivery_note, l10n_it_ddt, l10n_it_stock_ddt

   .. _delivery_note_invoice:

   How to create sale invoices from delivery note
   ----------------------------------------------

   **Purpose**: invoice the goods actually shipped to the customer, as written
   on the Italian delivery notes (DdT). One invoice may collect several
   delivery notes (*deferred invoicing*).

   .. help-if:: module = l10n_it_delivery_note

      The delivery note must be validated, hence numbered, and linked to a sale
      order. It is created from the validated delivery, in the [``Delivery Note``] tab
      with [`Create new`].

      .. help-version:: >=14

         Every product of the delivery note must have the invoicing policy
         *Delivered quantities*, otherwise Odoo refuses to create the invoice.

      **Steps, one delivery note**

      #. Open **Inventory ‣ Operations ‣ Delivery Notes** and open the
         validated delivery note.
      #. Press [`Create invoice`] (shown to the users of the Invoicing app):
         the invoice is created as a draft.

      .. help-version:: >=14

         **Steps, several delivery notes**

         #. Open **Inventory ‣ Operations ‣ Delivery Notes** and select the
            delivery notes of the period.
         #. Choose **Create invoices** in the
            :version:`<17|**Action**;*|**Actions** (gear icon)` menu.
         #. Check the *Invoice/Bill Date* and choose the method: *Only DN*
            invoices the lines of the delivery notes, *With Service* adds the
            services of their sale orders.
         #. Press [`Create Invoice`]. Odoo makes a separate invoice for each
            payment term.

      Then open the new invoices in **Invoicing ‣ Customers ‣ Invoices**, check
      them and confirm them, as described in *How to insert a new invoice*.
      The **Delivery Notes** smart button of the invoice opens its delivery
      notes.

      .. help-version:: >=16

         When a sale order of the delivery note has a return, Odoo does not
         invoice from the delivery note: invoice from the sale order.

      .. help-if:: module = l10n_it_ddt

         The invoices are grouped following the *DDT invoicing group* of each
         sale order, copied from the customer: one invoice per delivery note,
         per billing partner, per shipping partner, per sale order or per code
         group.

   .. help-version:: <13

      .. help-if:: module = l10n_it_ddt

         The delivery note (DdT) must be done and marked as to be invoiced.

         **Steps, selected delivery notes**

         #. Open the list of the DdT in **Inventory ‣ Operations** and select
            the delivery notes to invoice.
         #. Choose :version:`10|**Create Invoice**;11|**DDT Create
            Invoice**;*|**TD Create Invoice**` in the **Action** menu.
         #. Check the delivery notes, the journal and the invoice date, then
            press [`Create Invoice`].

         **Steps, all the delivery notes of a period**

         #. Open :version:`<12|**Sales ‣ Invoicing ‣ DDT
            Invoicing**;*|**Sales ‣ To Invoice ‣ TD Invoicing**`.
         #. Write the start date and the end date, the journal and the invoice
            date, then press [`Create`].
         #. Check the list of the delivery notes found and press
            [`Create Invoice`].

         The new invoices are drafts: check and validate them.

   .. help-if:: module = l10n_it_stock_ddt and module != l10n_it_delivery_note

      With the Italian delivery note of Odoo, the delivery gets its DDT number
      when it is validated. There is no command to invoice from the delivery
      note: invoice the sale order, as described in *Invoicing from sale
      order*, with the products on *Delivered quantities* so that only the
      shipped goods are invoiced. The **DDTs** smart button of the invoice
      opens the related deliveries.
