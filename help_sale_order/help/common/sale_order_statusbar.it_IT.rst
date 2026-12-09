.. _statusbar:

Barra di stato
--------------

La barra di stato in alto nell'ordine mostra a che punto è il documento e quale
pulsante lo porta allo stato successivo.

.. help-version:: 10

   .. help-flow::
      :alt: Stati di un ordine di vendita

      Preventivo --> [`Preventivo inviato`] : [`Invia per Email`]
      Preventivo --> [`Ordine di vendita`] : [`Conferma Ordine`]
      [`Preventivo inviato`] --> [`Ordine di vendita`] : [`Conferma Ordine`]
      [`Ordine di vendita`] --> Bloccato : [`Blocca`]
      Preventivo --> Annullato : [`Annulla`]
      [`Preventivo inviato`] --> Annullato : [`Annulla`]
      [`Ordine di vendita`] --> Annullato : [`Annulla`]
      Annullato --> Preventivo : [`Converti in preventivo`]

.. help-version:: 11

   .. help-flow::
      :alt: Stati di un ordine di vendita

      Preventivo --> [`Preventivo inviato`] : [`Invia per Email`]
      Preventivo --> [`Ordine di vendita`] : [`Conferma ordine`]
      [`Preventivo inviato`] --> [`Ordine di vendita`] : [`Conferma ordine`]
      [`Ordine di vendita`] --> Bloccato : [`Blocca`]
      Bloccato --> [`Ordine di vendita`] : [`Sblocca`]
      Preventivo --> Annullato : [`Annulla`]
      [`Preventivo inviato`] --> Annullato : [`Annulla`]
      [`Ordine di vendita`] --> Annullato : [`Annulla`]
      Annullato --> Preventivo : [`Imposta a preventivo`]

.. help-version:: 12

   .. help-flow::
      :alt: Stati di un ordine di vendita

      Preventivo --> [`Preventivo inviato`] : [`Invia con e-mail`]
      Preventivo --> [`Ordine di vendita`] : [`Conferma`]
      [`Preventivo inviato`] --> [`Ordine di vendita`] : [`Conferma`]
      [`Ordine di vendita`] --> Bloccato : [`Blocca`]
      Bloccato --> [`Ordine di vendita`] : [`Sblocca`]
      Preventivo --> Annullato : [`Annulla`]
      [`Preventivo inviato`] --> Annullato : [`Annulla`]
      [`Ordine di vendita`] --> Annullato : [`Annulla`]
      Annullato --> Preventivo : [`Imposta a preventivo`]

.. help-version:: 13-16

   .. help-flow::
      :alt: Stati di un ordine di vendita

      Preventivo --> [`Preventivo inviato`] : [`Invia con e-mail`]
      Preventivo --> [`Ordine di vendita`] : [`Conferma`]
      [`Preventivo inviato`] --> [`Ordine di vendita`] : [`Conferma`]
      [`Ordine di vendita`] --> Bloccato : [`Blocca`]
      Bloccato --> [`Ordine di vendita`] : [`Sblocca`]
      Preventivo --> Annullato : [`Annulla`]
      [`Preventivo inviato`] --> Annullato : [`Annulla`]
      [`Ordine di vendita`] --> Annullato : [`Annulla`]
      Annullato --> Preventivo : [`Imposta a preventivo`]

.. help-version:: >=17

   .. help-flow::
      :alt: Stati di un ordine di vendita

      Preventivo --> [`Preventivo inviato`] : [`Invia con e-mail`]
      Preventivo --> [`Ordine di vendita`] : [`Conferma`]
      [`Preventivo inviato`] --> [`Ordine di vendita`] : [`Conferma`]
      Preventivo --> Annullato : [`Annulla`]
      [`Preventivo inviato`] --> Annullato : [`Annulla`]
      [`Ordine di vendita`] --> Annullato : [`Annulla`]
      Annullato --> Preventivo : [`Imposta a preventivo`]

* *Preventivo*: l'ordine si può modificare liberamente; è una proposta al
  cliente senza effetto su consegne e fatture. [`Invia con e-mail`] lo invia al
  cliente e lo porta in *Preventivo inviato*.
  :version:`>=12|[\`Anteprima\`] mostra la pagina che vede il cliente.`
* *Preventivo inviato*: il cliente ha il preventivo. Si può ancora modificare.
  :version:`10|[\`Conferma Ordine\`];11|[\`Conferma ordine\`];*|[\`Conferma\`]`
  lo porta in *Ordine di vendita*, oppure il cliente lo conferma online.
* *Ordine di vendita*: confermato. Odoo crea le consegne e le fatture si
  creano con [`Crea fattura`]. Un ordine confermato non si può più modificare
  liberamente, vedere *Come modificare un record*.
* *Annullato*: l'ordine non conta più. :version:`10|[\`Converti in preventivo\`];*|[\`Imposta a preventivo\`]`
  lo riporta a preventivo; vedere *Come annullare o eliminare un record* per
  come un ordine diventa *Annullato*.

.. help-version:: <17

   * *Bloccato*: [`Blocca`] congela un ordine confermato: non si può più
     modificare, ma si può ancora fatturare e consegnare.
     :version:`10|;*|[\`Sblocca\`] lo riporta a *Ordine di vendita*.`
     :version:`>=13|Il pulsante compare con l'impostazione *Blocco vendite
     confermate*.`

.. help-version:: >=17

   Un ordine confermato può anche essere *bloccato* (impostazione *Blocco vendite
   vendite confermate*): [`Blocca`] lo congela, non si può più modificare né
   annullare, ma si può ancora fatturare e consegnare; [`Sblocca`] annulla il
   blocco. Un ordine bloccato mantiene lo stato *Ordine di vendita*.
