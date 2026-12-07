.. _statusbar:

Statusbar
---------

The status bar at the top of the invoice shows where the invoice stands and
which button moves it to the next status.

.. help-version:: 10

   .. help-flow::
      :alt: Statuses of a customer invoice

      Draft --> Open : [`Validate`]
      Open --> Paid : [`Register Payment`]
      Draft --> Cancelled : [`Cancel Invoice`]
      Open --> Cancelled : [`Cancel Invoice`]
      Cancelled --> Draft : [`Reset to Draft`]

.. help-version:: 11

   .. help-flow::
      :alt: Statuses of a customer invoice

      Draft --> Open : [`Validate`]
      Open --> Paid : [`Register Payment`]
      Draft --> Cancelled : [`Cancel Invoice`]
      Open --> Cancelled : [`Cancel Invoice`]
      Cancelled --> Draft : [`Reset to Draft`]

.. help-version:: 12

   .. help-flow::
      :alt: Statuses of a customer invoice

      Draft --> Open : [`Validate`]
      Open --> Paid : [`Register Payment`]
      Draft --> Cancelled : [`Cancel`]
      Open --> Cancelled : [`Cancel`]
      Cancelled --> Draft : [`Reset to Draft`]

.. help-version:: 13

   .. help-flow::
      :alt: Statuses of a customer invoice

      Draft --> Posted : [`Post`]
      Posted --> Draft : [`Reset to Draft`]
      Draft --> Cancelled : [`Cancel Entry`]
      Cancelled --> Draft : [`Reset to Draft`]

.. help-version:: 14

   .. help-flow::
      :alt: Statuses of a customer invoice

      Draft --> Posted : [`Confirm`]
      Posted --> Draft : [`Reset to Draft`]
      Draft --> Cancelled : [`Cancel Entry`]
      Cancelled --> Draft : [`Reset to Draft`]

.. help-version:: >=15

   .. help-flow::
      :alt: Statuses of a customer invoice

      Draft --> Posted : [`Confirm`]
      Posted --> Draft : [`Reset to Draft`]
      Draft --> Cancelled : [`Cancel`]
      Cancelled --> Draft : [`Reset to Draft`]

.. help-version:: <13

   * *Draft*: the invoice can be freely changed; it has no number and no effect
     on the accounts. [`Validate`] moves it to *Open*.
   * *Open*: validated. Odoo assigned the :field:`number <number>` and wrote the
     journal entry. The invoice can no longer be changed, see *How to update an invoice*, and waits for its payment: the payments move it to *Paid*.
   * *Paid*: the payments cover the whole amount, nothing is left to pay.
   * *Cancelled*: the invoice no longer counts. [`Reset to Draft`] makes it a
     draft again; see *How to cancel or delete an invoice* for how an invoice
     becomes *Cancelled*.

   .. help-version:: 10

      With the *Allow pro-forma invoices* setting a draft can become
      *Pro-forma*: a draft sent to the customer before validation.

   .. help-version:: 12

      Between *Open* and *Paid* the invoice is *In Payment*: paid, waiting for
      the payment to be matched with the bank statement.

.. help-version:: >=13

   * *Draft*: the invoice can be freely changed and has no effect on the
     accounts. :version:`13|[\`Post\`];*|[\`Confirm\`]` moves it to *Posted*.
   * *Posted*: confirmed. Odoo assigned the :field:`number <name>` and the
     invoice counts in the accounts. The invoice can no longer be changed:
     [`Reset to Draft`] makes it a draft again, see *How to update an invoice*.
   * *Cancelled*: the invoice no longer counts. [`Reset to Draft`] makes it a
     draft again; see *How to cancel or delete an invoice* for how an invoice
     becomes *Cancelled*.

   .. help-version:: 13

      A ribbon shows the :field:`payment status <invoice_payment_state>`:
      *Not Paid*, *In Payment* or *Paid*.

   .. help-version:: >=14

      A ribbon shows the :field:`payment status <payment_state>`: *Not Paid*,
      *Partially Paid*, *In Payment* (paid, waiting for the bank statement),
      *Paid* or *Reversed* (cancelled by a credit note).
