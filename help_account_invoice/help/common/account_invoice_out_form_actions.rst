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
