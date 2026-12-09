.. help-page:: sale_order_form
   :title: Sale order
   :model: sale.order
   :view-type: form
   :priority: 96

Sale order
==========

Click on button [`Ready`] for help about how to use this help; click on
button [`FAQ`] for the most common solved questions.

.. _description:

Description
-----------

A sale order starts as a **quotation**: a proposal sent to the
:field:`customer <partner_id>` listing products, quantities and prices.
When the customer accepts it, the quotation is confirmed and becomes a
**sales order**, from which Odoo creates the deliveries and the invoices.
The :field:`status <state>` bar at the top shows where the document stands.

.. help-include:: sale_order_statusbar.rst

.. help-include:: sale_order_notices.rst

.. help-include:: sale_order_fields.rst

.. help-include:: topic_new_sale_order.rst

.. help-include:: topic_duplicate_sale_order.rst

.. help-include:: topic_update_sale_order.rst

.. help-include:: topic_cancel_sale_order.rst

.. help-include:: sale_order_report.rst

.. help-include:: sale_order_see_also.rst

.. help-include:: sale_order_example.rst

.. _faq:

FAQ
---

Click on button [`Topic`] to return to the specific help page.

.. help-question:: Why can't I create the invoice?

   The order must be confirmed first. With the *delivered quantities* invoicing
   policy, the goods must also be delivered: validate the delivery, then press
   [`Create Invoice`] again.

.. help-question:: How do I change a confirmed order?

   Quantities and new lines can be changed directly, see *How to update a
   record*.
   If the order is locked, unlock it first. To change it a lot, cancel it,
   press [`Set to Quotation`], change it and confirm it again.

.. help-question:: Why can't I delete an order line?

   Once the order is confirmed its lines are kept to track deliveries and
   invoices: set the quantity to 0 instead.

.. help-question:: Why can't I delete the order?

   Only quotations not yet sent and cancelled orders can be deleted: cancel
   the order first.

.. help-question::
   :auto:

.. help-include:: sale_order_configure.rst

.. _footer:

Footer
------

Last update on 2026-12-09 07:10 · © 2026 Zeroincombenze srls <https://www.zeroincombenze.it>
