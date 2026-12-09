.. _fields:

Campi principali
----------------

**Campi principali**: le colonne dell'elenco; fare clic su una riga per aprire
l'ordine.

.. help-version:: <13

   * :field:`Riferimento <name>`, :field:`data ordine <date_order>` e
     :field:`fornitore <partner_id>`: il numero della richiesta o dell'ordine,
     quando è stato fatto e chi fornisce la merce.
   * **Azienda**, in un database multiazienda.
   * :field:`Documento di origine <origin>`: il documento da cui nasce l'ordine,
     ad es. un ordine di vendita o una regola di riordino.
     :version:`>=12|L':field:\`acquirente <user_id>\` segue l'ordine.`
   * *Imponibile* e :field:`totale <amount_total>`: gli importi dell'ordine.
   * :field:`Stato <state>`: a che punto è l'ordine, vedere l'aiuto della
     maschera.

.. help-version:: >=13

   * :field:`Riferimento <name>` e :field:`fornitore <partner_id>`: il numero
     della richiesta o dell'ordine e chi fornisce la merce.
     :version:`>=14|La stella della colonna *Priorità* segnala gli ordini da
     gestire per primi.`
   * :field:`Acquirente <user_id>` e :field:`documento di origine <origin>`: chi
     segue l'ordine e il documento da cui nasce, ad es. un ordine di vendita o
     una regola di riordino.
   * **Azienda**, in un database multiazienda.
   * :field:`Totale <amount_total>`: l'importo dell'ordine, imposte incluse.
   * :field:`Stato <state>` nell'elenco *Richieste di preventivo*;
     :field:`stato fatturazione <invoice_status>` nell'elenco *Ordini di
     acquisto* (*Nulla da fatturare*, *In attesa di fatturazione*,
     *Completamente fatturato*).
   * :version:`>=14|**Attività**: la prossima attività pianificata
     sull'ordine.`
   * Colonne nascoste, da mostrare dal menu a destra delle intestazioni:
     :field:`riferimento fornitore <partner_ref>` e :field:`importo imponibile
     <amount_untaxed>`\ :version:`>=18|, e il totale nella valuta
     dell'azienda`.

* **Altri campi**: fare clic sul pulsante [`Campi`] per l'aiuto di tutti gli
  altri campi della vista.
