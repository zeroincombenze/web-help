.. _statusbar:

Statusbar
---------

The status bar at the top of the bill shows where the bill stands and which
button moves it to the next status.

.. help-version:: 10

   .. help-flow::
      :alt: Statuses of a vendor bill

      Draft --> Open : [`Validate`]
      Open --> Paid : [`Register Payment`]
      Draft --> Cancelled : [`Cancel Bill`]
      Open --> Cancelled : [`Cancel Invoice`]
      Cancelled --> Draft : [`Set to Draft`]

.. help-version:: 11

   .. help-flow::
      :alt: Statuses of a vendor bill

      Draft --> Open : [`Validate`]
      Open --> Paid : [`Register Payment`]
      Draft --> Cancelled : [`Cancel Invoice`]
      Open --> Cancelled : [`Cancel Invoice`]
      Cancelled --> Draft : [`Set to Draft`]

.. help-version:: 12

   .. help-flow::
      :alt: Statuses of a vendor bill

      Draft --> Open : [`Validate`]
      Open --> [`In Payment`] : [`Register Payment`]
      [`In Payment`] --> Paid : bank statement
      Draft --> Cancelled : [`Cancel`]
      Open --> Cancelled : [`Cancel`]
      Cancelled --> Draft : [`Set to Draft`]

.. help-version:: 13

   .. help-flow::
      :alt: Statuses of a vendor bill

      Draft --> Posted : [`Post`]
      Posted --> Draft : [`Reset to Draft`]
      Draft --> Cancelled : [`Cancel Entry`]
      Cancelled --> Draft : [`Reset to Draft`]

.. help-version:: 14

   .. help-flow::
      :alt: Statuses of a vendor bill

      Draft --> Posted : [`Confirm`]
      Posted --> Draft : [`Reset to Draft`]
      Draft --> Cancelled : [`Cancel Entry`]
      Cancelled --> Draft : [`Reset to Draft`]

.. help-version:: >=15

   .. help-flow::
      :alt: Statuses of a vendor bill

      Draft --> Posted : [`Confirm`]
      Posted --> Draft : [`Reset to Draft`]
      Draft --> Cancelled : [`Cancel`]
      Cancelled --> Draft : [`Reset to Draft`]

.. help-version:: <13

   The buttons that cancel a validated bill need the *Cancel Journal Entries*
   module, see *How to cancel or delete a bill*.

.. help-version:: <13

   * *Draft*: the bill can be freely changed; it has no number and no effect on
     the accounts. [`Validate`] moves it to *Open*.
   * *Open*: validated. Odoo assigned the :field:`number <number>` and wrote the
     journal entry. The bill can no longer be changed, see *How to update a bill*, and waits for its payment: the payments move it to *Paid*.
   * *Paid*: the payments cover the whole amount, nothing is left to pay.
   * *Cancelled*: the bill no longer counts. [`Set to Draft`] makes it a draft
     again; see *How to cancel or delete a bill* for how a bill becomes
     *Cancelled*.

   .. help-version:: 12

      Between *Open* and *Paid* the bill is *In Payment*: paid, waiting for the
      payment to be matched with the bank statement.

.. help-version:: >=13

   * *Draft*: the bill can be freely changed and has no effect on the
     accounts. :version:`13|[\`Post\`];*|[\`Confirm\`]` moves it to *Posted*.
   * *Posted*: confirmed. Odoo assigned the :field:`number <name>` and the bill
     counts in the accounts. The bill can no longer be changed: [`Reset to
     Draft`] makes it a draft again, see *How to update a bill*.
   * *Cancelled*: the bill no longer counts. [`Reset to Draft`] makes it a
     draft again; see *How to cancel or delete a bill* for how a bill becomes
     *Cancelled*.

   .. help-version:: 13

      A ribbon shows the :field:`payment status <invoice_payment_state>`: *Not
      Paid*, *In Payment* or *Paid*.

   .. help-version:: >=14

      A ribbon shows the :field:`payment status <payment_state>`: *Not Paid*,
      *Partially Paid*, *In Payment* (paid, waiting for the bank statement),
      *Paid* or *Reversed* (cancelled by a credit note).
