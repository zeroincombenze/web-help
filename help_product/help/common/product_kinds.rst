.. _kinds:

Kinds of products
~~~~~~~~~~~~~~~~~

Products can be classified by kind. The most common kinds are listed here,
but more specific kinds can be managed too. Stock control, lots and serial
numbers and routes need the Inventory app, the bill of materials the
Manufacturing app, the vendors list the Purchase app.

* **Commercial products**: both the :field:`purchase <purchase_ok>` and the
  :field:`sales <sale_ok>` checkboxes are on.

  * Stock control is advised (product type
    :version:`<12|*Stockable Product*;<=17|*Storable Product*;*|*Goods* with
    **Track Inventory**`).
  * Variants and tracking (:field:`lots or serial numbers <tracking>`) are
    optional; they have no bill of materials.
  * Supplied from stock or on order
    (:version:`<13|*Make To Order*;*|*Replenish on Order (MTO)*` route), with
    the *Buy* route.
  * The purchase and the sales descriptions may differ.
  * Entering the :field:`vendors <seller_ids>` with their prices and codes is
    advised.

.. help-if:: module = mrp

   * **Finished products** (made in-house): the :field:`sales <sale_ok>`
     checkbox is on.

     * Stock control is needed (product type
       :version:`<12|*Stockable Product*;<=17|*Storable Product*;*|*Goods*
       with **Track Inventory**`).
     * Variants and tracking are optional; they have a bill of materials.
     * Made from stock or on order, with the *Manufacture* route.

   * **Semi-finished components**: they exist only in manufacturing
     companies.

     * Stock control is needed, variants and tracking are optional.
     * They have a bill of materials and the *Manufacture* route, made from
       stock or on order.

   * **Raw materials**: they exist only in manufacturing companies; the
     :field:`purchase <purchase_ok>` checkbox is on.

     * Stock control is needed, variants and tracking are optional; they
       have no bill of materials.
     * Supplied from stock or on order, with the *Buy* route.
     * Entering the :field:`vendors <seller_ids>` with their prices and codes
       is advised.

* **Consumables**: materials whose stock cannot be controlled; the
  :field:`purchase <purchase_ok>` checkbox is on, the :field:`sales
  <sale_ok>` checkbox is optional.

  * No stock control (product type
    :version:`<=17|*Consumable*;*|*Goods* without **Track Inventory**`), no
    tracking and no bill of materials; variants are optional.
  * Entering the :field:`vendors <seller_ids>` with their prices and codes is
    advised.

* **Services** (product type *Service*): they never pass through the
  warehouse and are not written in delivery documents; they are sold and/or
  purchased.

  * They have no tracking and no bill of materials, and usually no variants.
  * When a service needs an identification number (e.g. a warranty number),
    code it as
    :version:`<12|*Consumable* or *Stockable Product*;<=17|*Consumable* or
    *Storable Product*;*|*Goods* with **Track Inventory**`, with tracking by
    serial number.

.. help-if:: module = purchase

   ⚠ **Caution!** Purchased products under stock control need the list of
   :field:`vendors <seller_ids>`: the first one is the default vendor. When
   the vendors list cannot be kept, enter a generic vendor, e.g. *\*\*
   undetermined vendor \*\**. Without it Odoo cannot create the requests for
   quotation that replenish the materials.
