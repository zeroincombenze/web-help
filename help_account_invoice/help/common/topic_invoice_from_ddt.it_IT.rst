.. help-if:: module = l10n_it_delivery_note, l10n_it_ddt, l10n_it_stock_ddt

   .. _delivery_note_invoice:

   Come creare fatture di vendita da DdT
   -------------------------------------

   **Scopo**: fatturare la merce effettivamente spedita al cliente, come
   scritta nei documenti di trasporto (DdT). Una fattura può raccogliere più
   DdT (*fatturazione differita*).

   .. help-if:: module = l10n_it_delivery_note

      Il DdT deve essere validato, quindi numerato, e collegato a un ordine di
      vendita. Si crea dalla consegna validata, nella scheda [``DdT``] con
      [`Crea nuovo`].

      .. help-version:: >=14

         Ogni prodotto del DdT deve avere la politica di fatturazione *Quantità
         consegnate*, altrimenti Odoo rifiuta di creare la fattura.

      **Passi, un solo DdT**

      #. Aprire **Magazzino ‣ Operazioni ‣ DdT** e aprire il DdT validato.
      #. Premere [`Crea fattura`] (compare agli utenti dell'app Fatturazione):
         la fattura è creata in bozza.

      .. help-version:: >=14

         **Passi, più DdT**

         #. Aprire **Magazzino ‣ Operazioni ‣ DdT** e selezionare i DdT del
            periodo.
         #. Scegliere **Crea fatture** nel menu
            :version:`<17|**Azione**;*|**Azioni** (icona dell'ingranaggio)`.
         #. Controllare la *Data fattura/conto* e scegliere il metodo: *Solo
            DdT* fattura le righe dei DdT, *Con servizio* aggiunge i servizi
            dei relativi ordini di vendita.
         #. Premere [`Crea fattura`]. Odoo crea una fattura distinta per ogni
            termine di pagamento.

      Aprire poi le nuove fatture in **Fatturazione ‣ Clienti ‣ Fatture**,
      controllarle e confermarle, come descritto in *Come inserire una nuova
      fattura*. Il pulsante **DdT** della fattura apre i suoi documenti di
      trasporto.

      .. help-version:: >=16

         Quando un ordine di vendita del DdT ha un reso, Odoo non fattura dal
         DdT: fatturare dall'ordine di vendita.

      .. help-if:: module = l10n_it_ddt

         Le fatture sono raggruppate secondo il *Gruppo fatturazione DDT* di
         ogni ordine di vendita, copiato dal cliente: una fattura per DdT, per
         cliente di fatturazione, per destinazione, per ordine di vendita o per
         gruppo codice.

   .. help-version:: <13

      .. help-if:: module = l10n_it_ddt

         Il DdT deve essere completato e segnato da fatturare.

         **Passi, DdT selezionati**

         #. Aprire l'elenco dei DdT in **Magazzino ‣ Operazioni** e selezionare
            i DdT da fatturare.
         #. Scegliere :version:`10|**Creare fattura**;*|**DDT Crea fattura**`
            nel menu **Azione**.
         #. Controllare i DdT, il registro e la data fattura, poi premere
            :version:`10|[\`Creare fattura\`];*|[\`Crea fattura\`]`.

         **Passi, tutti i DdT di un periodo**

         #. Aprire :version:`10|**Vendite ‣ Fatturazione ‣ Fatturazione da
            DdT**;11|**Vendite ‣ Fatturazione ‣ Fatturazione DDT**;*|**Vendite
            ‣ Da fatturare ‣ Fatturazione DDT**`.
         #. Scrivere la data iniziale e quella finale, il registro e la data
            fattura, poi premere :version:`11|[\`Crea\`];*|[\`Creare\`]`.
         #. Controllare l'elenco dei DdT trovati e premere
            :version:`10|[\`Creare fattura\`];*|[\`Crea fattura\`]`.

         Le nuove fatture sono in bozza: controllarle e validarle.

   .. help-if:: module = l10n_it_stock_ddt and module != l10n_it_delivery_note

      Con il DDT italiano di Odoo, la consegna riceve il numero DDT quando è
      validata. Non esiste un comando per fatturare dal documento di trasporto:
      si fattura l'ordine di vendita, come descritto in *Fatturazione da ordine
      di vendita*, con i prodotti a *Quantità consegnate* così si fattura solo
      la merce spedita. Il pulsante **DDT** della fattura apre le consegne
      collegate.
