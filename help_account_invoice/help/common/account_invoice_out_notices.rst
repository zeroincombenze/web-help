.. _notices:

Important notices before starting
---------------------------------

Before creating an invoice make sure that these requirements are met; the
*See also* section links the help of each of them.

* The **customer**: the invoice takes the most important data from the
  customer. A correct invoice starts from a correct contact.
* The customer *Recipient code* (or *PEC e-mail*): needed to deliver the
  electronic invoice.
* The customer *VAT* and, if any, *Tax ID*: Odoo confirms the invoice even
  without them.
* The customer *bank account* (IBAN), if the payment terms require it.
* The **taxes** of the products are configured: each invoice line takes its
  taxes from them.
* The **accounts** of the chart of accounts, in particular the income account
  of the products (or of their category) and the receivable account of the
  customer.

.. help-if:: module = sale

   * To invoice a **sale order**, the order is confirmed and its products have
     the *Invoicing Policy* you need.
