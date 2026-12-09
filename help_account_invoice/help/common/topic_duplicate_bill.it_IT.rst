.. _duplicate:

Come duplicare una fattura fornitore
------------------------------------

**Scopo**: creare una nuova fattura fornitore in bozza partendo dalla copia di
una esistente.

**Passi**

#. Aprire la fattura da copiare e usare
   :version:`<17|**Azione ‣ Duplica**;*|l'icona dell'ingranaggio ‣
   **Duplica**`: Odoo salva subito la copia e la apre.
#. Controllare la copia:

   .. help-version:: <13

      La copia è una fattura in bozza con lo stesso fornitore, gli stessi
      termini di pagamento e le stesse righe; la data fattura, la scadenza, il
      numero e il riferimento sono vuoti: Odoo assegna il numero quando la
      fattura viene validata. Scrivere il riferimento fornitore della nuova
      fattura.

   .. help-version:: >=13

      La copia è una bozza con lo stesso fornitore, gli stessi termini di
      pagamento e le stesse righe, senza numero; la data fattura, la scadenza e
      i riferimenti sono vuoti: Odoo assegna il numero quando la fattura viene
      confermata. Scrivere il riferimento fornitore della nuova fattura.

   .. help-version:: >=14

      Quando la data dell'originale è in un periodo bloccato, la data contabile
      della copia viene spostata dopo la data di blocco.

#. Controllare le righe e gli importi, poi proseguire come in *Come modificare una fattura fornitore*.
