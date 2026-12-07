.. _tax_codes:

Codifica dei codici IVA (consigliata)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La codifica dei codici IVA è libera, ma si consiglia di utilizzare la
seguente struttura, come negli esempi riportati sotto. I codici devono
essere sintetici perché sono riportati nelle righe della stampa di ordini e
fatture: scrivere il codice nell':field:`Etichetta su fatture
<invoice_label>` (scheda **Opzioni avanzate**), che i documenti stampano al
posto del :field:`nome imposta <name>`, e tenere una descrizione più estesa
nel nome, che è quello scelto sui prodotti e sulle righe delle fatture. Per
un'imposta a percentuale Odoo compila l'etichetta con l'aliquota (ad es.
*22%*) quando è vuota: sostituirla con il codice.

* Se il codice è inerente a un'aliquota IVA usare l'aliquota, ad es. *22*.
* Se la norma fa riferimento a una legge diversa dal DPR 633/1972 usare il
  prefisso *l* (elle minuscola) seguito dal numero di legge, ad es. *l98* per
  la legge 98.
* Se il codice è esente, non imponibile o assimilabile (senza IVA) usare il
  prefisso *a* seguito dall'articolo di legge; l'eventuale comma può essere
  aggiunto con il prefisso *c*, ad es. *a17c6* per art. 17 comma 6.
* Se è necessario inserire anche la lettera del comma, aggiungerla, ad es.
  *a17c6b* per articolo 17, comma 6, lettera b.
* I codici IVA per norme di compensazione, ad es. l'IVA in reverse charge nel
  registro delle vendite per compensare un acquisto in reverse charge,
  dovrebbero iniziare con una doppia *aa* per distinguerli dall'eventuale
  codice IVA di vendita, ad es. *aa17c6* per autofattura da acquisto art. 17
  comma 6.
* Terminare il codice IVA con il suffisso *v* per le vendite o *a* per gli
  acquisti.

Esempi di codici IVA:

* *22v*: vendita imponibile 22%
* *a17c6ba*: acquisto non imponibile art. 17 comma 6, lettera b (reverse
  charge)
* *aa17c6bv*: IVA vendite per compensazione acquisto art. 17 comma 6,
  lettera b
* *l98a27a*: acquisto senza IVA legge 98/11, art. 27
* *l98a27v*: vendita senza IVA legge 98/11, art. 27
