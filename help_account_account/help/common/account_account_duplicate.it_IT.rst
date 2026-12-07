.. _duplicate:

Come duplicare un record
------------------------

Aprire il conto da copiare e usare
:version:`<17|**Azione ‣ Duplica**;*|l'icona dell'ingranaggio ‣
**Duplica**`: Odoo salva subito la copia e la apre.

.. help-version:: 10-11

   La copia ha il codice *<codice> (copia)* e lo stesso nome: cambiare il
   :field:`codice <code>` e il :field:`nome <name>`.

.. help-version:: 12-17

   Quando il codice è un numero, la copia riceve il primo codice libero
   salendo di 10 (ad es. *101000* dà *101010*) e il nome *<nome> (copia)*;
   ogni altro codice diventa
   :version:`<16|*<codice> (copia)*;*|*<codice>.copia*`, con lo stesso nome.
   Cambiare il :field:`codice <code>` e il :field:`nome <name>`.

.. help-version:: >=18

   La copia riceve il primo codice libero dopo l'originale (ad es. *102100* dà
   *102101*) e il nome *<nome> (copia)*: cambiare il :field:`codice <code>` e
   il :field:`nome <name>`.
