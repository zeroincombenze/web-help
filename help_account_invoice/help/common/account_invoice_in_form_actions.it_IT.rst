**Pulsanti**: i pulsanti in cima alla fattura; ognuno compare solo quando lo stato della
fattura lo consente.

:version:`<13|[\`Valida\`];*|[\`Conferma\`]` **Confermare la fattura**

.. help-version:: <13

   Controlla una fattura in *Bozza*, assegna il :field:`numero <number>` e
   scrive la registrazione contabile: lo stato diventa *Aperta*.

.. help-version:: >=13

   Controlla una fattura in *Bozza* e assegna il :field:`numero <name>`: lo
   stato diventa :version:`13|*Confermato*;*|*Confermata*`; [`Reimposta a
   bozza`] la rende di nuovo modificabile.

:version:`10|[\`Registra pagamenti\`];11|[\`Registrazione pagamento\`];*|[\`Registra pagamento\`]` **Pagare il fornitore**

.. help-version:: <13

   Apre la finestra di pagamento su una fattura *Aperta*: scegliere registro,
   metodo, importo e data, poi [`Valida`]; la fattura diventa *Pagata*.

.. help-version:: >=13

   Apre la finestra di pagamento: scegliere registro, metodo, importo e data,
   poi [`Crea pagamento`]. La fattura diventa *Pagata*, o *In pagamento*
   finché l'estratto conto non la riconcilia.

:version:`10|[\`Richiesta nota di credito\`];11|[\`Richiesta di nota di credito\`];12|[\`Richiedi nota di credito\`];<17|[\`Aggiungi nota di credito\`];*|[\`Nota di credito\`]` **Registrare una nota di credito del fornitore**

Su una fattura :version:`<13|validata;*|confermata`, non su una nota di
credito: crea la nota di credito che rettifica la fattura, vedere *Come
modificare una fattura fornitore*.

:version:`<12|[\`Annulla fattura\`];12|[\`Annulla\`];<15|[\`Annulla registrazione\`];*|[\`Annulla\`]` **Annullare la fattura**

La fattura diventa *Annullata* e non conta più, vedere *Come annullare o
eliminare una fattura fornitore*.

:version:`<13|[\`Imposta a bozza\`];*|[\`Reimposta a bozza\`]` **Riportare in bozza**

.. help-version:: <13

   Riporta in *Bozza* una fattura *Annullata*, per modificarla e validarla di
   nuovo.

.. help-version:: >=13

   Riporta in *Bozza* una fattura confermata o *Annullata*, per modificarla.
   Manca nei registri che rendono inalterabili le registrazioni confermate.

.. help-version:: >=15

   [`Impostare come Controllato`] **Segnare la fattura come controllata**

   .. help-version:: <18

      Compare su una fattura *Da controllare*: premerlo dopo aver rivisto la
      fattura.

   .. help-version:: >=18

      Compare su una fattura non più in bozza e non ancora controllata:
      premerlo dopo averla rivista.

.. help-version:: >=18

   [`Stampa`] **Stampare la fattura**

   Su una fattura *Confermata* crea il PDF del documento.

   [`Blocca`] **Rendere inalterabile la fattura**

   Solo se il registro rende inalterabili le registrazioni con un codice hash:
   blocca la fattura *Confermata*, che non si può più reimpostare in bozza.
