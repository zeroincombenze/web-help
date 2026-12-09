.. help-if:: module = purchase

   .. _purchase_link:

   Come collegare la fattura fornitore all'ordine
   ----------------------------------------------

   **Scopo**: collegare una fattura fornitore al suo ordine di acquisto quando
   la fattura non è creata dall'ordine, e seguire quanto resta da fatturare.

   Creare la fattura a mano, come descritto in *Come inserire una nuova fattura fornitore*, scegliere il fornitore e poi l'ordine nel campo
   :version:`10|*Aggiungi ordini d'acquisto*;11|*Aggiungi Ordine
   d'Acquisto*;*|*Autocompletamento*` della fattura (compare su una fattura in
   bozza, per gli utenti dell'app Acquisti): le righe dell'ordine sono caricate
   nella fattura. :version:`>=13|Lo stesso campo può anche copiare le righe di
   una vecchia fattura del fornitore.`

   *Fatturazione parziale*: si fattura solo una parte dell'ordine (cambiando
   la quantità delle righe, o ricevendo la merce in più passaggi con la
   politica *Su quantità ricevute*): l'ordine resta in attesa di fatturazione.
   Premere di nuovo :version:`<12|il pulsante **Fatture fornitore**;12-13|[\`Creare
   fattura\`];*|[\`Crea fattura\`]` quando si deve fatturare il resto: sono
   proposte solo le quantità non ancora fatturate.

   La fattura è collegata all'ordine: il pulsante **Fatture fornitore**
   dell'ordine apre le sue fatture. :version:`>=18|Sulla fattura, il pulsante
   **Acquisti** apre gli ordini e **Corrispondenza acquisto** abbina le righe
   della fattura a quelle dell'ordine, e sull'ordine **Corrispondenza
   fattura** fa lo stesso.`
