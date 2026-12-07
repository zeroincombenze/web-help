.. _selection_actions:

Actions on the selected bills
-----------------------------

**Purpose**: act on many bills at once. Select them with the check boxes of the
list; each action is also available on the single bill, from its form.

:version:`<13|[:Confirm Draft Invoices:];<18|[:Post entries:];*|[:Confirm Entries:]` **Confirm bills**

.. help-version:: <13

   Select the draft bills, then **Action ‣ Confirm Draft Invoices**: each one
   gets its number and its journal entry.

.. help-version:: >=13

   Select the draft bills, then :version:`<=16|**Action ‣ Post
   entries**;17|**Actions ‣ Post entries**;*|**Actions ‣ Confirm Entries**`:
   each one gets its number and its journal entry.

:version:`<14|[:Register Payment:];<18|[\`Register Payment\`];*|[\`Pay\`]` **Pay the vendors**

.. help-version:: <13

   Select the open bills, then **Action ‣ Register Payment**: choose journal
   and date, then [`Validate`]; they become *Paid*.

.. help-version:: 13

   Select the posted bills, then **Action ‣ Register Payment**: choose
   journal and date, then [`Create Payment`].

.. help-version:: >=14

   Select the posted bills: the button appears above the list. Choose
   journal, date and amount, then [`Create Payment`]; they become *Paid*.


.. help-version:: >=13

   [:Create Debit Note:] **How to create a debit note**

.. help-version:: <13

   **How to create a debit note**

.. help-version:: <13

   No specific function: create a new bill for the extra amount, quoting the
   original number.

.. help-version:: >=13

   .. help-if:: module != account_debit_note

      Needs the *Debit Notes* module, installed from the **Apps** menu.

   .. help-if:: module = account_debit_note

      Select the posted bills, then :version:`<=16|**Action ‣ Create Debit
      Note**;*|**Actions ‣ Create Debit Note**`: a draft debit note is
      created, to correct and confirm.

   .. help-version:: >=18

      .. help-if:: module = l10n_it_edi_ndd_account_dn

         The e-invoice is sent with the document type *TD05*.
