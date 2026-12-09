.. _actions:

Altre azioni
------------

.. help-version:: 13-16

   [`Aggiungi nota di debito`] **Come creare una nota di debito**

.. help-version:: 10-12

   **Come creare una nota di debito**

.. help-version:: >=17

   [:Nota di debito:] **Come creare una nota di debito**

.. help-version:: <13

   Nessuna funzione specifica: creare una nuova fattura per l'importo extra,
   citando il numero dell'originale.

.. help-version:: >=13

   .. help-if:: module != account_debit_note

      Richiede il modulo *Note di debito*, installato dal menu
      **Applicazioni**.

   .. help-if:: module = account_debit_note

      Su una fattura *Confermata* premere :version:`<17|[\`Aggiungi nota
      di debito\`];*|l'icona dell'ingranaggio ‣ **Nota di debito**`,
      compilare causale, data e registro, poi [`Crea nota di debito`]: si
      apre una nota di debito in bozza, da correggere e confermare.

   .. help-version:: >=18

      .. help-if:: module = l10n_it_edi_ndd_account_dn

         La fattura elettronica è inviata con il tipo documento *TD05*.

.. help-version:: >=17

   .. help-if:: module = l10n_it_edi

      :version:`17|[\`Invia e stampa\`];*|[\`Invia\`]` **Inviare la fattura all'SdI**

      Su una fattura *Confermata* di un'azienda italiana la finestra di invio
      ha già spuntato :version:`17|*Invio Agenzia Entrate*;*|*Invia Agenzia
      Entrate*`: confermare la finestra e l'XML della fattura elettronica
      parte verso l'SdI. [`Controlla invio`] aggiorna lo stato.
