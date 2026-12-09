.. _statusbar:

Statusbar
---------

The status bar at the top of the order shows where the document stands and
which button moves it to the next status.

.. help-version:: 10

   .. help-flow::
      :alt: Statuses of a sale order

      Quotation --> [`Quotation Sent`] : [`Send by Email`]
      Quotation --> [`Sales Order`] : [`Confirm Sale`]
      [`Quotation Sent`] --> [`Sales Order`] : [`Confirm Sale`]
      [`Sales Order`] --> Locked : [`Lock`]
      Quotation --> Cancelled : [`Cancel`]
      [`Quotation Sent`] --> Cancelled : [`Cancel`]
      [`Sales Order`] --> Cancelled : [`Cancel`]
      Cancelled --> Quotation : [`Set to Quotation`]

.. help-version:: 11

   .. help-flow::
      :alt: Statuses of a sale order

      Quotation --> [`Quotation Sent`] : [`Send by Email`]
      Quotation --> [`Sales Order`] : [`Confirm Sale`]
      [`Quotation Sent`] --> [`Sales Order`] : [`Confirm Sale`]
      [`Sales Order`] --> Locked : [`Lock`]
      Locked --> [`Sales Order`] : [`Unlock`]
      Quotation --> Cancelled : [`Cancel`]
      [`Quotation Sent`] --> Cancelled : [`Cancel`]
      [`Sales Order`] --> Cancelled : [`Cancel`]
      Cancelled --> Quotation : [`Set to Quotation`]

.. help-version:: 12

   .. help-flow::
      :alt: Statuses of a sale order

      Quotation --> [`Quotation Sent`] : [`Send by Email`]
      Quotation --> [`Sales Order`] : [`Confirm`]
      [`Quotation Sent`] --> [`Sales Order`] : [`Confirm`]
      [`Sales Order`] --> Locked : [`Lock`]
      Locked --> [`Sales Order`] : [`Unlock`]
      Quotation --> Cancelled : [`Cancel`]
      [`Quotation Sent`] --> Cancelled : [`Cancel`]
      [`Sales Order`] --> Cancelled : [`Cancel`]
      Cancelled --> Quotation : [`Set to Quotation`]

.. help-version:: 13-16

   .. help-flow::
      :alt: Statuses of a sale order

      Quotation --> [`Quotation Sent`] : [`Send by Email`]
      Quotation --> [`Sales Order`] : [`Confirm`]
      [`Quotation Sent`] --> [`Sales Order`] : [`Confirm`]
      [`Sales Order`] --> Locked : [`Lock`]
      Locked --> [`Sales Order`] : [`Unlock`]
      Quotation --> Cancelled : [`Cancel`]
      [`Quotation Sent`] --> Cancelled : [`Cancel`]
      [`Sales Order`] --> Cancelled : [`Cancel`]
      Cancelled --> Quotation : [`Set to Quotation`]

.. help-version:: >=17

   .. help-flow::
      :alt: Statuses of a sale order

      Quotation --> [`Quotation Sent`] : [`Send by Email`]
      Quotation --> [`Sales Order`] : [`Confirm`]
      [`Quotation Sent`] --> [`Sales Order`] : [`Confirm`]
      Quotation --> Cancelled : [`Cancel`]
      [`Quotation Sent`] --> Cancelled : [`Cancel`]
      [`Sales Order`] --> Cancelled : [`Cancel`]
      Cancelled --> Quotation : [`Set to Quotation`]

* *Quotation*: the order can be freely changed; it is a proposal to the
  customer with no effect on deliveries and invoices. [`Send by Email`] sends
  it to the customer and moves it to *Quotation Sent*.
  :version:`>=12|[\`Preview\`] shows the page the customer sees.`
* *Quotation Sent*: the customer has the quotation. It can still be changed.
  :version:`<12|[\`Confirm Sale\`];*|[\`Confirm\`]` moves it to *Sales
  Order*, or the customer confirms it online.
* *Sales Order*: confirmed. Odoo creates the deliveries and the invoices are
  created with [`Create Invoice`]. A confirmed order can no longer be changed
  freely, see *How to update a record*.
* *Cancelled*: the order no longer counts. [`Set to Quotation`] makes it a
  quotation again; see *How to cancel or delete record* for how an order
  becomes *Cancelled*.

.. help-version:: <17

   * *Locked*: [`Lock`] freezes a confirmed order: it can no longer be changed,
     but it can still be invoiced and delivered.
     :version:`10|;*|[\`Unlock\`] makes it a *Sales Order* again.`
     :version:`>=13|The button is shown with the *Lock Confirmed Sales*
     setting.`

.. help-version:: >=17

   A confirmed order can also be *locked* (*Lock Confirmed Sales* setting):
   [`Lock`] freezes it, it can no longer be changed or cancelled, but it can
   still be invoiced and delivered; [`Unlock`] undoes it. A locked order keeps
   its *Sales Order* status.
