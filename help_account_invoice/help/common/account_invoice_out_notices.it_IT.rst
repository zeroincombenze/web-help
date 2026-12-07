.. _notices:

Avvertenze importanti prima di iniziare
---------------------------------------

Prima di creare una fattura verificare che questi requisiti siano soddisfatti;
la sezione *Vedere anche* collega l'aiuto di ciascuno.

* Il **cliente**: la fattura riprende dal cliente i dati più importanti. Una
  fattura corretta parte da un'anagrafica corretta.
* *Codice destinatario* (oppure *E-mail PEC*) del cliente: serve per recapitare
  la fattura elettronica.
* *Partita IVA* ed eventuale *Codice fiscale* del cliente: Odoo conferma la
  fattura anche senza.
* *Conto bancario* (IBAN) del cliente, se il termine di pagamento lo prevede.
* Le **imposte** dei prodotti sono configurate: ogni riga della fattura prende
  da esse le sue imposte.
* I **conti** del piano dei conti, in particolare il conto ricavi dei prodotti
  (o della loro categoria) e il conto crediti del cliente.

.. help-if:: module = sale

   * Per fatturare un **ordine di vendita**, l'ordine è confermato e i suoi
     prodotti hanno la *Politica di fatturazione* che serve.
