.. _selection_actions:

Azioni sulla scheda di un registro
----------------------------------

**Scopo**: il menù di una scheda elenca i documenti del registro, ne crea di
nuovi e configura la scheda, senza lasciare la dashboard.

Fare clic su **⋮**, in alto a destra della scheda quando il mouse è su di
essa. Le voci dipendono dal tipo di registro e dai diritti di accesso.

**Registri di vendita e di acquisto**

:version:`17|[:Fatture:] o [:Fatture fornitore:];*|[:Fatture:]`
**Elencare i documenti**

Le fatture clienti (vendite) o le fatture fornitori (acquisti) del registro.

[:Note di credito:] o [:Rimborso:] **Elencare le note di credito**

Le note di credito ai clienti (vendite) o dai fornitori (acquisti).

[:Movimenti contabili:] **Elencare le righe contabili**

Le righe dare e avere del registro;
:version:`<18|solo in modalità sviluppatore;*|solo con *Mostrare funzionalità contabili complete*`.

[:Fattura:] **Creare un documento**

Apre una fattura cliente o fornitore vuota in questo registro.

[:Nota di credito:] o [:Rimborso:] **Creare una nota di credito**

Apre una nota di credito cliente o fornitore vuota in questo registro.

[:Carica fatture:] **Creare fatture dai file**

Solo scheda di vendita: scegliere uno o più file, ognuno diventa una fattura
in bozza.

[:Analisi fatture:] **Analizzare gli importi**

Apre l'analisi come pivot o grafico; non visibile con il solo diritto di
fatturazione.

.. help-version:: 18

   .. help-if:: module = account_accountant

      [:Abbinamento pagamenti:] **Abbinare documenti e pagamenti**

      Le righe dei partner ancora da abbinare; solo con *Mostrare funzionalità contabili
      complete*.

   .. help-if:: module = account_reports

      [:Scadenzario clienti:] o [:Scadenzario fornitori:]
      **Controllare le scadenze**

      Gli importi non ancora incassati (vendite) o pagati (acquisti), per
      anzianità.

:version:`<18|**Registri di banca e di cassa**;*|**Registri di banca, cassa e carta di credito**`

.. help-version:: 16

   [:Estratti conto:] **Elencare gli estratti conto**

   Gli estratti conto del registro.

   [:Pagamenti cliente:], [:Pagamenti fornitore:] o [:Trasferimenti interni:]
   **Elencare i pagamenti**

   Il denaro ricevuto, pagato o spostato tra i propri conti.

   [:Movimenti contabili:] **Elencare le righe contabili**

   Le righe dare e avere del registro.

   [:Pagamento cliente:], [:Pagamento fornitore:] o [:Trasferimento interno:]
   **Registrare denaro**

   Apre un pagamento o un trasferimento vuoto; solo con *Mostrare funzionalità contabili
   complete*.

   [:Modelli di riconciliazione:] **Configurare le regole di abbinamento**

   Le regole che propongono come abbinare le transazioni di questo registro;
   solo *Amministratore*.

.. help-version:: >=17

   :version:`17-19|[:Estratti conto:] (banca, carta di credito) o [:Registri di cassa:] (cassa);*|[:Estratti conto:]`
   **Elencare gli estratti conto**

   Gli estratti conto del registro.

   [:Pagamenti:] **Elencare i pagamenti**

   Tutti i pagamenti del registro.

.. help-version:: 17

   [:Nuova operazione:] **Scrivere una transazione bancaria**

   Solo scheda di banca: aggiunge a mano un movimento del conto; solo con
   *Mostrare funzionalità contabili complete*.

.. help-version:: >=17

   [:Pagamento cliente:] **Registrare un incasso**

   Apre un pagamento cliente vuoto su questo registro.

   [:Pagamento fornitore:] **Registrare un pagamento**

   Apre un pagamento fornitore vuoto su questo registro.

.. help-version:: 17

   Entrambi sono visibili solo con *Mostrare funzionalità contabili complete*.

.. help-version:: >=18

   Entrambi non sono visibili con il solo diritto di fatturazione.

.. help-version:: 18

   .. help-if:: module = account_accountant

      [:Transazioni:] **Elencare le transazioni**

      I movimenti del conto.

   .. help-if:: module = account_bank_statement_import

      [:Importa file:] **Caricare un estratto conto**

      Solo scheda di banca: legge il file scaricato dalla banca.

   .. help-if:: module = account_batch_payment

      [:Versamento raggruppato:] **Raggruppare i pagamenti**

      Solo scheda di banca: riunisce più pagamenti in un versamento.

   .. help-if:: module = account_reports

      [:Resoconto riconciliazione:] **Controllare il saldo bancario**

      Confronta il saldo del conto con la contabilità.

.. help-version:: >=19

   [:Modelli:] **Configurare i modelli di riconciliazione**

   I modelli che propongono come abbinare le transazioni.

.. help-version:: >=20

   [:Matching Rules:] **Configurare le regole di abbinamento**

   Le regole che abbinano automaticamente le transazioni.

   [:Analisi:] **Analizzare il flusso di cassa**

   I movimenti del registro in un resoconto.

**Registri generici**

[:Registrazioni contabili:] **Elencare le registrazioni**

Tutte le registrazioni del registro.

[:Registrazioni da controllare:] **Elencare le bozze**

Le registrazioni non ancora confermate.

[:Movimenti contabili:] **Elencare le righe contabili**

Solo in modalità sviluppatore.

[:Registrazione contabile:] **Creare una registrazione**

Apre una registrazione contabile vuota; solo con *Mostrare funzionalità contabili
complete*.

[:Conferma tutte le registrazioni:] **Confermare le bozze**

Chiede conferma, poi registra le bozze del registro; solo con *Mostrare funzionalità
contabili complete*. Controllare prima le bozze: una registrazione
confermata non si può più modificare liberamente.

**Tutte le schede**

* I colori contrassegnano la scheda.
* **☆** aggiunge il registro ai preferiti o lo toglie, vedere *Suggerimenti
  per la ricerca*; solo *Amministratore*.

[:Configurazione:] **Aprire il registro**

La maschera del registro, vedere *Come configurare*; solo *Amministratore*.

.. help-version:: 18

   .. help-if:: module = account_online_synchronization

      [:Collega banca:] **Collegare la banca**

      Scheda di banca, quando proposto: avvia lo scarico automatico delle
      transazioni.
