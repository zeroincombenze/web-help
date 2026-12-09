.. help-version:: <13

   .. help-page:: account_invoice_out_form
      :title: Customer invoice
      :model: account.invoice
      :view: account.invoice_form
      :view-type: form
      :priority: 96

.. help-version:: 13

   .. help-page:: account_invoice_out_form
      :title: Customer invoice
      :model: account.move
      :view: account.view_move_form
      :view-type: form
      :when: type = out_invoice, out_refund, out_receipt
      :priority: 96

.. help-version:: >=14

   .. help-page:: account_invoice_out_form
      :title: Customer invoice
      :model: account.move
      :view: account.view_move_form
      :view-type: form
      :when: move_type = out_invoice, out_refund, out_receipt
      :priority: 96

Customer invoice
================

Click on button [`Ready`] for help about how to use this help; click on
button [`FAQ`] for the most common solved questions.

.. _description:

Description
-----------

.. help-version:: <13

   An invoice asks the :field:`customer <partner_id>` to pay for goods or
   services. Its corrections are the :version:`10|**refunds**;*|**credit
   notes**`. Products, quantities, prices and taxes are listed in the
   [``Invoice Lines``] tab.

.. help-version:: >=13

   An invoice asks the :field:`customer <partner_id>` to pay for goods or
   services. Its corrections are the **credit notes**. Products, quantities,
   prices and taxes are listed in the [``Invoice Lines``] tab, the resulting
   debits and credits in the [``Journal Items``] tab.

   An invoice is a journal entry with an invoice type: the same form also shows
   the vendor bills and the plain journal entries, which have their own help.

.. help-include:: account_invoice_out_statusbar.rst

.. help-include:: account_invoice_out_notices.rst

.. help-include:: account_invoice_out_fields.rst

.. help-include:: account_invoice_out_form_actions.rst

.. help-include:: topic_new_invoice.rst

.. help-include:: topic_invoice_from_sale.rst

.. help-include:: topic_down_payment_invoice.rst

.. help-include:: topic_invoice_from_ddt.rst

.. help-include:: topic_duplicate_invoice.rst

.. help-include:: topic_update_invoice.rst

.. help-include:: topic_cancel_invoice.rst

.. help-include:: account_invoice_out_mistakes.rst

.. help-include:: account_invoice_out_report.rst

.. help-include:: account_invoice_out_form_other_actions.rst

.. help-include:: account_invoice_out_see_also.rst

.. help-include:: account_invoice_out_example.rst

.. _faq:

FAQ
---

Click on button [`Topic`] to return to the specific help page.

.. help-question:: Why can't I change the invoice?

   .. help-version:: <13

      A validated invoice is locked. Cancel it with [`Cancel Invoice`] and
      press [`Reset to Draft`]: the journal must allow cancelling entries, see
      *How to set up*. If it is paid, remove the payment first.

   .. help-version:: >=13

      A posted invoice is locked: press [`Reset to Draft`], change it and
      confirm it again. If the button is missing, the invoice is in a locked
      period or its journal secures the entries; issue a credit note instead.

.. help-question:: Why can't I delete the invoice?

   .. help-version:: <13

      Only draft or cancelled invoices that never received a number can be
      deleted. A validated invoice keeps its number: cancel it, or issue a
      credit note.

   .. help-version:: >=13

      Only draft invoices can be deleted, and only if their number is the last
      of the sequence, so that no gap is left. Reset it to draft and cancel it,
      or issue a credit note.

.. help-question:: How do I register a partial payment?

   Press :version:`<18|[\`Register Payment\`];*|[\`Pay\`]`
   and lower the amount. Choose *Keep open* to wait for the rest, or
   :version:`<14|*Mark invoice as fully paid*;*|*Mark as fully paid*` to write
   the difference off to an account, e.g. for bank fees.

.. help-question:: How do I cancel a paid invoice?

   Remove the payment first: in the payments under the totals, click the
   ⓘ icon of the payment and press [`Unreconcile`]. Then cancel the invoice,
   or issue a credit note.

.. help-question:: Why is the invoice still waiting for a payment I already registered?

   The payment was registered without the invoice, e.g. from the bank
   statement: the invoice shows it under the totals as an *outstanding
   credit*. Press [`Add`] next to the payment to use it.

   .. help-version:: >=12

      *In Payment* means the payment is registered but not yet matched with
      the bank statement: the invoice becomes *Paid* after the reconciliation.

.. help-question:: Can I write a negative quantity on an invoice line?

   Yes: a line with a negative quantity lowers the total of the invoice, e.g.
   for a returned item, a down payment already invoiced or an extra discount.
   Write the minus sign in the quantity and keep the unit price positive: the
   taxes of the line are lowered too. The total of the invoice must stay zero
   or positive, see the next question.

.. help-question:: What if the negative lines make the total negative?

   An invoice with a negative total is a credit note in disguise: the money
   goes to the customer, not from the customer.

   .. help-version:: 10

      Odoo 10.0 does not stop you, but do not validate it: the invoice would
      show the amount as due from the customer and [`Register Payment`] would
      propose to collect it, while the journal entry records the opposite.
      Correct the lines, or delete the draft and press [`Refund Invoice`] on
      the original invoice.

   .. help-version:: 11-12

      Odoo refuses to validate it: *You cannot validate an invoice with a
      negative total amount. You should create a credit note instead.*
      Correct the lines, or delete the draft and press [`Add Credit Note`] on
      the original invoice; a credit note with no original invoice is created
      in :version:`11|**Invoicing ‣ Sales ‣ Customer Credit Notes**;*|**Invoicing
      ‣ Customers ‣ Credit Notes**`.

   .. help-version:: >=13

      Odoo refuses to confirm it: *You cannot validate an invoice with a
      negative total amount. You should create a credit note instead. Use the
      action menu to transform it into a credit note or refund.* Correct the
      lines, or turn the draft into a credit note with
      :version:`<=14|**Action ‣ Switch into refund/credit note**;<=16|**Action
      ‣ Switch into invoice/credit note**;*|**Switch into invoice/credit
      note** in the menu under the gear icon`: Odoo changes the sign of the
      quantities, so the credit note has a positive total. A credit note of a
      posted invoice is created with
      :version:`<17|[\`Add Credit Note\`];*|**Credit Note**` on the invoice.

.. help-version:: 18

   .. help-include:: account_invoice_out_faq_einvoice.rst

.. help-question::
   :auto:

.. help-include:: account_invoice_out_configure.rst

.. _footer:

Footer
------

Last update on 2026-12-09 06:57 · © 2026 Zeroincombenze srls <https://www.zeroincombenze.it>
