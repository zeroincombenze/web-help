.. _selection_actions:

Azioni sugli ordini selezionati
-------------------------------

**Scopo**: agire su più ordini insieme. Selezionarli con le caselle di spunta
dell'elenco; ogni azione è disponibile anche sul singolo ordine, dalla sua
maschera.

.. help-version:: <14

   L'elenco non ha azioni specifiche su più ordini: solo i comandi comuni a
   tutti gli elenchi, **Esporta** ed **Elimina**.

.. help-version:: >=14

   [:Crea fatture fornitore:] **Creare le fatture fornitore**

   Selezionare gli ordini confermati da fatturare, poi
   :version:`<=16|**Azione ‣ Crea fatture fornitore**;*|**Azioni ‣ Crea fatture
   fornitore**`: Odoo crea una fattura in bozza per ogni fornitore, con le
   righe degli ordini selezionati. Senza righe da fatturare, ad es. merce non
   ancora ricevuta quando il prodotto si fattura sulla quantità ricevuta, Odoo
   mostra un errore. L'azione richiede i diritti di accesso alla fatturazione
   della contabilità.

.. help-version:: >=15

   [:Voce di spesa maturata:] **Voce di spesa maturata**

   Selezionare gli ordini, poi
   :version:`<=16|**Azione ‣ Voce di spesa maturata**;*|**Azioni ‣ Voce di
   spesa maturata**`: scegliere la data e il registro; la registrazione viene
   creata dalle quantità ricevute e non ancora fatturate.

.. help-version:: >=18

   [:Conferma RdP:] **Confermare le richieste di preventivo**

   Selezionare le richieste di preventivo, poi **Azioni ‣ Conferma RdP**:
   ognuna diventa un *Ordine di acquisto*.

   [:Unisci:] **Unire le richieste di preventivo**

   Selezionare almeno due richieste di preventivo (*RdP* o *RdP inviata*) dello
   stesso fornitore, valuta e destinazione, poi **Azioni ‣ Unisci**: vengono
   unite nella più vecchia e le altre sono eliminate.

.. help-version:: >=14

   :version:`<=16|**Azione**;*|**Azioni**` ‣ **Stampa** mostra **Richiesta di
   preventivo** e **Ordine di acquisto**: vedere *Stampe ed esportazione*.

:version:`<=16|**Azione ‣ Esporta**;*|**Azioni ‣ Esporta**` esporta gli ordini
selezionati, vedere *Stampe ed esportazione*; per eliminarli vedere *Come
annullare o eliminare un record*.
