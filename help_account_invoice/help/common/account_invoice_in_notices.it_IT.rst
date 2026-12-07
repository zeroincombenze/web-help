.. _notices:

Avvertenze importanti prima di iniziare
---------------------------------------

Prima di registrare una fattura fornitore verificare che questi requisiti
siano soddisfatti; la sezione *Vedere anche* collega l'aiuto di ciascuno.

* Il **fornitore** esiste come contatto, con i suoi termini di pagamento e la
  sua posizione fiscale: Odoo li propone sulla fattura.
* I **termini di pagamento** che servono esistono; senza di essi la data di
  scadenza si scrive a mano su ogni fattura.
* Le **imposte** dei prodotti e le **posizioni fiscali** sono configurate: ogni
  riga della fattura prende da esse le imposte di acquisto.
* I **conti** sono nel piano dei conti, in particolare il conto costi dei
  prodotti (o della loro categoria) e il conto debiti del fornitore.

.. help-if:: module = purchase

   * Per fatturare un **ordine di acquisto**, l'ordine è confermato e i suoi
     prodotti hanno la politica di controllo che serve.
