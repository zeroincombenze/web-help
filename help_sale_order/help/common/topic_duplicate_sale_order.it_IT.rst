.. _duplicate:

Come duplicare un record
------------------------

#. Aprire l'ordine da copiare e usare :version:`<17|**Azione ‣ Duplica**;*|l'icona
   dell'ingranaggio ‣ **Duplica**`: Odoo salva subito la
   copia e la apre.
#. La copia è un nuovo preventivo con un proprio numero, con la data di oggi:
   conserva il cliente, gli indirizzi, il listino, i termini di pagamento e le
   righe dell'ordine. Il :field:`riferimento cliente <client_order_ref>` e la
   data di scadenza dell'originale non vengono copiati\ :version:`>=11|, e
   nemmeno le righe di acconto`.
#. Controllare le righe e i prezzi, poi inviare o confermare il preventivo come
   in *Come modificare un record*.

.. help-version:: >=17

   Per copiare più ordini insieme, selezionarne le righe nell'elenco e usare
   **Azioni ‣ Duplica**.
