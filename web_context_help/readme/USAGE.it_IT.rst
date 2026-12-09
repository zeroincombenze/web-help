Il menu |sos|, in cima all'albero dei menu, apre la pagina iniziale
dell'aiuto nella finestra di aiuto. Il pulsante **Sommario** nell'intestazione
elenca, raggruppate per modulo, le pagine di ogni modulo di aiuto installato;
**Pronto** torna alla pagina iniziale. Gli utenti abilitati a modificare le
pagine di aiuto vedono anche **Modifica**, che apre la pagina nel backend:
anche la pagina iniziale può essere adattata come ogni altra pagina.
Nell'editor, il pulsante con la pellicola della barra mobile (o il comando
*/Video di aiuto*) elenca i video della cartella dei video: quello scelto è
inserito dopo il paragrafo corrente, come lettore avviato con un clic. Per
togliere un video, premere Backspace nella riga dopo o Canc nella riga prima. In
modalità sviluppatore il pulsante **</>** mostra il codice HTML della pagina.

Premere il pulsante |sos| del pannello di controllo. La pagina è cercata per
xmlid della vista, poi per modello e tipo vista, poi per modello; altrimenti
una pagina automatica elenca l'aiuto dei campi.

La casella nell'intestazione della finestra di aiuto cerca un testo nella
pagina, come Ctrl+F del browser (che la seleziona). Maiuscole e accenti sono
ignorati, come gli a capo e le parole in grassetto o con link. Con più parole
quelle di 1-2 lettere sono ignorate e sono mostrati solo i punti in cui sono tutte entro 12 parole nello stesso
paragrafo; se non ce ne sono, è mostrata ogni occorrenza di ogni parola e il
contatore indica *qualsiasi parola*. Il testo tra virgolette
(``"bozza fattura"``) è cercato come frase esatta.
**Invio** / ▼ e **Maiusc+Invio** / ▲ passano all'occorrenza successiva /
precedente, **Esc** annulla la ricerca.

Le sezioni *Esempio* e *Domande frequenti* di una pagina e l'aiuto dei campi
del suo modello sono mostrati in pagine a parte, aperte dai pulsanti
[`Esempio`], [`FAQ`] e [`Campi`] nell'intestazione della finestra di aiuto; il pulsante |sos|
torna alla pagina (nelle pagine Esempio, FAQ e Campi si chiama [`Argomento`]).
Le domande costruite da ``help-question`` ``:auto:`` sono
lasciate alla pagina **Campi**.

Passando da una pagina all'altra della finestra di aiuto, il pulsante
[`Argomento`] torna alla pagina di aiuto della vista aperta in Odoo; è nascosto
quando è mostrata proprio quella pagina (o la sua pagina Esempio / FAQ / Campi).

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
    :version:`<16|[\`Crea\`];>=16|[\`Nuovo\`]`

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

.. |sos| unicode:: U+1F6DF
