.. help-if:: module = purchase

   .. _purchase_link:

   How to link purchase invoice to order
   -------------------------------------

   **Purpose**: connect a vendor bill to its purchase order when the bill is
   not created from the order, and follow what is still to be billed.

   Create the bill by hand, as described in *How to insert a new bill*, choose the vendor and then the order in the
   :version:`<12|*Add Purchase Order*;*|*Auto-Complete*` field of the bill
   (it is shown on a draft bill, to the users of the Purchase app): the lines
   of the order are loaded in the bill. :version:`>=13|The same field can also
   copy the lines of an old bill of the vendor.`

   *Partial billing*: bill only a part of the order (change the quantity of the
   lines, or receive the goods in several steps with the policy *On received
   quantities*): the order stays *Waiting Bills*. Press
   :version:`<12|the **Vendor Bills** smart button;*|[\`Create Bill\`]` again
   when the rest is to be billed: only the quantities not yet billed are
   proposed.

   The bill is linked to the order: the **Vendor Bills** smart button of the
   order opens its bills. :version:`>=18|On the bill, the **Purchases** smart
   button opens the orders and **Purchase Matching** matches the bill lines
   with the order lines, and on the order **Bill Matching** does the same.`
