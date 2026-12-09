.. help-page:: home
   :title: Aiuto

Pronto aiuto
============

.. _developer_mode:

Attivare la modalità sviluppatore
---------------------------------

In alcuni menu viene richiesto di "Attivare la modalità sviluppatore". Questa
modalità mostra alcuni menu e funzioni che altrimenti sono nascosti.

.. image:: /web_context_help/static/description/devel_mode.png
   :alt: Attiva la modalità sviluppatore
   :width: 100%

.. _list_search:

Trovare, filtrare e raggruppare un elenco
-----------------------------------------

Ogni elenco ha una barra di ricerca in alto a destra, per trovare, filtrare e
raggruppare i suoi record.

Il video seguente mostra, passo dopo passo, come lavorare con un elenco
nell'app Contatti:

* passare dalla vista kanban alla vista elenco e viceversa;
* raggruppare i record per paese, espandere un gruppo e aprire un record,
  poi tornare all'elenco con il breadcrumb;
* togliere il raggruppamento;
* creare un filtro personalizzato sul paese, aggiungere il filtro *Aziende* e
  modificare il filtro personalizzato per cercare sulla provincia del paese e
  poi solo sulla provincia.

Notare la differenza tra i due filtri sulla provincia usati nel video:

* *Paese > Province > Nome provincia contiene Caserta* guarda l'elenco delle
  province del **paese** del contatto. L'Italia ha una provincia chiamata
  Caserta, quindi corrispondono tutti i contatti con paese Italia, ovunque
  abitino.
* *Provincia contiene Caserta* guarda la **provincia propria** del contatto,
  quella scritta nel suo indirizzo. Corrispondono solo i contatti con provincia
  Caserta (qui, due aziende).

.. help-video:: /web_context_help/static/description/filtering_v4.mp4
   :alt: Esempio di ricerca, filtro e raggruppamento dei contatti
   :width: 100%

.. _search_bar:

Cercare
~~~~~~~

Scrivere un valore nella casella di ricerca: un menu a discesa propone i campi
in cui cercarlo, ad es. *Cerca Cliente per: Rossi*. Sceglierne uno con i tasti
freccia e Invio, oppure con un clic; la piccola freccia accanto a un campo
elenca i record corrispondenti, per sceglierne esattamente uno. La ricerca
semplice usa l'operatore *contiene*, quindi maiuscole e minuscole non contano.

Ogni ricerca diventa un riquadro (un *facet*) dentro la barra di ricerca: si
toglie con la sua [`×`] o con il tasto Backspace. Le ricerche sullo stesso
campo sono unite da *o*, quelle su campi diversi da *e*.

.. _several_words:

Ricerche con più parole
~~~~~~~~~~~~~~~~~~~~~~~

A volte occorre cercare un testo di due o più parole. Si supponga di cercare
*Mario Rossi*, senza sapere se sia stato inserito come *Mario Rossi* oppure
come *Rossi Mario*, e che in archivio siano presenti i seguenti contatti:

.. list-table::
   :header-rows: 1

   * - #
     - Nome
     - CAP
     - Città
     - Provincia
   * - 1
     - Dr. Rossi Mario
     - 81055
     - Santa Maria Capua Vetere
     - Caserta
   * - 2
     - Mario De Rossi
     - 81055
     - Santa Maria di C.V.
     - Caserta
   * - 3
     - Rosso Forniture
     - 81055
     - S.Maria di Capua Vetere
     - Caserta
   * - 4
     - Rossi e Bianchi
     - 81028
     - S\. Maria a Vico
     - Caserta
   * - 5
     - Mario Bianchi
     - 27047
     - S.Maria della Versa
     - Pavia
   * - 6
     - Rossini
     - 28857
     - S\. Maria Maggiore
     - Verbano Cusio Ossola

Il video seguente mostra, passo dopo passo, come cambia il numero dei contatti
trovati al variare della ricerca. Ogni ricerca si scrive nella casella di
ricerca e si conferma con Invio; per iniziare la successiva si toglie la
precedente con la sua [`×`] o con Backspace.

#. Nella vista elenco, aggiungere la colonna *Provincia* con l'interruttore
   delle colonne opzionali, a destra dell'intestazione.
#. Cercare ``ross``: cinque contatti, 1, 2, 3, 4 e 6.
#. Cercare ``Rossi``: quattro contatti, 1, 2, 4 e 6. *Rosso Forniture* non
   viene trovato, contiene *Rosso* e non *Rossi*.
#. Aggiungere la ricerca ``Mario``: cinque contatti, 1, 2, 4, 5 e 6. La lista
   non si restringe, anzi si allarga.
#. Cercare ``Ross_ %``: tre contatti, 1, 3 e 4.
#. Costruire un filtro personalizzato con *e anche*, *Nome contiene Mario* e
   *Nome contiene Rossi*: due contatti, 1 e 2.
#. Togliere il filtro e cercare ``mario%rossi``: un contatto, il 2. Poi cercare
   ``rossi%mario`` **senza** togliere la ricerca precedente: due contatti, 1 e 2.

``Rossi`` e ``Mario`` sono cercati nello stesso campo, e questo è il modo in cui
Odoo combina più ricerche: le ricerche sullo stesso campo sono unite da
*oppure* (OR; il riquadro nella barra di ricerca mostra *Rossi o Mario*),
quelle su campi diversi da *e anche* (AND). Quindi la seconda ricerca aggiunge
i contatti con *Mario* invece di tenere solo quelli con entrambe le parole.

