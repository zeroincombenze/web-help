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

.. help-version:: 10

   [`PRO-FORMA`] **Fare una pro-forma**

   Con l'impostazione delle fatture pro-forma, su una fattura in *Bozza*:
   diventa *Pro-forma*, una bozza da inviare al cliente prima di validarla.

:version:`10|[\`Invia per Email\`];11|[\`Inviare per e-mail\`];<18|[\`Invia e stampa\`];*|[\`Invia\`]` **Inviare la fattura al cliente**

Su una fattura :version:`<13|validata;*|confermata` apre la finestra di invio:
la fattura arriva al cliente con il suo PDF, vedere *Stampe ed esportazione*.

.. help-version:: 10-11,>=18

   :version:`10|[\`Stampa\`];11|[\`Stampa fattura\`];*|[\`Stampa\`]` **Stampare la fattura**

   Su una fattura :version:`<13|validata;*|confermata` crea il PDF della
   fattura.

.. help-version:: 10

   Dopo l'invio della fattura il pulsante è [`Stampa fattura`].

.. help-version:: >=12

   [`Anteprima`] **Vedere la fattura come il cliente**

   Apre la fattura come appare nel portale del cliente.

:version:`10|[\`Nota di credito\`];<17|[\`Aggiungi nota di credito\`];*|[\`Nota di credito\`]` **Registrare una nota di credito**

Su una fattura :version:`<13|validata;*|confermata`, non su una nota di
credito: crea la nota di credito che rettifica la fattura, vedere *Come modificare una fattura*.

:version:`<12|[\`Annulla fattura\`];12|[\`Annulla\`];<15|[\`Annulla registrazione\`];*|[\`Annulla\`]` **Annullare la fattura**

La fattura diventa *Annullata* e non conta più, vedere *Come annullare o eliminare una fattura*.

[`Reimposta a bozza`] **Riportare in bozza**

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

   [`Blocca`] **Rendere inalterabile la fattura**

   Solo se il registro rende inalterabili le registrazioni con un codice hash:
   blocca la fattura *Confermata*, che non si può più reimpostare in bozza.
