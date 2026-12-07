.. _selection_actions:

Actions on the selected invoices
--------------------------------

**Purpose**: act on many invoices at once. Select them with the check boxes of the
list; each action is also available on the single invoice, from its form.

:version:`<13|[:Confirm Draft Invoices:];<18|[:Post entries:];*|[:Confirm Entries:]` **Confirm invoices**

.. help-version:: <13

   Select the draft invoices, then **Action ‣ Confirm Draft Invoices**: each
   one gets its number and its journal entry.

.. help-version:: >=13

   Select the draft invoices, then :version:`<=16|**Action ‣ Post
   entries**;17|**Actions ‣ Post entries**;*|**Actions ‣ Confirm Entries**`:
   each one gets its number and its journal entry.

:version:`<14|[:Register Payment:];<18|[\`Register Payment\`];*|[\`Pay\`]` **Register a payment**

.. help-version:: <13

   Select the open invoices, then **Action ‣ Register Payment**: choose
   journal and date, then [`Validate`]; they become *Paid*.

.. help-version:: 13

   Select the posted invoices, then **Action ‣ Register Payment**: choose
   journal and date, then [`Create Payment`].

.. help-version:: >=14

   Select the posted invoices: the button appears above the list. Choose
   journal, date and amount, then [`Create Payment`]; they become *Paid*.

.. help-version:: >=13

   [:Reverse:] **Create a credit note**

   Select the posted invoices, then
   :version:`<=16|**Action ‣ Reverse**;*|**Actions ‣ Reverse**`: choose the
   reason, the journal and the date, then confirm; every invoice gets its
   credit note.

   .. help-version:: 13-16

      Choose the credit method: *Partial Refund* leaves the credit note in
      draft, *Full Refund* posts and reconciles it, the full refund with a new
      draft invoice also prepares the corrected invoice (not for invoices
      already reconciled).

   .. help-version:: >=17

      [`Reverse and Create Invoice`] also prepares a new draft invoice to
      correct. Only posted invoices of the same company can be reversed.

.. help-version:: >=14

   :version:`<17|[:Send & print:];17|[:Send & Print:];*|[\`Send\`]` **Send the invoices**

   .. help-version:: <17

      Select the posted invoices, then **Action ‣ Send & print**: choose the
      email and the print options in the window.

   .. help-version:: 17

      Select the posted invoices, then **Actions ‣ Send & Print**: choose the
      email and the print options in the window.

   .. help-version:: >=18

      Select the posted invoices and press [`Send`] above the list: choose the
      email and the print options in the window.

   .. help-version:: >=17

      .. help-if:: module = l10n_it_edi

         On an Italian company the window has
         :version:`17|*Send To Tax Agency*;*|*Send to Tax Agency*` checked:
         the e-invoice XML goes to the SdI.

.. help-version:: >=14

   :version:`<18|[:Print:];*|[:Download:]` **Download or print the documents**

   .. help-version:: <18

      Select the invoices, then :version:`<=16|**Action**;*|**Actions**` ‣
      **Print** ‣ **Invoices** (or *Invoices without Payment*): the PDF opens.

   .. help-version:: >=18

      Select the invoices, then **Actions ‣ Download ‣ PDF**: the PDF of the
      invoices is downloaded.

      .. help-if:: module = account_edi_ubl_cii

         **XML UBL** downloads the electronic invoice of those that have it.

      .. help-if:: module = l10n_it_edi

         **XML FatturaPA** downloads the e-invoice XML of those that have it.


.. help-version:: >=13

   [:Create Debit Note:] **How to create a debit note**

.. help-version:: <13

   **How to create a debit note**

.. help-version:: <13

   No specific function: create a new invoice for the extra amount, quoting
   the original number.

.. help-version:: >=13

   .. help-if:: module != account_debit_note

      Needs the *Debit Notes* module, installed from the **Apps** menu.

   .. help-if:: module = account_debit_note

      Select the posted invoices, then :version:`<=16|**Action ‣ Create
      Debit Note**;*|**Actions ‣ Create Debit Note**`: a draft debit note
      is created, to correct and confirm.

   .. help-version:: >=18

      .. help-if:: module = l10n_it_edi_ndd_account_dn

         The e-invoice is sent with the document type *TD05*.
