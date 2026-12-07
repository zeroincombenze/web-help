.. _wildcard:

Ricerche con il carattere jolly
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A volte è necessario effettuare ricerche più specifiche oppure con un maggior
grado di difficoltà. Si supponga, ad esempio, di cercare gli ordini dei clienti
di *Settimo Torinese*.

.. help-version:: >=17

   Usare **Filtri ‣ Aggiungi filtro personalizzato**, scegliere il campo
   *Cliente ‣ Città* e l'operatore *contiene*.

.. help-version:: <17

   Il filtro personalizzato degli ordini non raggiunge i campi del cliente:
   fare la ricerca nell'elenco :version:`<12|**Vendite ‣ Vendite ‣
   Clienti**;*|**Vendite ‣ Ordini ‣ Clienti**` con **Filtri ‣**
   :version:`10|[\`Crea filtro personalizzato\`];*|[\`Aggiungi filtro
   personalizzato\`]`, campo *Città* e operatore *contiene*.

* Con il campo *Città*, l'operatore *contiene* e il valore ``Settimo`` si
  ottengono anche i record di altre città, ad esempio *Settimo Milanese*.
* Con il valore ``Settimo Torinese`` la ricerca è precisa, anzi troppo precisa:
  i clienti in cui la città è scritta *Settimo T.se* non sono trovati.

Per risolvere si usa il carattere ``%`` (percento), chiamato carattere jolly,
che significa *qualsiasi valore*. Con il valore ``Settimo T%se`` si trovano sia
*Settimo Torinese* sia *Settimo T.se*, ma non *Settimo Milanese*.
La ricerca con *contiene* non distingue maiuscole e minuscole.

Un esempio più complesso è la ricerca di comuni con nomi di santi, ad esempio
*Santa Maria Capua Vetere*. Questo comune potrebbe essere scritto:

* Santa Maria di Capua Vetere
* Santa Maria Capua Vetere
* Santa Maria di C.V.
* Santa Maria CV
* S\. Maria di Capua Vetere
* S\. Maria di CV

Inoltre ci sono numerosi comuni con il nome Santa Maria, ad esempio *Santa
Maria a Vico*, *Santa Maria della Versa* e *Santa Maria Maggiore*, per citarne
solo alcuni. Il trucco per una buona ricerca è cercare le parti che compongono
sicuramente il nome cercato.

Si immagini che siano presenti i seguenti contatti:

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
   * - 7
     - Good Water S.p.A.
     - 81055
     - S\. Maria di Capua Vetere
     - Caserta
   * - 8
     - Alpha
     - 090010
     - Domus De Maria
     - Cagliari

Il video seguente cerca nel campo *Città* di questi contatti con un filtro
personalizzato (**Filtri ‣ Aggiungi filtro personalizzato**, campo *Città*,
operatore *contiene*). Il filtro non viene tolto tra una ricerca e l'altra: si
modifica facendo clic su di esso nella barra di ricerca e si conferma con
[`Conferma`].

#. ``maria``: tutti e otto i contatti, perché ogni città contiene *Maria*; è una
   ricerca troppo ampia per trovare il comune giusto.
#. ``S%Maria``: ancora gli otto contatti. Prima di *Maria* ogni città ha una *S*
   (*S.*, *Santa* o la *s* di *Domus*), quindi ancora nessuno è escluso.
#. ``S%Maria%C%V``: quattro contatti, 1, 2, 3 e 7. Il valore si legge: contiene,
   nell'ordine, "S", "Maria", "C" e "V". *S. Maria a Vico* (4) e *S. Maria
   Maggiore* (6) non sono trovati perché mancano "C" e "V"; *S.Maria della
   Versa* (5) non è trovato perché, pur contenendo "V", manca "C";
   *Domus De Maria* (8) non è trovato perché dopo *Maria* non c'è nulla.

.. help-video:: /web_context_help/static/description/search_wildcard_v2.mp4
   :alt: Esempio di ricerca con il carattere jolly nei contatti
   :width: 100%
