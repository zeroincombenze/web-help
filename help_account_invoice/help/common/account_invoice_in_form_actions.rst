**Buttons**: the buttons at the top of the bill; each one appears only when the status of
the bill allows it.

:version:`<13|[\`Validate\`];13|[\`Post\`];*|[\`Confirm\`]` **Confirm the bill**

.. help-version:: <13

   Checks a *Draft* bill, assigns the :field:`number <number>` and writes the
   journal entry: the status becomes *Open*.

.. help-version:: >=13

   Checks a *Draft* bill and assigns the :field:`number <name>`: the status
   becomes *Posted*; [`Reset to Draft`] makes it editable again.

:version:`<18|[\`Register Payment\`];*|[\`Pay\`]` **Pay the vendor**

.. help-version:: <13

   Opens the payment window on an *Open* bill: choose journal, method, amount
   and date, then [`Validate`]; the bill becomes *Paid*.

.. help-version:: >=13

   Opens the payment window: choose journal, method, amount and date, then
   [`Create Payment`]. The bill becomes *Paid*, or *In Payment* until the
   bank statement matches it.

:version:`10|[\`Ask Refund\`];<13|[\`Ask for a Credit Note\`];<17|[\`Add Credit Note\`];*|[\`Credit Note\`]` **Record a vendor credit note**

On a :version:`<13|validated;*|posted` bill, not on a credit note: it creates
the credit note that corrects the bill, see *How to update a bill*.

:version:`10|[\`Cancel Bill\`];11|[\`Cancel Invoice\`];12|[\`Cancel\`];<15|[\`Cancel Entry\`];*|[\`Cancel\`]` **Cancel the bill**

The bill becomes *Cancelled* and no longer counts, see *How to cancel or delete
a bill*.

.. help-version:: 10

   On a validated bill the button is [`Cancel Invoice`].

:version:`<13|[\`Set to Draft\`];*|[\`Reset to Draft\`]` **Back to draft**

.. help-version:: <13

   Turns a *Cancelled* bill into a *Draft*, to change it and validate it again.

.. help-version:: >=13

   Turns a *Posted* or *Cancelled* bill into a *Draft*, to change it. It is
   missing in the journals that secure the posted entries.

.. help-version:: >=15

   [`Set as Checked`] **Mark the bill as reviewed**

   .. help-version:: <18

      Shown on a bill marked *To Check*: press it after reviewing the bill.

   .. help-version:: >=18

      Shown on a bill no longer in draft and not yet checked: press it after
      reviewing the bill.

.. help-version:: >=18

   [`Print`] **Print the bill**

   On a *Posted* bill it creates the PDF of the document.

   [`Lock`] **Secure the bill**

   Only when the journal secures the posted entries with a hash: it secures the
   *Posted* bill, which can no longer be reset to draft.