Per restringere la ricerca ci sono due modi.

**1. Un filtro personalizzato con AND.** È il metodo più preciso, ma richiede
più dati da inserire:

.. help-version:: >=17

   in **Filtri ‣ Aggiungi filtro personalizzato** scrivere una regola *Nome
   contiene Mario* e una seconda regola *Nome contiene Rossi*, scegliere che
   corrispondano *tutte* le regole e premere [`Aggiungi`].

.. help-version:: <17

   le condizioni di un singolo filtro personalizzato sono unite da *oppure*,
   quindi applicare due filtri personalizzati: **Filtri ‣ Aggiungi filtro
   personalizzato**, condizione *Nome contiene Mario*, [`Applica`]; poi di nuovo
   [`Aggiungi filtro personalizzato`], condizione *Nome contiene Rossi*,
   [`Applica`]. Due filtri personalizzati sono uniti da *e anche*.

Il risultato sono i contatti 1 e 2.

**2. Il carattere jolly.** È più rapido da impostare e sfrutta l'*oppure* tra le
ricerche sullo stesso campo: cercare ``mario%rossi`` e poi ``rossi%mario``.

Il ``_`` (trattino basso) vale esattamente un carattere: ``Ross_ %`` significa
*Ross*, una lettera qualsiasi, uno spazio e un testo qualsiasi, quindi trova
*Dr. Rossi Mario*, *Rosso Forniture* e *Rossi e Bianchi* (contatti 1, 3 e 4),
ma non *Mario De Rossi*, dove *Rossi* chiude il nome, né *Rossini*. Per lo
stesso motivo un ``%`` o un ``_`` scritto in una ricerca non è mai cercato come
carattere normale.

.. help-video:: /web_context_help/static/description/search_words_v3.mp4
   :alt: Esempio di ricerca con più parole nei contatti
   :width: 100%

.. help-include:: search_wildcard.rst

Filtri, raggruppamenti e preferiti
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. help-version:: >=17

   Il pulsante [`▾`] a destra della casella di ricerca apre tre colonne:
   **Filtri**, **Raggruppa per** e **Preferiti**.

.. help-version:: <17

   I pulsanti [`Filtri`], [`Raggruppa per`] e [`Preferiti`] sotto la casella di
   ricerca aprono i loro menu.

* **Filtri**: selezioni dei record già pronte. I filtri dello stesso gruppo
  (tra due linee di separazione) sono uniti da *o*, quelli di gruppi diversi da
  *e*. [`Aggiungi filtro personalizzato`] costruisce una condizione con un
  campo, un operatore e un valore\ :version:`>=17|, unite da *una qualsiasi* o
  da *tutte* le regole, e può includere i record archiviati`. I record
  archiviati sono nascosti: il filtro *Archiviato*, quando presente, li mostra.
* **Raggruppa per**: raggruppa le righe per un campo, ad es. per cliente;
  scegliendo un secondo raggruppamento ogni gruppo è diviso di nuovo. Fare clic
  sull'intestazione di un gruppo per aprirlo o chiuderlo: mostra il numero di
  record e i totali delle colonne numeriche. [`Aggiungi gruppo
  personalizzato`] raggruppa per qualsiasi campo.
* **Preferiti**: **Salva ricerca corrente** conserva ricerca, filtri e
  raggruppamenti con un nome; :version:`<=10|*Usa come predefinito*;*|*Filtro
  predefinito*` la applica ogni volta che il menu viene aperto e
  :version:`<=10|*Condividi con tutti gli utenti*;*|*Condiviso*` la rende
  visibile a tutti.

.. _navigation:

Muoversi
~~~~~~~~

* **Percorso** (breadcrumb), in alto a sinistra: la sequenza delle viste
  aperte, ad es. *Ordini di vendita / S00042*. Fare clic su un passo per
  tornarci; è meglio del pulsante Indietro del browser, che può perdere la
  ricerca.
* **Cambio vista**, in alto a destra: mostra gli stessi record come schede
  kanban, elenco o, dove disponibili, calendario, pivot e grafico, mantenendo
  la ricerca.
* **Paginatore**, accanto al cambio vista: *1-80 / 97* indica i record da 1 a
  80 su 97. Le frecce passano alla pagina successiva o precedente; fare clic
  sui numeri per cambiarli, ad es. *1-200* per vedere più righe. In una
  maschera il paginatore mostra la posizione del record, e le frecce aprono il
  record successivo o precedente dell'elenco.

.. help-version:: >=13

   Alcuni elenchi hanno un pannello laterale a sinistra (ad es. le categorie
   delle **App**): un clic su una voce filtra l'elenco.

.. _import_export:

Importare ed esportare dati
---------------------------

Ogni elenco può essere salvato in un file di foglio di calcolo ed essere
caricato da uno: per portare i dati altrove, per caricare molti record in una
volta o per modificare molti record insieme.

.. _export:

Esportare
~~~~~~~~~

