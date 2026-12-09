.. _notices:

Important notices before starting
---------------------------------

Before creating a quotation make sure that these requirements are met; the
*See also* section links the help of each of them.

* The **customer**: the quotation takes the addresses, the :field:`payment
  terms <payment_term_id>` and the :field:`fiscal position
  <fiscal_position_id>` from the customer. A correct quotation starts from a
  correct contact.
* The **products**: each line takes the description, the price and the taxes of
  the product, and only a product marked as sellable can be chosen. Check the
  sales price and the taxes of the products you quote.
* The **taxes** of the products are configured: Odoo computes the totals from
  them.
* The **payment terms** the customer must get, if different from the usual
  ones.

.. help-version:: >=16

   * The **credit limit** of the customer, with the *Sales Credit Limit*
     accounting setting: on a quotation the form shows a warning above the order
     when the customer would exceed it.

.. help-version:: >=18

   Messages shown by the form while you work:

   * *Warning: This quote contains archived product(s)*: a product of the lines
     can no longer be sold; replace it before sending the quotation.
   * *Warning: this order might be a duplicate of*: another quotation or order of
     the same customer looks the same; open it from the message to compare.

.. help-if:: module = account

   * To **invoice** the order, the products have the *Invoicing Policy* you need
     (ordered or delivered quantities) and the accounting is set up: income
     accounts of the products and receivable account of the customer.
