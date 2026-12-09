.. help-if:: module = purchase

   .. _purchase_order:

   Fattura da ordine fornitore
   ---------------------------

   **Scopo**: con l'app Acquisti le fatture fornitore si creano di solito dagli
   ordini di acquisto confermati: Odoo copia il fornitore, i termini di pagamento, la
   posizione fiscale e le righe, e tiene traccia di quanto è già fatturato.

   Cosa si può fatturare dipende dal campo :version:`10|*Controllo Fatture di
   Acquisto*;11|*Politica Controllo*;*|*Politica di controllo*` di ogni
   prodotto, impostato sul prodotto\ :version:`>=11|, nella scheda
   [\`\`Acquisto\`\`]`:

   * :version:`10|*Quantitativi ordinati*;*|*Su quantità ordinate*`: tutta la
     quantità ordinata, appena l'ordine è confermato;
   * :version:`10|*Quantitativi ricevuti*;*|*Su quantità ricevute*`: solo la
     quantità già ricevuta, ad esempio dopo la convalida della ricezione.

   Lo :field:`Stato fatturazione <invoice_status>` di un ordine mostra cosa
   resta: :version:`10-11|*Niente da Fatturare*;*|*Nulla da fatturare*`,
   :version:`10-11|*Attesa fattura*;12-13|*In attesa di
   fatture*;*|*In attesa di fatturazione*` e
   :version:`10|*Fatture Ricevute*;11-12|*Nessuna fattura da
   ricevere*;*|*Completamente fatturato*`.

   **Passi**

   #. Aprire :version:`<13|**Acquisti ‣ Acquisti ‣ Ordini di
      acquisto**;*|**Acquisti ‣ Ordini ‣ Ordini di acquisto**` e aprire
      l'ordine (una richiesta di offerta diventa ordine con [`Conferma
      ordine`]).
   #. Se la politica di controllo dei prodotti è *Su quantità ricevute*,
      ricevere prima la merce con :version:`10|[\`Prodotti in
      entrata\`];11-13|[\`Ricevi Prodotti\`];14-15|[\`Ricevi
      prodotti\`];*|[\`Ricezione prodotti\`]`\
      :version:`>=14|, o con il pulsante **Ricezione**`, e convalidare la
      ricezione: prima non si può fatturare nulla.
   #. :version:`<12|Premere il pulsante **Fatture fornitore** dell'ordine e
      creare lì una nuova fattura: l'ordine è già scelto nel campo *Aggiungi
      Ordine d'Acquisto* e le sue righe sono aggiunte.;12-13|Premere [\`Creare
      fattura\`] sull'ordine (anche il pulsante **Fatture fornitore** apre le
      sue fatture): la nuova fattura si apre in bozza, con le quantità ancora
      da fatturare.;*|Premere [\`Crea fattura\`] sull'ordine (anche il
      pulsante **Fatture fornitore** apre le sue fatture): la nuova fattura si
      apre in bozza, con le quantità ancora da fatturare.`
   #. Scrivere il riferimento del fornitore sulla fattura
      (:version:`<13|*Riferimento fornitore*;13|*Riferimento*;*|*Rif.
      fattura/ricevuta*`) e la data fattura.
   #. Controllare quantità, prezzi e imposte rispetto all'ordine: cambiare la
      quantità di una riga per fatturarne solo una parte.
   #. Premere :version:`<13|[\`Valida\`];*|[\`Conferma\`]`: la fattura è
      confermata e lo *Stato fatturazione* dell'ordine si aggiorna.
