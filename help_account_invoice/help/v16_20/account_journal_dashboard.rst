.. help-page:: account_journal_dashboard
   :title: Accounting Dashboard
   :model: account.journal
   :view: account.account_journal_dashboard_kanban_view
   :view-type: kanban
   :priority: 96

Accounting Dashboard
====================

Click on button [`Ready`] for help about how to use this help; click on
button [`FAQ`] for the most common solved questions.

.. _description:

Description
-----------

.. help-if:: module != accountant

   The dashboard opened by **Invoicing ‣ Dashboard**.

.. help-if:: module = accountant

   The dashboard opened by **Accounting ‣ Dashboard**.

**Purpose**: follow the work of every accounting journal and start it from
one screen. There is a card for each journal of the selected companies.

.. help-version:: <19

   Journals are not created here: see *How to set up*.

A journal with no documents yet shows a hint, and you can drop files on a
card: invoices or bills on a sales or purchase card, statement files on a
bank card, attachments on a miscellaneous card.

.. help-include:: account_journal_dashboard_cards.rst

.. help-include:: account_journal_dashboard_search.rst

.. help-include:: account_journal_dashboard_card_menu.rst

.. help-version:: >=19

   .. _new_record:

   How to insert a new record
   --------------------------

   With the *Administrator* access right press [`New`] at the top left: an
   empty journal opens. Fill it in as described in *How to set up*.

.. _report:

Report and export file
----------------------

* The dashboard prints nothing and has no export: open the documents from a
  card (**⋮ ‣ View**) and print or export them from their list.
* **⋮ ‣ Reporting ‣ Invoices Analysis** on a sales card, **Bills Analysis** on
  a purchase card, opens the analysis of the invoices as pivot or graph.
* The charts of the cards are for display only: move the mouse over a bar or a
  point to read its amount.

.. help-include:: account_journal_dashboard_see_also.rst

.. help-include:: account_journal_dashboard_example.rst

.. _faq:

FAQ
---

Click on button [`Topic`] to return to the specific help page.

.. help-question:: Why don't I see the Dashboard menu?

   .. help-if:: module != account_accountant

      With the Invoicing app only, the menu is shown only to users with the
      technical right *Show Full Accounting Features*: the administrator sets
      it in developer mode in **Settings ‣ Users & Companies ‣ Users**, tab
      *Access Rights*. Without it the invoices are reached from the
      *Customers* and *Vendors* menus.

   .. help-if:: module = account_accountant

      The menu needs the *Invoicing & Banks* or *Administrator* access right:
      the administrator sets it in **Settings ‣ Users & Companies ‣ Users**,
      field *Invoicing*. With *Invoicing* the invoices are reached from the
      *Customers* and *Vendors* menus.

.. help-question:: Why is a journal missing from the dashboard?

   The dashboard opens with the *Favorites* filter, which shows only the
   journals marked with the ★ star. Remove the filter from the search bar to
   see all of them. The dashboard shows only the journals of the selected
   companies: tick the other companies in the company switcher of the top bar.
   An archived journal appears only with the *Archived* filter.

.. help-question:: Why is the dashboard empty?

   No chart of accounts is installed yet, so there are no journals: the empty
   dashboard shows a link to browse the charts of accounts of the available
   countries.

.. help-question:: Why do the balance and the last statement differ?

   The balance of the account counts every transaction, the statement only
   those up to its closing. They differ while some transactions are not yet in
   a statement, e.g. the ones imported after the last one.

.. help-version:: <18

   .. help-question:: What does Gaps in the sequence mean?

      Some numbers of the journal are missing, usually because of cancelled or
      deleted documents. Click the warning to list the entries concerned.

.. help-version:: >=18

   .. help-question:: What do Misc. Operations, Unhashed entries and Irregular Sequences mean?

      *Misc. Operations* are entries written directly on the bank account, not
      coming from a bank transaction nor from a payment, after the last
      statement; usually they are mistakes to check. *Irregular Sequences*
      warns that some numbers of the journal are missing or out of order since
      the last lock date, because of draft, cancelled or deleted documents.
      *Unhashed entries* warns that, on a journal with the inalterability hash,
      some posted entries are not secured yet. Click the warning to list the
      entries concerned.

.. help-question:: Why don't I see the star and Configuration in the ⋮ menu?

   They are at the bottom of the **⋮** menu, for the *Administrator* access
   right only.

.. help-question:: How do I post all the draft entries of a journal?

   On a miscellaneous card use **⋮ ‣ Operations ‣ Post All Entries**: after
   the confirmation every draft entry of the journal is posted. On the
   other cards open the documents from **⋮ ‣ View**, choose the *Draft*
   filter, select the documents and use **Actions ‣ Confirm Entries**.

.. help-include:: account_journal_dashboard_configure.rst

.. _footer:

Footer
------

Last update on 2026-12-09 06:57 · © 2026 Zeroincombenze srls <https://www.zeroincombenze.it>
