.. _mistakes:

Common mistakes
---------------

.. help-version:: <13

   * **The invoice cannot be validated because its total is below zero.**
     :version:`10|Odoo 10.0 does not stop it, but do not validate it: create a
     refund instead.;*|Odoo refuses to validate it: create a credit note
     instead.`
   * **The cancel button is missing.** The
     *Cancel Journal Entries* module is not installed, or the journal has no
     *Allow Cancelling Entries* option.\ :version:`<12| An invoice paid even in
     part cannot be cancelled until its payments are unreconciled.` See
     *How to cancel or delete an invoice*.
   * **The invoice date is before the last invoice.** Odoo has no rule on the
     order of the dates itself, but it refuses a date in a locked period (*You
     cannot add/modify entries prior to and inclusive of the lock date*). Use a
     date after the lock date.
   * **The invoice date is in the future.** Odoo does not refuse it: the invoice
     is booked in the future period, so it does not count in the current one.
     Check the date before confirming.
   * **The invoice date is empty.** Odoo does not refuse it: on
     :version:`<13|validation;*|confirmation` it sets the date to today. Fill it
     in when the invoice must carry another date.
   * **The payment terms are missing.** Odoo does not refuse it: the due date
     is the invoice date, so the invoice is due at once. Choose the
     :field:`payment terms <payment_term_id>` of the customer, or set the due date by hand.
   * **The fiscal position is missing.** Odoo does not refuse it: the taxes of
     the products are used as they are, with no replacement (no exemption, no
     reverse charge). Set the :field:`fiscal position <fiscal_position_id>`
     before :version:`<13|validating;*|confirming`: the taxes of the lines are
     replaced when it is chosen.
   * **A validated invoice cannot be changed or deleted.** Cancel it, change it
     and validate it again, or correct it with a refund; see *How to update an invoice*.

.. help-version:: >=13

   * **The invoice cannot be confirmed because its total is below zero.** Odoo
     refuses to confirm it: create a credit note instead.
   * The [`Reset to Draft`] button **is missing or refused.** The date is in a locked
     period, or the journal hashes its entries (inalterability): issue a credit
     note instead. See *How to update an invoice*.
   * **The invoice date is before the last invoice.** Odoo has no rule on the
     order of the dates itself, but it refuses a date in a locked period (*You
     cannot add/modify entries prior to and inclusive of the lock date*), and
     from version 14 a date that falls in another sequence period than the
     number (the message says that the date does not match, or is not aligned
     with, the sequence number). Use a date after the lock date and in the
     period of the last number, or clear the number as the message says.
   * **The invoice date is in the future.** Odoo does not refuse it: the invoice
     is booked in the future period, so it does not count in the current one.
     Check the date before confirming.
   * **The invoice date is empty.** Odoo does not refuse it: on
     :version:`<13|validation;*|confirmation` it sets the date to today. Fill it
     in when the invoice must carry another date.
   * **The payment terms are missing.** Odoo does not refuse it: the due date
     is the invoice date, so the invoice is due at once. Choose the
     :field:`payment terms <invoice_payment_term_id>` of the customer, or set the due date by hand.
   * **The fiscal position is missing.** Odoo does not refuse it: the taxes of
     the products are used as they are, with no replacement (no exemption, no
     reverse charge). Set the :field:`fiscal position <fiscal_position_id>`
     before :version:`<13|validating;*|confirming`: the taxes of the lines are
     replaced when it is chosen.
   * **A posted invoice cannot be deleted.** Cancel it instead: only draft or
     cancelled invoices can be deleted, and from version 15 an invoice with a
     number only when it is the last of the journal sequence. See *How to cancel or delete an invoice*.
