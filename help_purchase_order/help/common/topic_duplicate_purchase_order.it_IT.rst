.. _duplicate:

Come duplicare un record
------------------------

#. Aprire l'ordine da copiare e usare :version:`<17|**Azione ‣ Duplica**;*|l'icona
   dell'ingranaggio ‣ **Duplica**`: Odoo salva subito la
   copia e la apre.
#. La copia è una nuova richiesta di preventivo con un proprio numero, con la
   data di oggi: conserva il fornitore e le righe dell'ordine, le cui date
   pianificate vengono ricalcolate. Il :field:`riferimento fornitore
   <partner_ref>` non viene copiato.
#. Controllare le righe, i prezzi e le date, poi inviare o confermare la
   richiesta come in *Come modificare un record*.

.. help-version:: >=17

   Per copiare più ordini insieme, selezionarne le righe nell'elenco e usare
   **Azioni ‣ Duplica**.
