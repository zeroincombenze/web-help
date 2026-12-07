.. _statusbar:

Barra di stato
--------------

La barra di stato in cima alla fattura mostra a che punto è la fattura e quale
pulsante la porta allo stato successivo.

.. help-version:: 10

   .. help-flow::
      :alt: Stati di una fattura fornitore

      Bozza --> Aperta : [`Valida`]
      Aperta --> Pagata : [`Registra pagamenti`]
      Bozza --> Annullata : [`Annulla fattura`]
      Aperta --> Annullata : [`Annulla fattura`]
      Annullata --> Bozza : [`Imposta a bozza`]

.. help-version:: 11

   .. help-flow::
      :alt: Stati di una fattura fornitore

      Bozza --> Aperta : [`Valida`]
      Aperta --> Pagata : [`Registrazione pagamento`]
      Bozza --> Annullata : [`Annulla fattura`]
      Aperta --> Annullata : [`Annulla fattura`]
      Annullata --> Bozza : [`Imposta a bozza`]

.. help-version:: 12

   .. help-flow::
      :alt: Stati di una fattura fornitore

      Bozza --> Aperta : [`Valida`]
      Aperta --> [`In pagamento`] : [`Registra pagamento`]
      [`In pagamento`] --> Pagata : estratto conto
      Bozza --> Annullata : [`Annulla`]
      Aperta --> Annullata : [`Annulla`]
      Annullata --> Bozza : [`Imposta a bozza`]

.. help-version:: 13

   .. help-flow::
      :alt: Stati di una fattura fornitore

      Bozza --> Confermato : [`Conferma`]
      Confermato --> Bozza : [`Reimposta a bozza`]
      Bozza --> Annullata : [`Annulla registrazione`]
      Annullata --> Bozza : [`Reimposta a bozza`]

.. help-version:: 14

   .. help-flow::
      :alt: Stati di una fattura fornitore

      Bozza --> Confermata : [`Conferma`]
      Confermata --> Bozza : [`Reimposta a bozza`]
      Bozza --> Annullata : [`Annulla registrazione`]
      Annullata --> Bozza : [`Reimposta a bozza`]

.. help-version:: >=15

   .. help-flow::
      :alt: Stati di una fattura fornitore

      Bozza --> Confermata : [`Conferma`]
      Confermata --> Bozza : [`Reimposta a bozza`]
      Bozza --> Annullata : [`Annulla`]
      Annullata --> Bozza : [`Reimposta a bozza`]

.. help-version:: <13

   I pulsanti che annullano una fattura validata richiedono il modulo *Annullamento registrazioni contabili*, vedere *Come annullare o eliminare una fattura
   fornitore*.

.. help-version:: <13

   * *Bozza*: la fattura si modifica liberamente; non ha numero e non ha
     effetto sui conti. [`Valida`] la porta ad *Aperta*.
   * *Aperta*: validata. Odoo ha assegnato il :field:`numero <number>` e ha
     scritto la registrazione contabile. La fattura non si può più modificare,
     vedere *Come modificare una fattura fornitore*, e attende il pagamento: i pagamenti la
     portano a *Pagata*.
   * *Pagata*: i pagamenti coprono l'intero importo, non resta nulla da pagare.
   * *Annullata*: la fattura non conta più. [`Imposta a bozza`] la riporta in
     bozza; vedere *Come annullare o eliminare una fattura fornitore* per come una fattura
     diventa *Annullata*.

   .. help-version:: 12

      Tra *Aperta* e *Pagata* la fattura è *In pagamento*: pagata, in attesa
      che il pagamento sia abbinato all'estratto conto bancario.

.. help-version:: >=13

   * *Bozza*: la fattura si modifica liberamente e non ha effetto sui conti.
     [`Conferma`] la porta a :version:`13|*Confermato*;*|*Confermata*`.
   * :version:`13|*Confermato*;*|*Confermata*`: Odoo ha assegnato il
     :field:`numero <name>` e la fattura conta nei conti. La fattura non si può
     più modificare: [`Reimposta a bozza`] la riporta in bozza, vedere *Come modificare una fattura fornitore*.
   * *Annullata*: la fattura non conta più. [`Reimposta a bozza`] la riporta in
     bozza; vedere *Come annullare o eliminare una fattura fornitore* per come una fattura
     diventa *Annullata*.

   .. help-version:: 13

      Una fascia mostra lo :field:`stato del pagamento
      <invoice_payment_state>`: *Non pagato*, *In pagamento* o *Pagata*.

   .. help-version:: >=14

      Una fascia mostra lo :field:`stato del pagamento <payment_state>`: *Non
      pagata*, *Parzialmente pagata*, *In pagamento* (pagata, in attesa
      dell'estratto conto bancario), *Pagata* o *Stornata* (annullata da una
      nota di credito).
