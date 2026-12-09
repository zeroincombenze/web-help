.. _fields:

Campi principali e pulsanti
---------------------------

**Scopo**: vedere a colpo d'occhio cosa attende ogni registro e iniziare il
lavoro dalla sua scheda.

**Campi principali**

* :field:`Nome del registro <name>`: fare clic per aprire i documenti del
  registro. Con più aziende selezionate è mostrata anche l'azienda.
* :field:`Tipologia <type>`: *Vendita*, *Acquisto*, *Banca*,
  :version:`<18|*Cassa* o;*|*Cassa*, *Carta di credito* o` *Varie*; decide i pulsanti e gli
  importi della scheda.
* :field:`Colore <color>`: contrassegna la scheda.
* **Altri campi**: fare clic sul pulsante [`Campi`] per l'aiuto di tutti gli
  altri campi della vista.

**Importi delle schede di vendita e di acquisto**: fare clic su una voce per
elencarne i documenti.

.. help-version:: <18

   * *Fatture da convalidare*: le bozze.
   * *Fatture non pagate* o *Fatture da pagare*: confermate e non pagate del
     tutto.
   * *Fatture in ritardo*: quelle con la scadenza passata.
   * *Da controllare*: i documenti da verificare.

.. help-version:: >=18

   * *Da convalidare*: le bozze.
   * *Non pagato* (vendite) o *Da pagare* (acquisti): confermate e non pagate
     del tutto.
   * *In ritardo*: quelle con la scadenza passata.
   * :version:`18|*Da controllare*;*|*Da esaminare*`: i documenti da
     verificare.

**Importi delle schede di banca e di cassa**

.. help-version:: 16

   * *Saldo corrente*: il saldo del conto.
   * *Outstanding Payments/Receipts*: pagamenti non ancora abbinati alla
     banca.
   * *Ultimo estratto conto*: il saldo finale dell'ultimo estratto conto.

.. help-version:: 17-19

   * *Saldo*: il saldo del conto.
   * *Ultimo estratto conto*: il saldo finale dell'ultimo estratto conto,
     quando è diverso dal *Saldo*.
   * *Pagamenti*: pagamenti non ancora abbinati alla banca.

.. help-version:: >=20

   * *Saldo*: il saldo del conto.
   * *Pagamenti in sospeso*: pagamenti non ancora abbinati alla banca.

.. help-version:: >=17

   * *Operazioni varie*: registrazioni scritte direttamente sul conto
     bancario; vedere *Domande frequenti*.

.. help-version:: >=19

   * *Estratto(i) conto non valido(i)*: estratti conto i cui saldi non
     tornano; fare clic per elencarli.

* Il grafico di una scheda di vendita\ :version:`<18|, acquisto`, banca o cassa
  mostra l'andamento degli importi; è grigio finché il registro non ha dati.

.. help-version:: <18

   *Vuoti nella sequenza* avvisa che mancano alcuni numeri del registro.

.. help-version:: >=18

   *Sequenze irregolari* e *Registrazioni prive di hash* avvisano sulla
   numerazione e sull'inalterabilità del registro; vedere *Domande frequenti*.

**Pulsanti**

.. help-version:: <18

   [`Nuova fattura`] **Creare una fattura cliente**

   Scheda di vendita: apre una fattura vuota in questo registro.

   [`Carica`] **Creare una fattura fornitore da un file**

   Scheda di acquisto: scegliere il file della fattura, viene creata una
   fattura in bozza.

   [`Crea manualmente`] **Creare a mano una fattura fornitore**

   Scheda di acquisto: apre una fattura fornitore vuota.

   [`Collega`] **Impostare la banca**

   Scheda di banca non ancora impostata: collega il conto bancario.

.. help-version:: 16

   [`Nuova operazione`] **Scrivere un movimento di cassa**

   Scheda di cassa: aggiunge un movimento di cassa.

.. help-version:: 17

   [`Nuova operazione`] **Scrivere un movimento**

   Schede di banca e di cassa: aggiunge a mano un movimento.

.. help-version:: <18

   [`Nuova registrazione`] **Creare una registrazione contabile**

   Scheda varie: apre una registrazione vuota.

.. help-version:: >=18

   [`Nuovo`] **Creare un documento**

   Schede di vendita, acquisto e varie: apre una fattura cliente, una fattura
   fornitore o una registrazione contabile vuota.

   [`Carica`] **Creare una fattura fornitore da un file**

   Scheda di acquisto: scegliere il file della fattura, viene creata una
   fattura in bozza.

   [`Transazioni`] **Aprire le transazioni**

   Schede di banca, cassa e carta di credito: i movimenti del conto.

   [`Configurazione banca`] **Impostare la banca**

   Scheda di banca non ancora impostata: collega il conto bancario.

.. help-version:: 18

   .. help-if:: module = account_accountant

      [`da riconciliare`] **Abbinare le transazioni**

      Il pulsante indica quante transazioni sono ancora da abbinare e apre la
      riconciliazione bancaria.

**⋮**, in alto a destra della scheda, apre il suo menù: vedere *Azioni sulla
scheda di un registro*.
