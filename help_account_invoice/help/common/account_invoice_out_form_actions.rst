**Buttons**: the buttons at the top of the invoice; each one appears only when
the status of the invoice allows it.

:version:`<13|[\`Validate\`];13|[\`Post\`];*|[\`Confirm\`]` **Confirm the invoice**

.. help-version:: <13

   Checks a *Draft* invoice, assigns the :field:`number <number>` and writes
   the journal entry: the status becomes *Open*.

.. help-version:: >=13

   Checks a *Draft* invoice and assigns the :field:`number <name>`: the
   status becomes *Posted*; [`Reset to Draft`] makes it editable again.

:version:`<18|[\`Register Payment\`];*|[\`Pay\`]` **Register a payment**

.. help-version:: <13

   Opens the payment window on an *Open* invoice: choose journal, method,
   amount and date, then [`Validate`]; the invoice becomes *Paid*.

.. help-version:: >=13

   Opens the payment window: choose journal, method, amount and date, then
   [`Create Payment`]. The invoice becomes *Paid*, or *In Payment* until the
   bank statement matches it.

.. help-version:: 10

   [`PRO-FORMA`] **Make a pro-forma**

   With the *Allow pro-forma invoices* setting, on a *Draft* invoice: it
   becomes *Pro-forma*, a draft to send to the customer before validating it.

:version:`<12|[\`Send by Email\`];<18|[\`Send & Print\`];*|[\`Send\`]` **Send the invoice to the customer**

On :version:`<13|a validated;*|a posted` invoice it opens the sending window:
the invoice goes to the customer with its PDF, see *Report and export file*.

.. help-version:: 10-11,>=18

   :version:`10|[\`Print\`];11|[\`Print Invoice\`];*|[\`Print\`]` **Print the invoice**

   On :version:`<13|a validated;*|a posted` invoice it creates the PDF of the
   invoice.

.. help-version:: 10

   After the invoice was sent the button is [`Print Invoice`].

.. help-version:: >=12

   [`Preview`] **See the invoice as the customer does**

   Opens the invoice as it appears in the customer portal.

:version:`10|[\`Refund Invoice\`];<17|[\`Add Credit Note\`];*|[\`Credit Note\`]` **Record a credit note**

On :version:`<13|a validated;*|a posted` invoice, not on a credit note: it
creates the credit note that corrects the invoice, see *How to update an
invoice*.

:version:`<12|[\`Cancel Invoice\`];12|[\`Cancel\`];<15|[\`Cancel Entry\`];*|[\`Cancel\`]` **Cancel the invoice**

The invoice becomes *Cancelled* and no longer counts, see *How to cancel or
delete an invoice*.

[`Reset to Draft`] **Back to draft**

.. help-version:: <13

   Turns a *Cancelled* invoice into a *Draft*, to change it and validate it
   again.

.. help-version:: >=13

   Turns a *Posted* or *Cancelled* invoice into a *Draft*, to change it. It is
   missing in the journals that secure the posted entries.

.. help-version:: >=15

   [`Set as Checked`] **Mark the invoice as reviewed**

   .. help-version:: <18

      Shown on an invoice marked *To Check*: press it after reviewing the
      invoice.

   .. help-version:: >=18

      Shown on an invoice no longer in draft and not yet checked: press it
      after reviewing the invoice.

.. help-version:: >=18

   [`Lock`] **Secure the invoice**

   Only when the journal secures the posted entries with a hash: it secures the
   *Posted* invoice, which can no longer be reset to draft.