#. Aprire l'elenco, cercare e filtrare i record che servono e spuntarli. La
   casella nell'intestazione spunta tutti i record della pagina\ :version:`<=12|,
   e con essa sono esportati tutti i record trovati;*|, poi [\`Seleziona tutto\`]
   spunta tutti i record trovati`.
#. Premere :version:`<=10|**Azione ‣ Esportazione**;<=16|**Azione ‣
   Esporta**;*|**⚙ Azioni ‣ Esporta**`.
   :version:`>=17|Senza alcun record spuntato, **⚙ ‣ Esporta tutto** (l'ingranaggio
   accanto al titolo della vista) esporta tutti i record trovati.`
#. Scegliere i campi: cercarli in *Campi disponibili* e aggiungerli a *Campi da
   esportare*, poi trascinarli per cambiarne l'ordine. Un elenco di campi usato
   spesso si può salvare e riprendere:
   :version:`<=12|**Salva l'elenco dei campi**;*|**Modello ‣ Nuovo modello**`.
#. Spuntare :version:`<=10|*Esportazione compatibile alla successiva
   importazione*;<=12|*Esportazione compatibile con l'importazione*;*|*È un
   aggiornamento dati (compatibile con l'importazione)*` quando il file sarà
   reimportato: sono proposti solo i campi importabili ed è esportato anche
   l'identificativo del record (*ID esterno*).
#. Scegliere il formato, :version:`<=10|*CSV* o *Excel*;*|*XLSX* o *CSV*`, e
   premere [`Esporta`]: il browser scarica il file.

.. _import:

Importare
~~~~~~~~~

#. Aprire l'elenco in cui vanno i record e premere
   :version:`<=12|il pulsante [\`Importa\`] accanto a [\`Crea\`];13-16|**Preferiti ‣
   Importa record**;*|**⚙ ‣ Importa record** (l'ingranaggio accanto al titolo
   della vista)`.
#. Premere :version:`<=10|[\`Carica File\`];*|[\`Carica file dati\`]` e scegliere
   il file, :version:`<=10|CSV o Excel;*|XLSX, XLS, ODS o CSV`. Per un file CSV
   controllare la codifica, il separatore e il delimitatore di testo
   (:version:`<=10|opzioni;*|**Formattazione**`): Odoo si aspetta virgole e
   doppi apici.
#. Odoo abbina ogni colonna del file a un campo in base al titolo: controllare
   gli abbinamenti e scegliere il campo delle colonne non riconosciute; una
   colonna senza campo non viene importata. I campi dei record collegati sono
   mostrati da *Visualizzare i campi di relazione (avanzato)*.
#. Premere :version:`<=10|[\`Valida\`];*|[\`Prova\`]`: Odoo controlla tutto il file
   senza salvare nulla ed elenca gli errori con le loro righe. Correggere il
   file e caricarlo di nuovo.
#. Premere [`Importa`].

⚠ **Attenzione!** Un'importazione non si può annullare. Per trovare i record
appena importati, raggruppare o filtrare l'elenco per *Creato il*.

Buono a sapersi:

* **Modificare molti record**: esportarli come compatibili con l'importazione,
  cambiare le colonne nel foglio di calcolo, mantenere la colonna *ID esterno*
  (``id``) e reimportare il file. Le righe con un ID aggiornano il loro record,
  quelle senza ID creano nuovi record: un'importazione senza ID ripetuta due
  volte crea ogni record due volte.
* **I record collegati** (cliente, nazione, prodotto, …) sono trovati per nome,
  oppure per identificativo in una colonna intitolata ad es. ``Country/External
  ID``. Importare prima i record collegati.
* **Le date** sono lette senza dubbi nella forma ``AAAA-MM-GG`` (ad es.
  ``2026-03-01``); in un file Excel usare vere celle di tipo data.
* **I file grandi** possono fermarsi per un time-out: dividerli in file più
  piccoli.

Aiuto sull'aiuto
================

.. _description:

Benvenuto
---------

Questo è l'aiuto del tuo Odoo. Premere [`Sommario`] nell'intestazione per
vedere tutte le pagine di aiuto disponibili: l'elenco cresce con ogni modulo
di aiuto installato (ad es. fatture, ordini di vendita, termini di pagamento).

.. _usage:

Aiuto della vista corrente
--------------------------

Premere il pulsante |sos| nel pannello di controllo di qualsiasi vista: la
finestra di aiuto apre la pagina che spiega quella vista. La scheda di Odoo
resta utilizzabile e, con *Segui Odoo* attivo, la finestra di aiuto segue la
navigazione. Se una vista non ha una pagina, una pagina automatica elenca
l'aiuto dei suoi campi.

.. |sos| unicode:: U+1F6DF

.. _navigate:

Muoversi nell'aiuto
-------------------

Una pagina lunga inizia con il suo **Indice**: fare clic su un titolo per
saltare a quella sezione. Nel testo:

* un collegamento a un'altra pagina o sezione la apre nella finestra di aiuto;
  il pulsante Indietro del browser torna alla pagina precedente;
* il nome di un campo mostrato come collegamento (ad es. nella pagina
  **Campi**) evidenzia quel campo nella scheda di Odoo, per vedere dove si
  trova nella maschera.

.. _buttons:

I pulsanti dell'intestazione
----------------------------

L'intestazione mostra solo i pulsanti utili per la pagina che si sta
leggendo:

* **Segui Odoo**: se attivo, la finestra di aiuto cambia pagina ogni volta che
  si apre un'altra vista in Odoo; se non attivo, resta sulla pagina che si sta
  leggendo, ad es. per tenerla aperta mentre si lavora altrove.
* [`Argomento`]: in una pagina, compare quando la vista di Odoo ha una pagina
  diversa da quella che si sta leggendo (ad es. dopo aver aperto il
  **Sommario**, o con *Segui Odoo* non attivo): riporta all'aiuto della vista
  corrente. Nelle pagine [`FAQ`], [`Esempio`] e [`Campi`] riporta alla pagina a
  cui appartengono.
* [`Pronto`]: apre questa pagina, l'aiuto generale, da qualsiasi pagina.
* **Aiuto generale**: mostrato nelle pagine scritte per un caso particolare, ad
  es. un tipo di ordine: apre l'aiuto generale dello stesso record.
* **Esempio**: apre un esempio svolto della pagina, in una pagina a sé.
* [`FAQ`]: apre le domande frequenti della pagina, vedere sotto.
* **Campi**: elenca tutti i campi della maschera con la loro spiegazione; fare
  clic sul nome di un campo per evidenziarlo in Odoo.
* **Sommario**: elenca tutte le pagine di aiuto, raggruppate per modulo; fare
  clic su un titolo per aprirla.
* [`Modifica`]: solo per gli editor dell'aiuto, vedere *Modificare questa pagina*.

.. _faq_button:

Domande frequenti (FAQ)
-----------------------

Le domande su una pagina sono tenute a parte, così la pagina resta breve: il
pulsante [`FAQ`] compare solo quando la pagina ha delle domande. Premerlo per
aprirle in una pagina a sé: ogni domanda è un riquadro con la domanda in
grassetto e la risposta sotto. Scorrere l'elenco, oppure scrivere una parola
del proprio dubbio nella casella di ricerca (ad es. *ricostruisci*) per andare
subito alla domanda che risponde. Premere [`Argomento`] per tornare alla
pagina.

Anche questa pagina ha le sue FAQ: provare il pulsante [`FAQ`].

.. _search:

Cercare un testo nell'aiuto
---------------------------

La casella nell'intestazione cerca un testo nella pagina, come Ctrl+F del
browser (che porta a questa casella). Maiuscole e accenti sono ignorati; il
testo tra virgolette è cercato come frase esatta. Con più parole sono mostrati
prima i punti in cui sono vicine tra loro; se non ce ne sono, il contatore
mostra *qualsiasi parola* e ogni parola è cercata da sola.

Il contatore mostra l'occorrenza corrente e il totale, ad es. *2/5*. Premere
Invio o ▼ per l'occorrenza successiva, Maiusc+Invio o ▲ per la precedente, Esc
per cancellare la ricerca. La ricerca guarda solo la pagina che si sta
leggendo: per cercare tra le domande, aprire prima le [`FAQ`].

.. _configure:

Modificare questa pagina
------------------------

Gli editor dell'aiuto vedono il pulsante [`Modifica`] nell'intestazione: apre
la pagina in *Aiuto > Editor dell'aiuto > Pagine di aiuto*, dove il contenuto
può essere adattato all'azienda, compresa questa pagina. Una pagina
modificata mantiene la versione dell'utente all'aggiornamento del modulo. Un
editor dell'aiuto di livello **Utente** modifica una copia delle pagine con
priorità 64 o più, ad es. questa pagina: [`Modifica`] crea la copia, con la
priorità predefinita, e la apre.

Senza scrivere RST, un editor dell'aiuto sceglie quale pagina mostrare da
*Aiuto ‣ Editor dell'aiuto ‣ Regole di aiuto* o dalla scheda
**Regole** di una pagina: campo del modello della pagina (selezione, booleano o
many2one), *è* o *non è*, e i valori (selezione), la casella (booleano) o il
record (many2one). Una pagina con regole è mostrata quando una di esse è
soddisfatta, e anche il ``:when:`` della sua sorgente.

Le regole valgono solo per le pagine **Clear cut**: una pagina clear cut è
mostrata solo quando una delle sue regole è soddisfatta. Ogni pagina ha una
**Priorità**, 1 è la più alta. Le pagine clear cut sono controllate per prime,
in ordine di priorità: è mostrata la prima con una regola soddisfatta. Se
nessuna regola è soddisfatta, è mostrata la pagina generale (non clear cut, le
sue regole sono ignorate) con la priorità più alta. Le pagine
dell'amministratore hanno 32 come predefinito, quelle costruite dai moduli 96:
sono l'ultima alternativa, sempre disponibile. La priorità di una pagina di
modulo è data dall'opzione ``:priority:`` del suo ``help-page``, 96 se manca.

Una pagina clear cut, o di priorità 64 o inferiore, mostra nella finestra di
aiuto il pulsante [`Aiuto generale`]: apre la pagina generale di priorità 64 o
superiore con la priorità più alta, per lo stesso record, di solito la pagina
del modulo.

Criteri di visibilità
~~~~~~~~~~~~~~~~~~~~~

La priorità dice di che tipo è una pagina: da 64 in su
è una pagina di aiuto **generale**, sotto 64 è una pagina di aiuto
**personalizzata**. L'utente può sempre leggere entrambe: la pagina
personalizzata, quando esiste, è quella mostrata, e il suo pulsante
[`Aiuto generale`] apre la pagina generale. Questi sono i valori da usare:

* **96**: pagina di aiuto generale di un modulo. È il default di
  ``:priority:``.
* **48**: pagina di aiuto personalizzata di un modulo. È mostrata al posto della
  pagina generale, che resta a un clic di distanza.
* **da 65 a 95**: pagina di un modulo che sostituisce la pagina generale di un
  altro modulo: la pagina sostituita non è più raggiungibile con i pulsanti
  dell'aiuto. Questa configurazione è **deprecata**.
* **32**: pagina modificata a mano dall'utente finale, è il default. Ha la
  precedenza sulle pagine dei moduli, sia quelle a 48 sia quelle a 96.
* **da 13 a 31**: pagina di un modulo che le modifiche dell'utente non devono
  scavalcare: è mostrata anche quando l'utente ha una pagina di priorità 32.

La precedenza vale tra pagine dello stesso genere: una pagina clear cut con una
regola soddisfatta è mostrata prima di qualsiasi pagina non clear cut,
qualunque siano le priorità.

Esempio: ordini di vendita con un aiuto diverso per ogni *sale_order_type* OCA.
Creare una pagina per tipo (*Pagine di aiuto ‣ Nuovo*: chiave, titolo, modello
``sale.order``, tipo vista ``form``, contenuto), spuntare *Clear cut* e
aggiungere la regola *Tipo è <il tipo>*. Gli ordini degli altri tipi mantengono l'aiuto standard dell'ordine
di vendita. Una pagina creata così, o con **Duplica** della pagina standard
(chiave seguita da " (copy)"), non ha sorgente: è conservata dalla
ricostruzione delle pagine.

.. _write_rst:

Come scrivere il sorgente RST
-----------------------------

Scrivere l'aiuto di un modulo: mettere i file RST in ``help/common/`` o nella
cartella di un gruppo di versioni Odoo (``help/v10``, ``help/v11_14``,
``help/v15``, ``help/v16_20``); il file del gruppo prevale su quello comune con
lo stesso nome. I gemelli italiani si chiamano ``pagina.it_IT.rst``.

Struttura standard: ogni pagina ha queste sezioni, in quest'ordine, con la loro
etichetta e il loro titolo; alcune valgono solo per la maschera o solo per
l'elenco (una vista kanban segue le regole dell'elenco):

* *Indice*: costruito dalla finestra di aiuto, non si scrive in RST; elenca le
  sezioni rimaste nella pagina, tranne il piè di pagina; le sezioni di una
  pagina con più parti (titoli di primo livello) sono raggruppate per parte
* ``description`` *Descrizione*: sintesi della vista / modello. Subito sotto il
  titolo della pagina, prima di questa sezione, ogni pagina ha il paragrafo
  "Fare clic sul pulsante ``[`Pronto`]`` per sapere come usare questo aiuto;
  fare clic sul pulsante ``[`FAQ`]`` per le domande più comuni già risolte."
* ``statusbar`` *Barra di stato*: solo la maschera con una barra di stato, ogni
  stato nell'ordine della barra e il pulsante che porta al successivo
* ``notices`` *Avvertenze importanti prima di iniziare*: facoltativa, i requisiti
  da soddisfare prima dell'azione, ognuno con un collegamento in *Vedere anche*
* ``fields`` *Campi principali e pulsanti*: i campi principali e i pulsanti
  della vista; un elenco / kanban senza pulsanti ha solo *Campi principali*
* ``search`` *Suggerimenti per la ricerca*: solo elenco / kanban, come trovare,
  filtrare e raggruppare
* ``selection_actions`` *Azioni sui record selezionati*: solo elenco / kanban,
  i pulsanti e le azioni disponibili quando uno o più record sono selezionati;
  per un kanban le cui schede hanno un menù (i tre puntini), le voci di quel
  menù
* ``new_record`` *Come inserire un nuovo record*: nella maschera, passi per
  inserire un record; in elenco / kanban, un breve testo sul pulsante
  [`Nuovo`] ([`Crea`] fino a Odoo 15)
* ``duplicate`` *Come duplicare un record*: solo maschera, dove si trova il
  comando **Duplica**, cosa la copia conserva e cosa azzera o rinomina, cosa
  controllare prima di salvarla, oppure perché il modello non può essere
  duplicato
* ``update_record`` *Come modificare un record*: nella maschera, passi per
  modificare un record; in elenco / kanban, un breve testo: fare clic su una
  riga (elenco) o su una scheda (kanban) per aprire la sua maschera
* ``cancel`` *Come annullare o eliminare un record* quando il modello ha il
  campo ``state``, altrimenti *Come archiviare o eliminare un record*:
  solo maschera ed elenco, non nelle pagine kanban; passi per annullare (o
  archiviare) un record,
  ripristinarlo ed eliminarlo, con le condizioni che impediscono ogni passo
* ``mistakes`` *Errori comuni*: facoltativa, gli errori più frequenti, il loro
  messaggio e come risolverli
* ``report`` *Stampe ed esportazione*: stampe, allegato pdf, esportazione
* ``actions`` *Altre azioni*: le azioni che non rientrano nelle sezioni
  precedenti, ad es. pagare, inviare, stampare; solo maschera, una pagina di elenco / kanban
  di solito non l'ha
* ``see_also`` *Vedere anche*: collegamenti alle pagine di aiuto degli oggetti
  collegati alla pagina
* ``example`` *Esempi*: esempi utili, in una pagina a parte aperta dal pulsante
  [`Esempio`]
* ``faq`` *Domande frequenti*: blocchi ``help-question``, in una pagina a parte
  aperta dal pulsante [`FAQ`]; il primo paragrafo, prima della prima domanda, è
  sempre "Fare clic sul pulsante ``[`Argomento`]`` per tornare alla pagina di
  aiuto specifica."
* ``configure`` *Come configurare*: impostazioni e configurazione
* ``footer`` *Piè di pagina*: data e ora dell'ultimo aggiornamento della pagina e nota di
  copyright, non nell'indice

Una sezione che non si applica contiene una riga che lo dice; ``new_record`` e
``update_record`` si omettono quando la vista non permette di creare o di
modificare.

::

    .. help-page:: partner
       :title: Partner
       :model: res.partner
       :view: base.view_partner_form
       :view-type: form
       :when: is_company = True
       :priority: 96

    .. help-include:: parte_comune.rst

    .. help-inherit:: altro_modulo.partner
       :section: usage
       :position: after

       RST aggiunto dopo la sezione con etichetta "usage"

    .. help-question:: Come aggiungo un'etichetta?

       Usare il campo :field:`Etichette <category_id>`.

    .. help-question::
       :auto:

``:when:`` mostra la pagina solo quando il record aperto (i suoi campi di
selezione, booleani e many2one) o il menu (le sue chiavi di contesto
``default_<campo>``) corrispondono: condizioni ``campo = valore``,
``campo != valore``, più valori separati da virgola, più condizioni unite da
``and``. Quando il valore non è noto la pagina non è usata, ad es.
``move_type != entry`` tiene l'aiuto delle fatture lontano dalle registrazioni
contabili, che usano la stessa maschera delle fatture. Il valore di un many2one
è l'xmlid o l'id del record, ad es.
``type_id = sale_order_type.normal_sale_type``; ``False`` significa vuoto. Tra
le pagine della stessa priorità che possono essere mostrate vince quella che
soddisfa più condizioni: una pagina con ``:when:`` prevale sulla pagina senza.

``:position:`` vale ``before``, ``after``, ``replace`` o ``remove``.
``:auto:`` costruisce le domande dall'aiuto dei campi del modello della pagina.

Una pagina mostra solo il testo della versione di Odoo in uso: mettere i
blocchi specifici di una versione in ``help-version`` e le parole specifiche
nel ruolo ``:version:``; le cartelle per versione restano per i file interi
che cambiano.

::

    .. help-version:: >=17

       RST mostrato da Odoo 17 in poi (sezioni ammesse)

    Premere :version:`16|**Crea e visualizza fattura**;17|**Crea bozza fattura**;>=18|**Crea bozza**`.

Condizioni: ``16``, ``16-18``, ``>=17``, ``>17``, ``<=16``, ``<17``, or un asterisco
(l'asterisco: qualsiasi versione), più condizioni separate da virgola (``10,16``). Il ruolo
mostra il testo della prima condizione soddisfatta, con il markup in linea ma
senza altri ruoli; scrivere ``\ `` prima del ruolo quando è attaccato alla
parola precedente.
I ruoli ``:field:`` e ``:tour:`` evidenziano un campo o avviano un tour nella scheda di Odoo.

Un pulsante si scrive tra ``[`` e ``]`` con l'etichetta tra apici inversi, ed è
mostrato come un [`pulsante`], l'etichetta dentro una cornice. Una scheda di una
maschera si scrive con apici inversi doppi ed è mostrata come una [``Scheda``],
l'etichetta dentro una cornice senza la linea bassa. Dentro ``:version:`` gli
apici inversi sono preceduti da una barra inversa::

    [`Salva`]
    [``Generale``]
    :version:`<16|[\`Crea\`];*|[\`Nuovo\`]`

Un'azione, ad es. una voce del menu **Azioni**, si scrive tra ``[:`` e ``:]``
ed è mostrata come [:Storna:], l'etichetta con il bordo superiore e inferiore.
Non serve alcun escape dentro ``:version:``::

    [:Storna:]

I ruoli non si possono annidare, e un ruolo, un pulsante o una scheda non si
possono scrivere dentro un testo in corsivo o in grassetto. Corsivo e grassetto
si scrivono con uno o due asterischi attorno alle parole (*corsivo*,
**grassetto**); in un blocco di codice gli asterischi restano come sono
scritti. Le pagine di aiuto scrivono così tutti i pulsanti; i percorsi di menu
(``**Vendite ‣ Ordini**``), le voci di menu dopo ‣ e i titoli restano in
grassetto.

Il testo che ha senso solo con un altro modulo va in ``help-if``: è mostrato
solo quando il modulo è installato, o il modello esiste. Le pagine sono
ricostruite quando un modulo o un modello citato da una condizione è
installato o rimosso, in qualunque ordine siano installati i moduli.

::

    .. help-if:: module = sale

       Fatturazione da ordine di vendita
       ---------------------------------

       RST mostrato solo quando sale è installato (sezioni ammesse)

    .. help-if:: model = sale.order and module != purchase

       RST mostrato quando sale.order esiste e purchase non è installato

Condizioni: ``module`` o ``model``, ``=`` (almeno uno dei nomi separati da
virgola è installato / esiste) o ``!=`` (nessuno di essi), più condizioni
unite da ``and``.

Immagini e video
~~~~~~~~~~~~~~~~

Le **immagini** sono scritte nella sorgente RST della pagina con la direttiva
``image``. Il file è nella cartella ``static/`` di un modulo, ad es.
``static/description/`` del modulo, e il percorso è l'URL del file,
che inizia con il nome tecnico del modulo::

    .. image:: /web_context_help/static/description/devel_mode.png
       :alt: Attiva la modalità sviluppatore
       :width: 100%

Scrivere una descrizione in ``:alt:`` e ``:width: 100%`` per adattare
l'immagine alla finestra di aiuto. L'immagine fa parte della sorgente, quindi
ogni lingua della pagina la mostra. Un'immagine si può aggiungere alla pagina
anche con l'editor di Odoo, come in qualsiasi altro campo HTML.

I **video** della cartella static di un modulo si scrivono nella sorgente RST
con la direttiva ``help-video``, come le immagini; l'argomento è l'URL del file
(``.mp4``, ``.m4v``, ``.webm``, ``.ogv``, ``.ogg``, ``.mov``), che inizia con il
nome tecnico del modulo::

    .. help-video:: /web_context_help/static/description/demo.mp4
       :alt: Come creare un contatto
       :width: 100%

``:alt:`` è il titolo del lettore, ``:width:`` la sua larghezza massima (960px
se manca). Il lettore è quello dell'editor di pagina, avviato da un clic. Il
file viaggia con il modulo, quindi ogni server lo ha e ogni lingua della pagina
lo mostra.

Un editor dell'aiuto può anche inserire un video nella pagina HTML
dall'interfaccia di Odoo. Nell'editor della pagina premere il pulsante a forma
di pellicola della barra mobile (o scrivere */Help video*): l'elenco mostra i
video trovati nella cartella ``static/`` dei moduli installati (e, per le
pagine più vecchie, quelli della cartella del parametro di sistema
``web_help_video_path``, vedere *Configurazione*); quello scelto è inserito
dopo il paragrafo corrente, con lo stesso URL usato dalla direttiva
``help-video``. La pagina mantiene il video quando il modulo è aggiornato, come
qualsiasi altra modifica della pagina.

I **tour guidati** sono scritti anche nella sorgente RST della pagina (vedere
sotto) ma richiedono un altro modulo: sono mostrati solo quando *Context help
tours* (``web_context_help_tour``) è installato.

Flussi di stato
~~~~~~~~~~~~~~~

``help-flow`` disegna un flusso di stato, una freccia per riga come in Mermaid:
``Da --> A : etichetta``. Ogni stato è un nome senza spazi né simboli
(``Bozza``), o un testo qualsiasi scritto come pulsante (``[`In pagamento`]``),
o un testo con un collegamento (``[`Annullata|#cancel`]``). Un'etichetta
scritta come pulsante o come azione è mostrata incorniciata allo stesso modo. Il primo stato e le frecce che lo
seguono formano la linea principale, gli altri stati vanno sotto. I colori
seguono la finestra di aiuto.

::

    .. help-flow::
       :alt: Stati di una fattura

       Bozza --> Confermata : [`Conferma`]
       Confermata --> Bozza : [`Reimposta a bozza`]
       Bozza --> Annullata : [`Annulla`]

I flussi che cambiano per versione o modulo vanno in blocchi ``help-version`` o
``help-if``, attorno all'intera direttiva.

Un pulsante scritto ``[`Etichetta|collegamento`]`` o un'azione scritta
``[:Etichetta|collegamento:]`` è anche un collegamento, nel testo e nei flussi. Il collegamento è una sezione della pagina
(``#cancel``), un'altra pagina di aiuto
(``/web_context_help/page/<modulo>.<nome>``) o un indirizzo web.

Tour guidati
~~~~~~~~~~~~

``help-tour`` scrive un tour guidato nella pagina, dove serve, ad es. in
*Come inserire un nuovo record*. Con il modulo *Tour dell'aiuto contestuale*
(``web_context_help_tour``) installato, la finestra di aiuto mostra un
pulsante: premuto, esegue i passi nella scheda di Odoo, uno alla volta,
oscurando lo schermo intorno all'elemento del passo, con i pulsanti
**Indietro**, **Avanti** e **Interrompi**. Senza quel modulo il tour non è
mostrato. I passi sono scritti nella pagina, quindi il gemello italiano ha il
suo testo e ``help-version`` / ``help-if`` funzionano anche dentro il tour.

::

    .. help-tour:: res_partner_new
       :label: Mostrami come creare un contatto

       .. help-step:: new
          :click:

          Premere **Nuovo** per aprire la maschera di un contatto vuoto.

       .. help-step:: field:name
          :position: right

          Digitare il nome: è l'unico campo obbligatorio.

``:label:`` è il testo del pulsante, *Mostrami come* se manca.
Obiettivi di ``help-step``: ``field:<nome campo>`` (il campo e la sua
etichetta; la colonna in un elenco), ``button:<nome pulsante>``,
``tab:<nome pagina del notebook>``, ``menu:<xmlid del menu>``,
``css:<selettore>``, oppure ``new``, ``save``, ``discard``, ``search``,
``filters``, ``actions`` (menu dell'ingranaggio), ``breadcrumb``,
``statusbar``. ``:click:``: **Avanti** preme l'obiettivo per l'utente, ad es.
**Nuovo**; ``:position:`` colloca il fumetto (``auto``, ``top``, ``bottom``,
``left``, ``right``). Un passo il cui obiettivo non è sullo schermo lo
attende: l'utente apre la schermata, o fa quanto chiede il passo precedente.
Gli obiettivi sono quelli della versione di Odoo: mettere il tour in un
blocco ``help-version`` delle versioni su cui è stato verificato.

.. _help_configuration:

Configurazione dell'aiuto
-------------------------

Non serve configurazione. Le pagine sono ricostruite all'avvio del server quando
cambia una sorgente di aiuto; un editor dell'aiuto può forzarlo con
**Ricostruisci tutte le pagine** in *Aiuto > Editor dell'aiuto > Pagine di
aiuto*.

Livello di aiuto degli utenti
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Ogni utente interno legge l'aiuto. Il livello di aiuto di un utente si imposta
nella scheda utente (*Impostazioni > Utenti*, campo **Aiuto contestuale** nella
sezione *Altro*):

* vuoto: nessuna modifica, l'aiuto è solo letto;
* **Nessun aiuto**: l'aiuto non è mostrato all'utente: niente pulsante |sos|
  nelle viste, niente menu |sos|, e le pagine di aiuto sono rifiutate;
* **Utente**: modifica le pagine di aiuto con priorità minore di 64 e le loro
  regole. Modificando una pagina con priorità 64 o più, ad es. una pagina di un
  modulo (96), se ne crea una copia con la priorità predefinita (32) e si
  modifica la copia: avendo priorità più alta, è mostrata al posto
  dell'originale;
* **Sistema**: modifica tutte le pagine di aiuto.

I livelli **Utente** e **Sistema** non richiedono diritti di amministratore:
hanno, aprendo l'app **Aiuto**, il menu *Editor dell'aiuto* nella barra in alto
(pagine, regole, domande poste) e il pulsante [`Modifica`] della finestra di
aiuto.

Il campo imposta anche il livello degli amministratori: partono come **Sistema**
(all'installazione del modulo, o se lo avevano già prima di questa versione) e
possono essere abbassati a **Utente**, a nessuna modifica o a **Nessun aiuto**.
Un utente reso amministratore in seguito non ha un livello di aiuto predefinito.

Video
~~~~~

L'editor di pagina elenca i video trovati nella cartella ``static/`` dei moduli
installati (escluse ``lib`` e ``node_modules``); sono serviti dalla route static
di Odoo e viaggiano con il modulo.

I video della cartella del parametro di sistema ``web_help_video_path``
(predefinito ``~/Video``, la home dell'utente che esegue Odoo, sottocartelle
comprese) sono elencati dopo, così le pagine scritte con la versione precedente
mantengono i loro video; si cambia in *Impostazioni > Tecnico > Parametri di
sistema*.

.. _faq:

Domande
-------

Fare clic sul pulsante [`Argomento`] per tornare alla pagina di aiuto specifica.

.. help-question:: Premendo il pulsante di aiuto non si apre nessuna finestra. Perché?

   Il browser ha bloccato la finestra pop-up: consentire i pop-up per il sito
   di Odoo (l'icona a destra della barra degli indirizzi) e premere di nuovo il
   pulsante.

.. help-question:: La finestra di aiuto mostra una pagina che non riguarda la mia vista. Perché?

   *Segui Odoo* non è attivo, oppure si è aperta un'altra pagina dall'aiuto.
   Premere [`Argomento`] per tornare all'aiuto della vista corrente, oppure
   attivare *Segui Odoo*.

.. help-question:: Perché non vedo il pulsante FAQ?

   La pagina che si sta leggendo non ha domande. I pulsanti [`FAQ`],
   [`Esempio`], [`Campi`] e [`Aiuto generale`] compaiono solo nelle pagine che
   li prevedono.

.. help-question:: La pagina elenca solo i campi della maschera. Perché?

   Nessuno ha ancora scritto una pagina per questa vista: l'aiuto mostra una
   pagina automatica con la spiegazione dei suoi campi.

.. help-question:: Perché un utente non vede il pulsante di aiuto?

   Il livello di aiuto dell'utente è **Nessun aiuto**. Aprire la scheda utente
   (*Impostazioni > Utenti*, campo **Aiuto contestuale** nella sezione *Altro*)
   e scegliere vuoto (l'aiuto è solo letto), **Utente** o **Sistema**: l'utente
   vede il pulsante |sos| dopo aver ricaricato la pagina. Vedere *Livello di
   aiuto degli utenti*.

.. help-question:: Come evitare che un utente modifichi la pagina di aiuto standard?

   Lasciare vuoto il campo **Aiuto contestuale** dell'utente: l'utente legge
   l'aiuto e non può modificarlo. Un utente di livello **Utente** non può
   cambiare una pagina standard, cioè una pagina con priorità 64 o più (le
   pagine dei moduli hanno 96): [`Modifica`] crea una copia con la sua priorità
   e l'originale resta com'è. Solo gli utenti di livello **Sistema** modificano
   tutte le pagine, quindi dare quel livello a poche persone.

.. _footer:

Piè di pagina
-------------

Ultimo aggiornamento il 2026-12-09 06:44 · © 2026 Zeroincombenze srls <https://www.zeroincombenze.it>
