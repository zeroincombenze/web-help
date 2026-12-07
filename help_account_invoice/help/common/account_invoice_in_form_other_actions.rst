.. _actions:

Other actions
-------------

**Purpose**: the actions on a bill which are not part of the chapters above.

.. help-version:: 13-16

   [`Add Debit Note`] **How to create a debit note**

.. help-version:: 10-12

   **How to create a debit note**

.. help-version:: >=17

   [:Debit Note:] **How to create a debit note**

.. help-version:: <13

   No specific function: create a new bill for the extra amount, quoting the
   original number.

.. help-version:: >=13

   .. help-if:: module != account_debit_note

      Needs the *Debit Notes* module, installed from the **Apps** menu.

   .. help-if:: module = account_debit_note

      On a *Posted* bill press :version:`<17|[\`Add Debit Note\`];*|the
      gear icon ‣ **Debit Note**`, fill in the reason, date and journal,
      then [`Create Debit Note`]: a draft debit note opens, to correct and
      confirm.

   .. help-version:: >=18

      .. help-if:: module = l10n_it_edi_ndd_account_dn

         The e-invoice is sent with the document type *TD05*.

.. help-version:: >=17

   .. help-if:: module = l10n_it_edi

      :version:`17|[\`Send Tax Integration\`];*|[\`Send to SDI\`]` **Send the self-invoice to the SdI**

      On a *Posted* bill with reverse charge (e.g. from an EU vendor, taxes of
      the VJ tax grids) the button sends the self-invoice XML to the SdI. It
      disappears once the bill is sent.
