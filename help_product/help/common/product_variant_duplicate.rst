.. _duplicate:

How to duplicate a record
-------------------------

.. help-version:: <13

   #. Open the variant to copy and use **Action ‣ Duplicate**: Odoo creates a
      new product with the same name and a single variant, saves it at once
      and opens it.
   #. Change the :field:`name <name>`; the barcode is not copied.

.. help-version:: >=13

   A variant is not copied alone: duplicating it copies its whole product.

   #. Open the variant and use :version:`<17|**Action ‣ Duplicate**;*|the
      gear icon ‣ **Duplicate**`: Odoo copies its product, called *<name>
      (copy)*, with the attributes, creates the variants again and opens the
      first one.
   #. Change the :field:`name <name>`; the barcode and the vendors are not
      copied.

   The variant form opened from the **Variants** button of a product has no
   **Duplicate** command: duplicate the product instead.
