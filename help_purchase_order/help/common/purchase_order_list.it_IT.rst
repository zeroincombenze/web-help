.. help-page:: purchase_order_list
   :title: Ordini di acquisto
   :model: purchase.order
   :view-type: list
   :priority: 96

Ordini di acquisto
==================

Fare clic sul pulsante [`Pronto`] per sapere come usare questo aiuto; fare
clic sul pulsante [`FAQ`] per le domande più comuni già risolte.

.. _description:

Descrizione
-----------

L'elenco delle richieste di preventivo e degli ordini di acquisto, secondo il
menu: ciò che avete chiesto ai fornitori e ciò che avete ordinato. Fare clic su
una riga per aprire l'ordine.

.. help-include:: purchase_order_list_fields.rst

.. help-include:: purchase_order_list_search.rst

.. help-include:: purchase_order_list_actions.rst

.. help-include:: topic_new_purchase_order.rst

.. help-include:: topic_duplicate_purchase_order.rst

.. help-include:: topic_update_purchase_order.rst

.. help-include:: topic_cancel_purchase_order.rst

.. help-include:: purchase_order_report.rst

.. help-include:: purchase_order_list_see_also.rst

.. help-include:: purchase_order_list_example.rst

.. _faq:

Domande frequenti
-----------------

Fare clic sul pulsante [`Argomento`] per tornare alla pagina di aiuto specifica.

.. help-version:: <16

   .. help-question:: Perché non trovo una richiesta di preventivo tra gli ordini di acquisto?

      I menu separano i documenti: *Richieste di preventivo* elenca le RdP non
      ancora confermate, *Ordini di acquisto* gli ordini da approvare,
      confermati, bloccati o annullati.

   .. help-question:: Dove sono gli ordini annullati?

      Gli ordini annullati sono mostrati in grigio: togliere i filtri, oppure
      raggrupparli per stato con un raggruppamento personalizzato.

   .. help-question:: Chi ha creato queste richieste di preventivo?

      Molte RdP sono create automaticamente da Odoo dalle regole di
      riapprovvigionamento del magazzino o dalla rotta *Acquista*: il
      :field:`documento di origine <origin>` indica cosa le ha generate.

.. help-version:: >=16

   .. help-question:: Perché non vedo gli ordini dei colleghi?

      Togliere il filtro *I miei acquisti* o *I miei ordini* dalla barra di
      ricerca.

   .. help-question:: Dove sono gli ordini annullati?

      I filtri *RdP* e *Ordini di acquisto* li nascondono: togliere i filtri e
      raggruppare per stato, o aggiungere un filtro personalizzato sullo stato.

.. help-include:: purchase_order_configure.rst

.. _footer:

Piè di pagina
-------------

Ultimo aggiornamento il 2026-12-09 07:03 · © 2026 Zeroincombenze srls <https://www.zeroincombenze.it>
