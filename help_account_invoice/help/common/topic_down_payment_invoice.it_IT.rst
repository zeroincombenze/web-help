.. help-if:: module = sale

   .. _down_payment:

   Creare fattura di anticipo da ordine cliente
   --------------------------------------------

   **Scopo**: chiedere al cliente un anticipo su un ordine di vendita
   confermato, in percentuale o in importo fisso sul totale dell'ordine;
   l'anticipo viene detratto dalla fattura finale dell'ordine.

   **Passi**

   #. Aprire l'ordine di vendita confermato e premere [`Crea fattura`].
   #. Nella finestra scegliere *Anticipo (percentuale)* oppure
      :version:`10-12|*Anticipo (valore fisso)*;*|*Anticipo (importo fisso)*`.
   #. Scrivere l'importo: la percentuale del totale dell'ordine, oppure
      l'importo fisso nella valuta dell'ordine. Odoo rifiuta un importo non
      positivo (*Il valore dell'importo di anticipo deve essere positivo*).
   #. Premere :version:`10-12|[\`Crea e mostra fattura\`];13-16|[\`Crea e
      visualizza fattura\`];17|[\`Crea bozza fattura\`];*|[\`Crea bozza\`]`: la
      fattura di anticipo si apre in bozza, con il numero dell'ordine come
      *Documento di origine* e una riga con l'anticipo.
   #. Controllare la fattura e confermarla, come descritto in *Come inserire
      una nuova fattura*, poi inviarla al cliente. Solo gli anticipi
      confermati vengono detratti in seguito.
   #. Per fatturare il resto dell'ordine, premere di nuovo [`Crea fattura`] e
      scegliere la fattura normale:

      .. help-version:: <13

         scegliere *Righe fatturabili (con anticipo dedotto)*: gli anticipi già
         fatturati vengono sottratti.

      .. help-version:: 13-17

         lasciare spuntato *Detrai anticipi* (compare quando l'ordine ha
         anticipi): gli anticipi già fatturati vengono sottratti.

      .. help-version:: >=18

         Odoo sottrae da solo gli anticipi confermati, in una sezione
         *Anticipi* della fattura.
