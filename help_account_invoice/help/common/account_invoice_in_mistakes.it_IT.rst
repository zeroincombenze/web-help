.. _mistakes:

Errori comuni
-------------

.. help-version:: <13

   * **La fattura non si può validare perché il totale è negativo.**
     :version:`10|Odoo 10.0 non lo impedisce, ma non validarla: creare invece
     una nota di credito.;*|Odoo rifiuta di validarla: creare invece una nota
     di credito.`
   * **Il pulsante di annullamento manca.** Il modulo *Cancel Journal Entries*
     non è installato, oppure il registro non ha l'opzione *Consenti
     cancellazione registrazioni*.\ :version:`<12| Una fattura pagata anche in
     parte non può essere annullata finché i suoi pagamenti non sono
     riconciliati di nuovo.` Vedere *Come annullare o eliminare una fattura fornitore*.
   * **La data della fattura è precedente all'ultima fattura.** Odoo non ha
     regole proprie sull'ordine delle date, ma rifiuta una data in un periodo
     bloccato (*Non è possibile aggiungere/modificare registrazioni precedenti o
     uguali alla data di blocco*). Usare una data successiva alla data di
     blocco.
   * **La data della fattura è nel futuro.** Odoo non la rifiuta: la fattura è
     registrata nel periodo futuro, quindi non conta in quello corrente.
     Controllare la data prima di confermare.
   * **La data della fattura è vuota.** Odoo non la rifiuta: alla validazione imposta la data a oggi. Compilarla
     quando la fattura deve avere un'altra data.
   * **I termini di pagamento mancano.** Odoo non lo rifiuta: la scadenza è la
     data fattura, quindi la fattura è subito scaduta. Scegliere i
     :field:`termini di pagamento <payment_term_id>` del fornitore, o impostare la
     scadenza a mano.
   * **La posizione fiscale manca.** Odoo non lo rifiuta: le imposte dei
     prodotti restano quelle originali, senza sostituzioni (niente esenzione,
     niente inversione contabile). Impostare la
     :field:`posizione fiscale <fiscal_position_id>` prima di
     :version:`<13|validare;*|confermare`: le imposte delle righe vengono
     sostituite quando la si sceglie.
   * **Una fattura validata non si può modificare né eliminare.** Annullarla,
     modificarla e validarla di nuovo, oppure correggerla con una nota di
     credito; vedere *Come modificare una fattura fornitore*.

.. help-version:: >=13

   * **La fattura non si può confermare perché il totale è negativo.** Odoo
     rifiuta di confermarla: creare invece una nota di credito.
   * Il pulsante [`Reimposta a bozza`] **manca o viene rifiutato.** La data è in un periodo
     bloccato, oppure il registro rende inalterabili le registrazioni:
     registrare una nota di credito del fornitore. Vedere *Come modificare una fattura fornitore*.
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
   * **La data della fattura è vuota.** Compilarla: :version:`13|Odoo non lo impedisce, alla conferma imposta la
     data a oggi.;*|Odoo rifiuta di confermarla (*Per convalidare il documento è
     obbligatoria la data della fattura/rimborso*).`
   * **I termini di pagamento mancano.** Odoo non lo rifiuta: la scadenza è la
     data fattura, quindi la fattura è subito scaduta. Scegliere i
     :field:`termini di pagamento <invoice_payment_term_id>` del fornitore, o impostare la
     scadenza a mano.
   * **La posizione fiscale manca.** Odoo non lo rifiuta: le imposte dei
     prodotti restano quelle originali, senza sostituzioni (niente esenzione,
     niente inversione contabile). Impostare la
     :field:`posizione fiscale <fiscal_position_id>` prima di
     :version:`<13|validare;*|confermare`: le imposte delle righe vengono
     sostituite quando la si sceglie.
   * **Una fattura confermata non si può eliminare.** Annullarla: si possono
     eliminare solo le fatture in bozza o annullate, e dalla versione 15 una
     fattura con numero solo se è l'ultima della sequenza del registro. Vedere
     *Come annullare o eliminare una fattura fornitore*.
