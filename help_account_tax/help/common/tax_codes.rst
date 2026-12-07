.. _tax_codes:

Tax codes (advised)
~~~~~~~~~~~~~~~~~~~

The tax codes are free, but the following structure is advised, as in
the examples below. The codes must be short, because they are
printed on the lines of orders and invoices: write the code in
:field:`Label on Invoices <invoice_label>` (tab **Advanced Options**), which
the documents print instead of the :field:`tax name <name>`, and keep a
longer description in the name, which is what users choose on products and
invoice lines. For a percentage tax Odoo fills the label with the rate (e.g.
*22%*) when it is empty: replace it with the code.

* When the code refers to a VAT rate, use the rate, e.g. *22*.
* When the rule refers to a law other than DPR 633/1972, use the prefix *l*
  (lowercase L) followed by the law number, e.g. *l98* for law 98.
* When the tax is exempt, not taxable or similar (without VAT), use the
  prefix *a* followed by the article of the law; the paragraph may be added
  with the prefix *c*, e.g. *a17c6* for art. 17 paragraph 6.
* When the letter of the paragraph is needed too, add it, e.g. *a17c6b* for
  article 17, paragraph 6, letter b.
* The codes of the compensation taxes, e.g. the reverse charge VAT in the
  sales journal that offsets a reverse charge purchase, should start with a
  double *aa*, to tell them from a sales tax code, e.g. *aa17c6* for the
  self-invoice of a purchase under art. 17 paragraph 6.
* End the code with the suffix *v* for sales (*vendite*) or *a* for
  purchases (*acquisti*).

Examples of tax codes:

* *22v*: taxable sale 22%
* *a17c6ba*: not taxable purchase, art. 17 paragraph 6, letter b (reverse
  charge)
* *aa17c6bv*: sales VAT that offsets the purchase under art. 17 paragraph 6,
  letter b
* *l98a27a*: purchase without VAT, law 98/11, art. 27
* *l98a27v*: sale without VAT, law 98/11, art. 27
