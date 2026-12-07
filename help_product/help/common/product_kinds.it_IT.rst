.. _kinds:

Tipologie di prodotti
~~~~~~~~~~~~~~~~~~~~~

I prodotti possono essere classificati per tipologie. Sono qui riportate le
più comuni, ma è possibile gestire anche tipologie più specifiche. Il
controllo giacenze, i lotti e i numeri di serie e i percorsi richiedono l'app
Magazzino, la distinta base l'app Produzione, la lista dei fornitori l'app
Acquisti.

* **Prodotti commerciali**: sono attive sia la casella :field:`acquisto
  <purchase_ok>` sia la casella :field:`vendita <sale_ok>`.

  * Si consiglia il controllo giacenze (tipologia prodotto
    :version:`<12|*Prodotto Stoccabile*;<14|*Prodotto immagazzinabile*;<=17|*Prodotto
    stoccabile*;*|*Beni* con **Traccia magazzino**`).
  * Varianti e tracciatura (:field:`lotti o numeri di serie <tracking>`) sono
    opzionali; non hanno distinta base.
  * Approvvigionamento da magazzino o su ordine (percorso
    :version:`10|*Produrre su Ordine*;11|*Produzione su ordine*;12|*Su ordine
    (MTO)*;*|*Rifornimento su ordine (MTO)*`), con il percorso
    :version:`11|*Acquistare*;13|*Acquistare*;<13|*Acquista*;*|*Acquisto*`.
  * Possono avere descrizioni diverse tra acquisto e vendita.
  * Si consiglia di inserire la lista dei :field:`fornitori <seller_ids>` con
    eventuali prezzi e codici.

.. help-if:: module = mrp

   * **Prodotti finiti** (a produzione interna): è attiva la casella
     :field:`vendita <sale_ok>`.

     * È necessario il controllo giacenze (tipologia prodotto
       :version:`<12|*Prodotto Stoccabile*;<14|*Prodotto immagazzinabile*;<=17|*Prodotto
       stoccabile*;*|*Beni* con **Traccia magazzino**`).
     * Varianti e tracciatura sono opzionali; hanno la distinta base.
     * Prodotti da magazzino o su ordine, con il percorso
       :version:`10|*Produci*;*|*Produzione*`.

   * **Componenti semilavorati**: esistono solo nelle aziende di produzione.

     * È necessario il controllo giacenze, varianti e tracciatura sono
       opzionali.
     * Hanno la distinta base e il percorso
       :version:`10|*Produci*;*|*Produzione*`, da magazzino o su ordine.

   * **Materie prime**: esistono solo nelle aziende di produzione; è attiva la
     casella :field:`acquisto <purchase_ok>`.

     * È necessario il controllo giacenze, varianti e tracciatura sono
       opzionali; non hanno distinta base.
     * Approvvigionamento da magazzino o su ordine, con il percorso
       :version:`11|*Acquistare*;13|*Acquistare*;<13|*Acquista*;*|*Acquisto*`.
     * Si consiglia di inserire la lista dei :field:`fornitori <seller_ids>`
       con eventuali prezzi e codici.

* **Consumabili**: materiali di cui non è possibile gestire il controllo
  giacenza; è attiva la casella :field:`acquisto <purchase_ok>`, la casella
  :field:`vendita <sale_ok>` è opzionale.

  * Non hanno controllo giacenze (tipologia prodotto
    :version:`<=17|*Consumabile*;*|*Beni* senza **Traccia magazzino**`), né
    tracciatura né distinta base; le varianti sono opzionali.
  * Si consiglia di inserire la lista dei :field:`fornitori <seller_ids>` con
    eventuali prezzi e codici.

* **Servizi** (tipologia prodotto *Servizio*): non transitano dal magazzino
  né sono riportati nei documenti di trasporto; sono venduti e/o acquistati.

  * Non hanno tracciatura né distinta base, e di solito nemmeno varianti.
  * Quando richiedono un numero identificativo (ad es. il numero di
    garanzia) è necessario codificarli come
    :version:`<12|*Consumabile* o *Prodotto Stoccabile*;<14|*Consumabile* o
    *Prodotto immagazzinabile*;<=17|*Consumabile* o *Prodotto
    stoccabile*;*|*Beni* con **Traccia magazzino**`, con tracciatura per
    numero di serie.

.. help-if:: module = purchase

   ⚠ **Attenzione!** Per i prodotti di acquisto sottoposti a controllo
   giacenza è necessario impostare la lista dei :field:`fornitori
   <seller_ids>`: il primo sarà il predefinito. Se non è possibile gestire la
   lista dei fornitori, inserire un fornitore generico, ad es. *\*\* fornitore
   indeterminato \*\**. Senza questo accorgimento Odoo non è in grado di
   generare le richieste di preventivo per l'approvvigionamento dei
   materiali.
