.. _actions:

Altre azioni
------------

**Scopo**: le azioni su una fattura che non fanno parte dei capitoli precedenti.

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

      :version:`17|[\`Invia Integrazione Tasse\`];*|[\`Invia a SDI\`]` **Inviare l'autofattura all'SdI**

      Su una fattura fornitore *Confermata* con inversione contabile (ad es. di
      un fornitore UE, imposte dei righi VJ) il pulsante invia all'SdI l'XML
      dell'autofattura. Scompare quando la fattura è stata inviata.
