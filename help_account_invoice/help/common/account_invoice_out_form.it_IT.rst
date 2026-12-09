.. help-version:: <13

   .. help-page:: account_invoice_out_form
      :title: Fattura cliente
      :model: account.invoice
      :view: account.invoice_form
      :view-type: form
      :priority: 96

.. help-version:: 13

   .. help-page:: account_invoice_out_form
      :title: Fattura cliente
      :model: account.move
      :view: account.view_move_form
      :view-type: form
      :when: type = out_invoice, out_refund, out_receipt
      :priority: 96

.. help-version:: >=14

   .. help-page:: account_invoice_out_form
      :title: Fattura cliente
      :model: account.move
      :view: account.view_move_form
      :view-type: form
      :when: move_type = out_invoice, out_refund, out_receipt
      :priority: 96

Fattura cliente
===============

Fare clic sul pulsante [`Pronto`] per sapere come usare questo aiuto; fare
clic sul pulsante [`FAQ`] per le domande più comuni già risolte.

.. _description:

Descrizione
-----------

.. help-version:: <13

   Una fattura chiede al :field:`cliente <partner_id>` il pagamento di beni o
   servizi. Le sue rettifiche sono le **note di credito**. Prodotti, quantità,
   prezzi e imposte sono elencati nella scheda [``Righe fattura``].

.. help-version:: >=13

   Una fattura chiede al :field:`cliente <partner_id>` il pagamento di beni o
   servizi. Le sue rettifiche sono le **note di credito**. Prodotti, quantità,
   prezzi e imposte sono elencati nella scheda [``Righe fattura``], i dare e
   avere che ne derivano nella scheda [``Movimenti contabili``].

   Una fattura è una registrazione contabile di tipo fattura: la stessa
   maschera mostra anche le fatture fornitore e le registrazioni contabili
   semplici, che hanno un loro aiuto.

.. help-include:: account_invoice_out_statusbar.rst

.. help-include:: account_invoice_out_notices.rst

.. help-include:: account_invoice_out_fields.rst

.. help-include:: account_invoice_out_form_actions.rst

.. help-include:: topic_new_invoice.rst

.. help-include:: topic_invoice_from_sale.rst

.. help-include:: topic_down_payment_invoice.rst

.. help-include:: topic_invoice_from_ddt.rst

.. help-include:: topic_duplicate_invoice.rst

.. help-include:: topic_update_invoice.rst

.. help-include:: topic_cancel_invoice.rst

.. help-include:: account_invoice_out_mistakes.rst

.. help-include:: account_invoice_out_report.rst

.. help-include:: account_invoice_out_form_other_actions.rst

.. help-include:: account_invoice_out_see_also.rst

.. help-include:: account_invoice_out_example.rst

.. _faq:

Domande frequenti
-----------------

Fare clic sul pulsante [`Argomento`] per tornare alla pagina di aiuto specifica.

.. help-question:: Perché non riesco a modificare la fattura?

   .. help-version:: <13

      Una fattura validata è bloccata. Annullarla con [`Annullare fattura`] e
      premere :version:`10|[\`Riportare in bozza\`];*|[\`Reimposta a bozza\`]`: il
      registro deve consentire l'annullamento delle registrazioni, vedere
      *Come configurare*. Se è pagata, togliere prima il pagamento.

   .. help-version:: >=13

      Una fattura confermata è bloccata: premere [`Reimposta a bozza`],
      modificarla e confermarla di nuovo. Se il pulsante manca, la fattura è
      in un periodo chiuso o il suo registro protegge le registrazioni;
      emettere invece una nota di credito.

.. help-question:: Perché non riesco a eliminare la fattura?

   .. help-version:: <13

      Si possono eliminare solo le fatture in bozza o annullate che non hanno
      mai ricevuto un numero. Una fattura validata mantiene il suo numero:
      annullarla, o emettere una nota di credito.

   .. help-version:: >=13

      Si possono eliminare solo le fatture in bozza, e solo se il loro numero è
      l'ultimo della sequenza, così da non lasciare buchi. Reimpostarla a bozza
      e annullarla, o emettere una nota di credito.

