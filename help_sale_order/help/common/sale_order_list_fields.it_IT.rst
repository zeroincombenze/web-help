.. _fields:

Campi principali
----------------

**Campi principali**: le colonne dell'elenco; fare clic su una riga per aprire
l'ordine.

.. help-version:: <14

   * :field:`Numero <name>`: il numero del preventivo o dell'ordine.
   * :field:`Data <date_order>`: la data del preventivo o dell'ordine.
     :version:`11|L'elenco *Ordini* mostra invece la :field:\`data di conferma
     <confirmation_date>\`.;12|L'elenco *Ordini* mostra invece la :field:\`data di
     conferma <confirmation_date>\`.`
   * :field:`Cliente <partner_id>` e :field:`addetto vendite <user_id>`: chi
     compra e chi segue l'ordine.
   * :field:`Totale <amount_total>`, tasse incluse; la somma delle righe
     selezionate è mostrata in fondo.
   * :field:`Stato <state>` nell'elenco *Preventivi*; :field:`stato
     fatturazione <invoice_status>` nell'elenco *Ordini* (*Nulla
     da fatturare*, *Da fatturare*, *Interamente fatturato*, *Opportunità di
     incremento vendite*).

.. help-version:: >=14

   * :field:`Numero <name>`, :field:`cliente <partner_id>` e :field:`addetto
     vendite <user_id>`: il numero del preventivo o dell'ordine, chi compra e
     chi lo segue.
   * *Data creazione* nell'elenco *Preventivi*, :field:`Data ordine
     <date_order>` nell'elenco *Ordini*.
   * **Attività**: la prossima attività pianificata sull'ordine.
   * :field:`Totale <amount_total>`, tasse incluse; la somma delle righe è
     mostrata in fondo.
   * :field:`Stato <state>` nell'elenco *Preventivi*; :field:`stato
     fatturazione <invoice_status>` nell'elenco *Ordini* (*Nulla
     da fatturare*, *Da fatturare*, *Interamente fatturato*, *Opportunità di
     incremento vendite*).
   * **Azienda**, in un database multiazienda.
   * Colonne nascoste, da mostrare dal menu a destra delle intestazioni:
     :field:`data consegna <commitment_date>`, :field:`data attesa
     <expected_date>`, :field:`team di vendita <team_id>`, :field:`tag <tag_ids>`,
     :field:`importo imponibile <amount_untaxed>` e :field:`imposte <amount_tax>`.

* **Altri campi**: fare clic sul pulsante [`Campi`] per l'aiuto di tutti gli
  altri campi della vista.
