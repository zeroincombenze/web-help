.. _mistakes:

Errori comuni
-------------

.. help-version:: <13

   * **La fattura non può essere validata perché il totale è sotto zero.**
     :version:`10|Odoo 10.0 non lo impedisce, ma non validarla: creare invece
     una nota di credito.;*|Odoo si rifiuta di validarla: creare invece una nota
     di credito.`
   * **Il pulsante di annullamento manca.** Il modulo
     *Cancel Journal Entries* non è installato, o il sezionale non ha
     l'opzione :version:`10|*Consenti cancellazione registrazioni*;*|*Consentire
     annullamento registrazioni*`.\ :version:`<12| Una fattura pagata anche in
     parte non può essere annullata finché i suoi pagamenti non sono
     riconciliati di nuovo.` Vedere *Come annullare o eliminare una fattura*.
   * **La data della fattura è precedente all'ultima fattura.** Odoo non ha
     regole proprie sull'ordine delle date, ma rifiuta una data in un periodo
     bloccato (*Non è possibile aggiungere/modificare registrazioni precedenti o
     uguali alla data di blocco*). Usare una data successiva alla data di
     blocco.
   * **La data della fattura è nel futuro.** Odoo non la rifiuta: la fattura è
     registrata nel periodo futuro, quindi non conta in quello corrente.
     Controllare la data prima di confermare.
   * **La data della fattura è vuota.** Odoo non la rifiuta: alla
     :version:`<13|validazione;*|conferma` imposta la data a oggi. Compilarla
     quando la fattura deve avere un'altra data.
   * **I termini di pagamento mancano.** Odoo non lo rifiuta: la scadenza è la
     data fattura, quindi la fattura è subito scaduta. Scegliere i
     :field:`termini di pagamento <payment_term_id>` del cliente, o impostare la
     scadenza a mano.
   * **La posizione fiscale manca.** Odoo non lo rifiuta: le imposte dei
     prodotti restano quelle originali, senza sostituzioni (niente esenzione,
     niente inversione contabile). Impostare la
     :field:`posizione fiscale <fiscal_position_id>` prima di
     :version:`<13|validare;*|confermare`: le imposte delle righe vengono
     sostituite quando la si sceglie.
   * **Una fattura validata non può essere modificata o eliminata.** Annullarla,
     modificarla e validarla di nuovo, o correggerla con una nota di credito;
     vedere *Come modificare una fattura*.

.. help-version:: >=13

   * **La fattura non può essere confermata perché il totale è sotto zero.**
     Odoo si rifiuta di confermarla: creare invece una nota di credito.
   * Il pulsante [`Reimposta a bozza`] **manca o è rifiutato.** La data è in un periodo
     bloccato, o il sezionale rende inalterabili le registrazioni: emettere
     invece una nota di credito. Vedere *Come modificare una fattura*.
   * **La data della fattura è precedente all'ultima fattura.** Odoo non ha
     regole proprie sull'ordine delle date, ma rifiuta una data in un periodo
     bloccato (*Non è possibile aggiungere/modificare registrazioni precedenti o
     uguali alla data di blocco*), e dalla versione 14 una data che cade in un
     periodo di sequenza diverso da quello del numero (il messaggio dice che la
     data non corrisponde, o non è allineata, al numero di sequenza). Usare una
     data successiva alla data di blocco e nel periodo dell'ultimo numero,
     oppure cancellare il numero come dice il messaggio.
   * **La data della fattura è nel futuro.** Odoo non la rifiuta: la fattura è
     registrata nel periodo futuro, quindi non conta in quello corrente.
     Controllare la data prima di confermare.
   * **La data della fattura è vuota.** Odoo non la rifiuta: alla
     :version:`<13|validazione;*|conferma` imposta la data a oggi. Compilarla
     quando la fattura deve avere un'altra data.
   * **I termini di pagamento mancano.** Odoo non lo rifiuta: la scadenza è la
     data fattura, quindi la fattura è subito scaduta. Scegliere i
     :field:`termini di pagamento <invoice_payment_term_id>` del cliente, o impostare la
     scadenza a mano.
   * **La posizione fiscale manca.** Odoo non lo rifiuta: le imposte dei
     prodotti restano quelle originali, senza sostituzioni (niente esenzione,
     niente inversione contabile). Impostare la
     :field:`posizione fiscale <fiscal_position_id>` prima di
     :version:`<13|validare;*|confermare`: le imposte delle righe vengono
     sostituite quando la si sceglie.
   * **Una fattura confermata non può essere eliminata.** Annullarla: si
     eliminano solo le fatture in bozza o annullate, e dalla versione 15 una
     fattura con numero solo se è l'ultima della sequenza del registro. Vedere
     *Come annullare o eliminare una fattura*.
