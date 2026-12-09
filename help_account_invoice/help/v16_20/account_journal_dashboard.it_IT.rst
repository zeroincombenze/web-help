.. help-page:: account_journal_dashboard
   :title: Bacheca della contabilità
   :model: account.journal
   :view: account.account_journal_dashboard_kanban_view
   :view-type: kanban
   :priority: 96

Bacheca della contabilità
=========================

Fare clic sul pulsante [`Pronto`] per sapere come usare questo aiuto; fare
clic sul pulsante [`FAQ`] per le domande più comuni già risolte.

.. _description:

Descrizione
-----------

.. help-if:: module != accountant

   La bacheca aperta da **Fatturazione ‣ Bacheca**.

.. help-if:: module = accountant

   La bacheca aperta da **Contabilità ‣ Bacheca**.

**Scopo**: seguire il lavoro di ogni registro contabile e iniziarlo da
un'unica schermata. C'è una scheda per ogni registro delle aziende
selezionate.

.. help-version:: <19

   Qui non si creano registri: vedere *Come configurare*.

Un registro ancora senza documenti mostra un suggerimento, e si possono
trascinare file su una scheda: fatture su una scheda di vendita o di
acquisto, file degli estratti conto su una scheda di banca, allegati su una
scheda varie.

.. help-include:: account_journal_dashboard_cards.rst

.. help-include:: account_journal_dashboard_search.rst

.. help-include:: account_journal_dashboard_card_menu.rst

.. help-version:: >=19

   .. _new_record:

   Come inserire un nuovo record
   -----------------------------

   Con il diritto di accesso *Amministratore* premere [`Nuovo`] in alto a
   sinistra: si apre un registro vuoto. Compilarlo come descritto in *Come
   configurare*.

.. _report:

Stampe ed esportazione
----------------------

* La bacheca non stampa nulla e non esporta: aprire i documenti da una scheda
  (**⋮ ‣ Visualizza**) e stamparli o esportarli dalla loro lista.
* **⋮ ‣ Rendicontazione ‣ Analisi fatture**, su una scheda vendite o
  acquisti, apre l'analisi delle fatture come pivot o grafico.
* I grafici delle schede servono solo a vedere l'andamento: passare il mouse
  su una barra o su un punto per leggerne l'importo.

.. help-include:: account_journal_dashboard_see_also.rst

.. help-include:: account_journal_dashboard_example.rst

.. _faq:

Domande frequenti
-----------------

Fare clic sul pulsante [`Argomento`] per tornare alla pagina di aiuto specifica.

.. help-question:: Perché non vedo il menu Bacheca?

   .. help-if:: module != account_accountant

      Con la sola app Fatturazione il menu compare solo agli utenti con il
      diritto tecnico *Mostrare funzionalità contabili complete*:
      l'amministratore lo imposta in modalità sviluppatore in
      **Impostazioni ‣ Utenti e aziende ‣ Utenti**, scheda *Diritti di
      accesso*. Senza di esso le fatture si raggiungono dai menu *Clienti* e
      *Fornitori*.

   .. help-if:: module = account_accountant

      Il menu richiede il diritto di accesso *Fatturazione e banche* o
      *Amministratore*: l'amministratore lo imposta in **Impostazioni ‣
      Utenti e aziende ‣ Utenti**, campo *Fatturazione*. Con *Fatturazione*
      le fatture si raggiungono dai menu *Clienti* e *Fornitori*.

.. help-question:: Perché un registro non compare nella bacheca?

   La bacheca si apre con il filtro *Preferiti*, che mostra solo i registri
   segnati con la stella ★. Togliere il filtro dalla barra di ricerca per
   vederli tutti. La bacheca mostra solo i registri delle aziende
   selezionate: spuntare le altre aziende nel selettore delle aziende della
   barra in alto. Un registro archiviato compare solo con il filtro *In
   archivio*.

.. help-question:: Perché la bacheca è vuota?

   Non è ancora installato un piano dei conti, quindi non ci sono registri:
   la bacheca vuota mostra un collegamento per esplorare i piani dei conti
   delle nazioni disponibili.

.. help-question:: Perché il saldo e l'ultimo estratto conto sono diversi?

   Il saldo del conto considera tutte le transazioni, l'estratto conto solo
   quelle fino alla sua chiusura. Sono diversi finché alcune transazioni non
   sono ancora in un estratto conto, ad es. quelle importate dopo l'ultimo.

.. help-version:: <18

   .. help-question:: Cosa significa Vuoti nella sequenza?

      Mancano alcuni numeri del registro, di solito per documenti annullati o
      eliminati. Fare clic sull'avviso per elencare le registrazioni
      interessate.

.. help-version:: >=18

   .. help-question:: Cosa significano Operazioni varie, Registrazioni prive di hash e Sequenze irregolari?

      *Operazioni varie* sono registrazioni scritte direttamente sul conto
      bancario, che non vengono da una transazione bancaria né da un pagamento,
      dopo l'ultimo estratto conto; di solito sono errori da controllare.
      *Sequenze irregolari* avvisa che alcuni numeri del registro mancano o sono
      fuori ordine dall'ultima data di blocco, per documenti in bozza,
      annullati o eliminati. *Registrazioni prive di hash* avvisa che, su un
      registro con l'hash di inalterabilità, alcune registrazioni confermate non
      sono ancora protette. Fare clic sull'avviso per elencare le registrazioni
      interessate.

.. help-question:: Perché non vedo la stella e Configurazione nel menu ⋮?

   Sono in fondo al menu **⋮**, solo per il diritto di accesso
   *Amministratore*.

.. help-question:: Come si confermano tutte le registrazioni in bozza di un registro?

   Su una scheda varie usare **⋮ ‣ Operazioni ‣ Conferma tutte le
   registrazioni**: dopo la conferma ogni
   registrazione in bozza del registro è confermata. Sulle altre schede aprire i documenti
   da **⋮ ‣ Visualizza**, scegliere il filtro *Bozza*, selezionare i
   documenti e usare **Azioni ‣ Conferma registrazioni**.

.. help-include:: account_journal_dashboard_configure.rst

.. _footer:

Piè di pagina
-------------

Ultimo aggiornamento il 2026-12-09 06:57 · © 2026 Zeroincombenze srls <https://www.zeroincombenze.it>
