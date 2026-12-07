.. _selection_actions:

Azioni sulle fatture selezionate
--------------------------------

**Scopo**: agire su più fatture insieme. Selezionarle con le caselle di spunta
della lista; ogni azione è disponibile anche sulla singola fattura, dalla sua scheda.

:version:`10|[:Conferma la fattura in bozza:];11|[:Conferma delle fatture in bozza:];<13|[:Conferma fatture in bozza:];*|[:Conferma registrazioni:]` **Confermare le fatture**

.. help-version:: <13

   Selezionare le fatture in bozza, poi :version:`10|**Azione ‣ Conferma la
   fattura in bozza**;11|**Azione ‣ Conferma delle fatture in
   bozza**;*|**Azione ‣ Conferma fatture in bozza**`: ognuna riceve il suo
   numero e la sua registrazione contabile.

.. help-version:: >=13

   Selezionare le fatture in bozza, poi :version:`<=16|**Azione ‣ Conferma
   registrazioni**;*|**Azioni ‣ Conferma registrazioni**`: ognuna riceve il
   suo numero e la sua registrazione contabile.

:version:`10|[:Registra pagamenti:];11|[:Registrazione pagamento:];<14|[:Registra pagamento:];*|[\`Registra pagamento\`]` **Registrare un pagamento**

.. help-version:: <13

   Selezionare le fatture aperte, poi :version:`10|**Azione ‣ Registra
   pagamenti**;11|**Azione ‣ Registrazione pagamento**;*|**Azione ‣ Registra
   pagamento**`: scegliere registro e data, poi [`Valida`]; passano a
   *Pagata*.

.. help-version:: 13

   Selezionare le fatture confermate, poi **Azione ‣ Registra pagamento**:
   scegliere registro e data, poi [`Crea pagamento`].

.. help-version:: >=14

   Selezionare le fatture confermate: il pulsante compare sopra la lista.
   Scegliere registro, data e importo, poi [`Crea pagamento`]; passano a
   *Pagata*.

.. help-version:: >=13

   [:Storna:] **Creare una nota di credito**

   Selezionare le fatture confermate, poi
   :version:`<=16|**Azione ‣ Storna**;*|**Azioni ‣ Storna**`: scegliere la
   causale, il registro e la data, poi confermare; ogni fattura riceve la sua
   nota di credito.

   .. help-version:: 13-16

      Scegliere il metodo di credito: *Rimborso parziale* lascia la nota di
      credito in bozza, *Rimborso completo* la conferma e la riconcilia, il
      rimborso completo con nuova fattura in bozza prepara anche la fattura
      corretta (non per le fatture già riconciliate).

   .. help-version:: >=17

      [`Storna e crea fattura`] prepara anche una nuova fattura in bozza da
      correggere. Si possono stornare solo fatture confermate della stessa
      azienda.

.. help-version:: >=14

   :version:`<18|[:Invia e stampa:];*|[\`Invia\`]` **Inviare le fatture**

   .. help-version:: <18

      Selezionare le fatture confermate, poi **Azione ‣ Invia e stampa**:
      scegliere le opzioni di email e di stampa nella finestra.

   .. help-version:: >=18

      Selezionare le fatture confermate e premere [`Invia`] sopra la lista:
      scegliere le opzioni di email e di stampa nella finestra.

   .. help-version:: >=17

      .. help-if:: module = l10n_it_edi

         Per un'azienda italiana la finestra ha già spuntato
         :version:`17|*Invio Agenzia Entrate*;*|*Invia Agenzia Entrate*`:
         l'XML della fattura elettronica va all'SdI.

.. help-version:: >=14

   :version:`<18|[:Stampa:];*|[:Scarica:]` **Scaricare o stampare i documenti**

   .. help-version:: <18

      Selezionare le fatture, poi :version:`<=16|**Azione**;*|**Azioni**` ‣
      **Stampa** ‣ **Fatture** (o *Fatture senza pagamenti*): si apre il PDF.

   .. help-version:: >=18

      Selezionare le fatture, poi **Azioni ‣ Scarica ‣ PDF**: viene scaricato
      il PDF delle fatture.

      .. help-if:: module = account_edi_ubl_cii

         **XML UBL** scarica la fattura elettronica di quelle che l'hanno.

      .. help-if:: module = l10n_it_edi

         **XML FatturaPA** scarica l'XML della fattura elettronica di quelle
         che l'hanno.


.. help-version:: >=13

   [:Crea nota di debito:] **Come creare una nota di debito**

.. help-version:: <13

   **Come creare una nota di debito**

.. help-version:: <13

   Nessuna funzione specifica: creare una nuova fattura per l'importo extra,
   citando il numero dell'originale.

.. help-version:: >=13

   .. help-if:: module != account_debit_note

      Richiede il modulo *Note di debito*, installato dal menu
      **Applicazioni**.

   .. help-if:: module = account_debit_note

      Selezionare le fatture confermate, poi :version:`<=16|**Azione ‣
      Crea nota di debito**;*|**Azioni ‣ Crea nota di debito**`: si crea
      una nota di debito in bozza, da correggere e confermare.

   .. help-version:: >=18

      .. help-if:: module = l10n_it_edi_ndd_account_dn

         La fattura elettronica è inviata con il tipo documento *TD05*.