.. help-question:: Come registro un pagamento parziale?

   Premere :version:`10|[\`Registrare pagamento\`];*|[\`Registra pagamento\`]` e
   ridurre l'importo. Scegliere
   :version:`10|*Lasciare aperto*;11|*Tenere aperto*;12-13|*Lasciare
   aperta*;*|*Tieni aperta*` per attendere il resto, o
   :version:`10|*Marca la fattura come pagata interamente*;11|*Indicazione
   fattura saldata*;12|*Segnare fattura come pagata*;13|*Impostare fattura come
   pagata*;*|*Segna come totalmente pagata*` per stornare la differenza su un
   conto, ad es. per le spese bancarie.

.. help-question:: Come annullo una fattura pagata?

   Togliere prima il pagamento: nei pagamenti sotto i totali fare clic
   sull'icona ⓘ del pagamento e premere [`Annulla riconciliazione`]. Poi
   annullare la fattura, o emettere una nota di credito.

.. help-question:: Perché la fattura attende ancora un pagamento già registrato?

   Il pagamento è stato registrato senza la fattura, ad es. dall'estratto conto
   bancario: la fattura lo mostra sotto i totali come *credito in sospeso*.
   Premere [`Aggiungi`] accanto al pagamento per usarlo.

   .. help-version:: >=12

      *In pagamento* significa che il pagamento è registrato ma non ancora
      abbinato all'estratto conto bancario: la fattura diventa *Pagata* dopo la
      riconciliazione.

.. help-question:: Posso scrivere una quantità negativa in una riga della fattura?

   Sì: una riga con quantità negativa riduce il totale della fattura, ad es.
   per un articolo reso, un acconto già fatturato o uno sconto aggiuntivo.
   Scrivere il segno meno nella quantità e lasciare positivo il prezzo
   unitario: anche le imposte della riga sono ridotte. Il totale della fattura
   deve restare zero o positivo, vedere la domanda successiva.

.. help-question:: Cosa succede se le righe negative rendono negativo il totale?

   Una fattura con totale negativo è una nota di credito mascherata: il denaro
   va al cliente, non dal cliente.

   .. help-version:: 10

      Odoo 10.0 non lo impedisce, ma non bisogna validarla: la fattura
      mostrerebbe l'importo come dovuto dal cliente e [`Registra pagamento`]
      proporrebbe di incassarlo, mentre la registrazione contabile riporta il
      contrario. Correggere le righe, oppure eliminare la bozza e premere
      [`Nota di credito`] sulla fattura originale.

   .. help-version:: 11-12

      Odoo rifiuta di validarla: *Impossibile validare una fattura con un
      importo totale negativo. Creare invece una nota di credito.* Correggere
      le righe, oppure eliminare la bozza e premere [`Aggiungi nota di
      credito`] sulla fattura originale; una nota di credito senza fattura
      originale si crea in :version:`11|**Fatturazione ‣ Vendite ‣ Note di
      credito cliente**;*|**Fatturazione ‣ Clienti ‣ Note di credito**`.

   .. help-version:: >=13

      Odoo rifiuta di confermarla: *Impossibile validare una fattura con un
      importo totale negativo. Creare invece una nota di credito. Usare il menu
      azioni per trasformarla in una nota di credito o un rimborso.* Correggere
      le righe, oppure trasformare la bozza in nota di credito con
      :version:`<=14|**Azione ‣ Cambia in rimborso/nota di credito**;<=16|**Azione
      ‣ Trasforma in fattura/nota di credito**;*|**Trasforma in fattura/nota di
      credito** nel menu sotto l'icona dell'ingranaggio`: Odoo cambia il segno
      delle quantità, così la nota di credito ha un totale positivo. Una nota
      di credito di una fattura confermata si crea con
      :version:`<17|[\`Aggiungi nota di credito\`];*|**Nota di credito**` sulla
      fattura.

.. help-version:: 18

   .. help-include:: account_invoice_out_faq_einvoice.rst

.. help-question::
   :auto:

.. help-include:: account_invoice_out_configure.rst

.. _footer:

Piè di pagina
-------------

Ultimo aggiornamento il 2026-12-09 06:57 · © 2026 Zeroincombenze srls <https://www.zeroincombenze.it>
