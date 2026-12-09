.. _fields:

Main fields and buttons
-----------------------

**Purpose**: read at a glance what each journal is waiting for, and start the
work from its card.

**Main fields**

* :field:`Journal name <name>`: click it to open the documents of the journal.
  With several companies selected, the company is shown too.
* :field:`Type <type>`: *Sales*, *Purchase*, *Bank*,
  :version:`<18|*Cash* or;*|*Cash*, *Credit Card* or` *Miscellaneous*; it decides the
  buttons and the figures of the card.
* :field:`Color <color>`: marks the card.
* **Other fields**: click on button [`Fields`] for the help of all the other
  fields of the view.

**Figures of sales and purchase cards**: click a figure to list its documents.

.. help-version:: <18

   * *Invoices to Validate* or *Bills to Validate*: the drafts.
   * *Unpaid Invoices* or *Bills to Pay*: posted and not fully paid.
   * *Late Invoices* or *Late Bills*: those past their due date.
   * *to check*: documents to be verified.

.. help-version:: >=18

   * *To Validate*: the drafts.
   * *Unpaid* (sales) or *To Pay* (purchase): posted and not fully paid.
   * *Late*: those past their due date.
   * :version:`18|*To Check*;*|*To Review*`: documents to be verified.

**Figures of bank and cash cards**

.. help-version:: 16

   * *Running Balance*: the balance of the account.
   * *Outstanding Payments/Receipts*: payments not yet matched with the bank.
   * *Latest Statement*: the ending balance of the last statement.

.. help-version:: 17-19

   * *Balance*: the balance of the account.
   * *Last Statement*: the ending balance of the last statement, when it
     differs from *Balance*.
   * *Payments*: payments not yet matched with the bank.

.. help-version:: >=20

   * *Balance*: the balance of the account.
   * *Outstanding payments*: payments not yet matched with the bank.

.. help-version:: >=17

   * *Misc. Operations*: entries written directly on the bank account; see
     *FAQ*.

.. help-version:: >=19

   * *Invalid Statement*: statements whose balances do not match; click to
     list them.

* The chart of a sales\ :version:`<18|, purchase`, bank or cash card shows how
  the amounts move in time; it is grey while the journal has no data.

.. help-version:: <18

   *Gaps in the sequence* warns that some numbers of the journal are missing.

.. help-version:: >=18

   *Irregular Sequences* and *Unhashed entries* warn about the numbering and
   the inalterability of the journal; see *FAQ*.

**Buttons**

.. help-version:: <18

   [`New Invoice`] **Create a customer invoice**

   Sales card: opens an empty invoice in this journal.

   [`Upload`] **Create a bill from a file**

   Purchase card: choose the file of the bill, a draft bill is created.

   [`Create Manually`] **Create a bill by hand**

   Purchase card: opens an empty vendor bill.

   [`Connect`] **Set up the bank**

   Bank card not set up yet: links the bank account.

.. help-version:: 16

   [`New Transaction`] **Write a cash movement**

   Cash card: adds a movement of the cash.

.. help-version:: 17

   [`New Transaction`] **Write a movement**

   Bank and cash cards: adds a movement by hand.

.. help-version:: <18

   [`New Entry`] **Create a journal entry**

   Miscellaneous card: opens an empty entry.

.. help-version:: >=18

   [`New`] **Create a document**

   Sales, purchase and miscellaneous cards: opens an empty customer invoice,
   vendor bill or journal entry.

   [`Upload`] **Create a bill from a file**

   Purchase card: choose the file of the bill, a draft bill is created.

   [`Transactions`] **Open the transactions**

   Bank, cash and credit card cards: the movements of the account.

   [`Bank Setup`] **Set up the bank**

   Bank card not set up yet: links the bank account.

.. help-version:: 18

   .. help-if:: module = account_accountant

      [`to reconcile`] **Match the transactions**

      The button shows how many transactions are still to be matched, and
      opens the bank reconciliation.

**⋮**, at the top right of a card, opens its menu: see *Actions on a journal
card*.
