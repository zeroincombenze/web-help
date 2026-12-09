.. _selection_actions:

Actions on the selected orders
------------------------------

**Purpose**: act on many orders at once. Select them with the check boxes of
the list; each action is also available on the single order, from its form.

.. help-version:: <14

   The list has no specific action on several orders: only the commands common
   to all the lists, **Export** and **Delete**.

.. help-version:: >=14

   [:Create Vendor Bills:] **Create the vendor bills**

   Select the confirmed orders to bill, then
   :version:`<=16|**Action ‣ Create Vendor Bills**;*|**Actions ‣ Create Vendor
   Bills**`: Odoo creates a draft bill for each vendor, with the lines of the
   selected orders. With no line to bill, e.g. goods not received yet when the
   product is billed on received quantity, Odoo shows an error. The action
   needs the accounting billing access rights.

.. help-version:: >=15

   [:Accrued Expense Entry:] **Accrued expense entry**

   Select the orders, then
   :version:`<=16|**Action ‣ Accrued Expense Entry**;*|**Actions ‣ Accrued
   Expense Entry**`: choose the date and the journal; the entry is created from
   the quantities received and not yet billed.

.. help-version:: >=18

   [:Confirm RFQ:] **Confirm the requests for quotation**

   Select the requests for quotation, then **Actions ‣ Confirm RFQ**: each one
   becomes a *Purchase Order*.

   [:Merge:] **Merge the requests for quotation**

   Select at least two requests for quotation (*RFQ* or *RFQ Sent*) of the same
   vendor, currency and destination, then **Actions ‣ Merge**: they are merged
   into the oldest one and the others are deleted.

.. help-version:: >=14

   :version:`<=16|**Action**;*|**Actions**` ‣ **Print** shows **Request for
   Quotation** and **Purchase Order**: see *Report and export file*.

:version:`<=16|**Action ‣ Export**;*|**Actions ‣ Export**` exports the
selected orders, see *Report and export file*; to delete them see *How to
cancel or delete record*.
