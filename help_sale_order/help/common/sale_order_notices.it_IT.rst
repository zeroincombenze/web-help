.. _notices:

Avvisi importanti prima di iniziare
-----------------------------------

Prima di creare un preventivo assicurarsi che questi requisiti siano
soddisfatti; la sezione *Vedere anche* rimanda all'aiuto di ciascuno.

* Il **cliente**: il preventivo prende gli indirizzi, i :field:`termini di
  pagamento <payment_term_id>` e la :field:`posizione fiscale
  <fiscal_position_id>` dal cliente. Un preventivo corretto parte da un
  contatto corretto.
* I **prodotti**: ogni riga prende la descrizione, il prezzo e le imposte del
  prodotto, e si può scegliere solo un prodotto contrassegnato come vendibile. Controllare il prezzo di vendita e le imposte dei prodotti che si
  quotano.
* Le **imposte** dei prodotti sono configurate: Odoo calcola i totali da esse.
* I **termini di pagamento** che il cliente deve avere, se diversi dai
  consueti.

.. help-version:: >=16

   * Il **limite di credito** del cliente, con l'impostazione contabile *Limite
     di credito vendite*: su un preventivo la maschera mostra un avviso sopra
     l'ordine quando il cliente lo supererebbe.

.. help-version:: >=18

   Messaggi mostrati dalla maschera durante il lavoro:

   * *Warning: This quote contains archived product(s)*: un prodotto delle righe
     non si può più vendere; sostituirlo prima di inviare il preventivo.
   * *Warning: this order might be a duplicate of*: un altro preventivo o ordine
     dello stesso cliente sembra uguale; aprirlo dal messaggio per confrontarlo.

.. help-if:: module = account

   * Per **fatturare** l'ordine, i prodotti hanno la *Politica di
     fatturazione* necessaria (quantità ordinate o consegnate) e la contabilità
     è configurata: conti di ricavo dei prodotti e conto crediti del cliente.
