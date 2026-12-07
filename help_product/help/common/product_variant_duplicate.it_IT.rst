.. _duplicate:

Come duplicare un record
------------------------

.. help-version:: <13

   #. Aprire la variante da copiare e usare **Azione ‣ Duplica**: Odoo crea un
      nuovo prodotto con lo stesso nome e una sola variante, lo salva subito e
      lo apre.
   #. Cambiare il :field:`nome <name>`; il codice a barre non viene copiato.

.. help-version:: >=13

   Una variante non si copia da sola: duplicandola si copia tutto il suo
   prodotto.

   #. Aprire la variante e usare :version:`<17|**Azione ‣ Duplica**;*|l'icona
      dell'ingranaggio ‣ **Duplica**`: Odoo copia il suo prodotto, che si
      chiama *<nome> (copia)*, con gli attributi, crea di nuovo le varianti e
      apre la prima.
   #. Cambiare il :field:`nome <name>`; il codice a barre e i fornitori non
      vengono copiati.

   La maschera della variante aperta dal pulsante **Varianti** di un prodotto
   non ha il comando **Duplica**: duplicare il prodotto.
