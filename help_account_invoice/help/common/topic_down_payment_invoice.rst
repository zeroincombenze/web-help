.. help-if:: module = sale

   .. _down_payment:

   Create down payment invoice from sale order
   -------------------------------------------

   **Purpose**: ask the customer for an advance on a confirmed sale order, as a
   percentage or a fixed amount of the order total; the advance is deducted from
   the final invoice of the order.

   **Steps**

   #. Open the confirmed sale order and press [`Create Invoice`].
   #. In the window choose *Down payment (percentage)* or *Down payment (fixed
      amount)*.
   #. Write the amount: the percentage of the order total, or the fixed amount
      in the order currency. Odoo refuses an amount that is not positive (*The
      value of the down payment amount must be positive*).
   #. Press :version:`10-12|[\`Create and View Invoices\`];13-16|[\`Create and
      View Invoice\`];17|[\`Create Draft Invoice\`];*|[\`Create Draft\`]`: the
      down payment invoice opens as a draft, with the order number as *Source
      Document* and one line of the down payment.
   #. Check the invoice and confirm it, as described in *How to insert a new
      invoice*, then send it to the customer. Only confirmed down payments are
      deducted later.
   #. To invoice the rest of the order, press [`Create Invoice`] again and
      choose the regular invoice:

      .. help-version:: <13

         choose *Invoiceable lines (deduct down payments)*: the down payments
         already invoiced are subtracted.

      .. help-version:: 13-17

         keep *Deduct down payments* checked (it is shown when the order has
         down payments): the down payments already invoiced are subtracted.

      .. help-version:: >=18

         Odoo subtracts the confirmed down payments by itself, in a *Down
         Payments* section of the invoice.
