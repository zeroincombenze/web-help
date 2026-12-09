.. _actions:

Other actions
-------------

.. help-version:: 13-16

   [`Add Debit Note`] **How to create a debit note**

.. help-version:: 10-12

   **How to create a debit note**

.. help-version:: >=17

   [:Debit Note:] **How to create a debit note**

.. help-version:: <13

   No specific function: create a new invoice for the extra amount, quoting
   the original number.

.. help-version:: >=13

   .. help-if:: module != account_debit_note

      Needs the *Debit Notes* module, installed from the **Apps** menu.

   .. help-if:: module = account_debit_note

      On a *Posted* invoice press :version:`<17|[\`Add Debit Note\`];*|the
      gear icon ‣ **Debit Note**`, fill in the reason, date and journal,
      then [`Create Debit Note`]: a draft debit note opens, to correct and
      confirm.

   .. help-version:: >=18

      .. help-if:: module = l10n_it_edi_ndd_account_dn

         The e-invoice is sent with the document type *TD05*.

.. help-version:: >=17

   .. help-if:: module = l10n_it_edi

      :version:`17|[\`Send & Print\`];*|[\`Send\`]` **Send the invoice to the SdI**

      On a *Posted* invoice of an Italian company the send window has
      :version:`17|*Send To Tax Agency*;*|*Send to Tax Agency*` checked: confirm
      the window and the e-invoice XML goes to the SdI. [`Check Sending`]
      updates the status.
