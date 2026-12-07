**Pulsanti**: i pulsanti in cima alla fattura; ognuno compare solo quando lo
stato della fattura lo consente.

:version:`<13|[\`Valida\`];*|[\`Conferma\`]` **Confermare la fattura**

.. help-version:: <13

   Controlla una fattura in *Bozza*, assegna il :field:`numero <number>` e
   scrive la registrazione contabile: lo stato diventa *Aperta*.

.. help-version:: >=13

   Controlla una fattura in *Bozza* e assegna il :field:`numero <name>`: lo
   stato diventa :version:`13|*Confermato*;*|*Confermata*`; [`Reimposta a
   bozza`] la rende di nuovo modificabile.

:version:`10|[\`Registra pagamenti\`];11|[\`Registrazione pagamento\`];*|[\`Registra pagamento\`]` **Registrare un pagamento**

.. help-version:: <13

   Apre la finestra di pagamento su una fattura *Aperta*: scegliere registro,
   metodo, importo e data, poi [`Valida`]; la fattura diventa *Pagata*.

.. help-version:: >=13

   Apre la finestra di pagamento: scegliere registro, metodo, importo e data,
   poi [`Crea pagamento`]. La fattura diventa *Pagata*, o *In pagamento*
   finché l'estratto conto non la riconcilia.
