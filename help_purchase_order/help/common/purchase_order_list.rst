.. help-page:: purchase_order_list
   :title: Purchase orders
   :model: purchase.order
   :view-type: list
   :priority: 96

Purchase orders
===============

Click on button [`Ready`] for help about how to use this help; click on
button [`FAQ`] for the most common solved questions.

.. _description:

Description
-----------

The list of the requests for quotation and of the purchase orders, depending on
the menu: what you asked the vendors for and what you ordered. Click a row to
open the order.

.. help-include:: purchase_order_list_fields.rst

.. help-include:: purchase_order_list_search.rst

.. help-include:: purchase_order_list_actions.rst

.. help-include:: topic_new_purchase_order.rst

.. help-include:: topic_duplicate_purchase_order.rst

.. help-include:: topic_update_purchase_order.rst

.. help-include:: topic_cancel_purchase_order.rst

.. help-include:: purchase_order_report.rst

.. help-include:: purchase_order_list_see_also.rst

.. help-include:: purchase_order_list_example.rst

.. _faq:

FAQ
---

Click on button [`Topic`] to return to the specific help page.

.. help-version:: <16

   .. help-question:: Why don't I find a request for quotation among the purchase orders?

      The menus split the documents: *Requests for Quotation* lists the RFQs not
      yet confirmed, *Purchase Orders* the orders to approve, confirmed, locked or
      cancelled.

   .. help-question:: Where are the cancelled orders?

      Cancelled orders are shown in grey: remove the filters, or group by status
      with a custom grouping.

   .. help-question:: Who created these requests for quotation?

      Most RFQs are created automatically by Odoo from the stock replenishment
      rules or the *Buy* route: the :field:`source document <origin>` shows what
      generated them.

.. help-version:: >=16

   .. help-question:: Why don't I see the orders of my colleagues?

      Remove the *My Purchases* or *My Orders* filter from the search bar.

   .. help-question:: Where are the cancelled orders?

      The *RFQs* and *Purchase Orders* filters hide them: remove the filters and
      group by status, or add a custom filter on the status.

.. help-include:: purchase_order_configure.rst

.. _footer:

Footer
------

Last update on 2026-12-09 07:03 · © 2026 Zeroincombenze srls <https://www.zeroincombenze.it>
