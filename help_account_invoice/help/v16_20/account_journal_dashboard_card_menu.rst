.. _selection_actions:

Actions on a journal card
-------------------------

**Purpose**: the menu of a card lists the documents of the journal, creates
new ones and sets up the card, without leaving the dashboard.

Click **⋮**, at the top right of a card when the mouse is on it. The entries
depend on the type of the journal and on your access rights.

**Sales and purchase journals**

[:Invoices:] or [:Bills:] **List the documents**

The customer invoices (sales) or vendor bills (purchase) of the journal.

[:Credit Notes:] or [:Refund:] **List the credit notes**

The customer credit notes (sales) or vendor refunds (purchase).

[:Journal Items:] **List the accounting lines**

The debit and credit lines of the journal;
:version:`<18|in developer mode only;*|only with *Show Full Accounting Features*`.

[:Invoice:] or [:Bill:] **Create a document**

Opens an empty customer invoice or vendor bill in this journal.

[:Credit Note:] or [:Refund:] **Create a credit note**

Opens an empty customer credit note or vendor refund in this journal.

[:Upload Invoices:] **Create invoices from files**

Sales card only: choose one or more files, each one becomes a draft invoice.

[:Invoices Analysis:] or [:Bills Analysis:] **Analyse the amounts**

Opens the analysis as pivot or graph; not shown with the *Invoicing* right
alone.

.. help-version:: 18

   .. help-if:: module = account_accountant

      [:Payments Matching:] **Match documents and payments**

      The lines of the partners still to be matched; only with *Show Full
      Accounting Features*.

   .. help-if:: module = account_reports

      [:Aged Receivables:] or [:Aged Payables:] **Check the due dates**

      The amounts not yet collected (sales) or paid (purchase), by age.

:version:`<18|**Bank and cash journals**;*|**Bank, cash and credit card journals**`

.. help-version:: 16

   [:Statements:] **List the statements**

   The statements of the journal.

   [:Cust. Payments:], [:Vendor Payments:] or [:Internal Transfers:]
   **List the payments**

   The money received, paid or moved between your own accounts.

   [:Journal Items:] **List the accounting lines**

   The debit and credit lines of the journal.

   [:Cust. Payment:], [:Vendor Payment:] or [:Internal Transfer:]
   **Register money**

   Opens an empty payment or transfer; only with *Show Full Accounting
   Features*.

   [:Reconciliation Models:] **Set up the matching rules**

   The rules that propose how to match the transactions of this journal;
   *Administrator* only.

.. help-version:: >=17

   :version:`17-19|[:Statements:] (bank, credit card) or [:Cash Registers:] (cash);*|[:Statements:]`
   **List the statements**

   The statements of the journal.

   [:Payments:] **List the payments**

   All the payments of the journal.

.. help-version:: 17

   [:New Transaction:] **Write a bank transaction**

   Bank card only: adds by hand a movement of the account; only with *Show
   Full Accounting Features*.

.. help-version:: >=17

   [:Customer Payment:] **Register money received**

   Opens an empty customer payment on this journal.

   [:Vendor Payment:] **Register money paid**

   Opens an empty vendor payment on this journal.

.. help-version:: 17

   Both are shown only with *Show Full Accounting Features*.

.. help-version:: >=18

   Both are not shown with the *Invoicing* right alone.

.. help-version:: 18

   .. help-if:: module = account_accountant

      [:Transactions:] **List the transactions**

      The movements of the account.

   .. help-if:: module = account_bank_statement_import

      [:Import File:] **Load a bank statement**

      Bank card only: reads the file downloaded from the bank.

   .. help-if:: module = account_batch_payment

      [:Batch Deposit:] **Group payments**

      Bank card only: collects several payments in one deposit.

   .. help-if:: module = account_reports

      [:Reconciliation Report:] **Check the bank balance**

      Compares the balance of the account with the accounting.

.. help-version:: >=19

   [:Models:] **Set up the reconciliation models**

   The models that propose how to match the transactions.

.. help-version:: >=20

   [:Matching Rules:] **Set up the matching rules**

   The rules that match the transactions automatically.

   [:Analysis:] **Analyse the cash flow**

   The movements of the journal as a report.

**Miscellaneous journals**

[:Journal Entries:] **List the entries**

All the entries of the journal.

[:Entries to Review:] **List the draft entries**

The entries not posted yet.

[:Journal Items:] **List the accounting lines**

In developer mode only.

[:Journal Entry:] **Create an entry**

Opens an empty journal entry; only with *Show Full Accounting Features*.

[:Post All Entries:] **Post the drafts**

Asks for confirmation, then posts the draft entries of the journal; only with
*Show Full Accounting Features*. Check the drafts before: a posted entry can
no longer be changed freely.

**Every card**

* The colours mark the card.
* **☆** adds the journal to the favorites or removes it, see *Suggestions for
  search*; *Administrator* only.

[:Configuration:] **Open the journal**

The journal form, see *How to set up*; *Administrator* only.

.. help-version:: 18

   .. help-if:: module = account_online_synchronization

      [:Connect bank:] **Link the bank**

      Bank card, when offered: starts the automatic download of the
      transactions.
