=================================================
|icon| Help for invoices/Aiuto fatture 18.0.1.0.9
=================================================

**Context help pages for customer invoices and vendor bills**

.. |icon| image:: https://raw.githubusercontent.com/zeroincombenze/web_help/18.0/help_account_invoice/static/description/icon.png


.. contents::



Overview | Panoramica
=====================

|en| Context help pages for the invoice list and form, shown by web_context_help:
customer invoices, vendor bills and their credit notes.

The model depends on the Odoo version: before 13.0 the pages follow
``account.invoice``, from 13.0 ``account.move``, where an invoice is a journal
entry with an invoice type.

Customer invoices and vendor bills have separate help pages (customer invoices:
move types out_invoice, out_refund, out_receipt; vendor bills: in_invoice,
in_refund, in_receipt), each one with its own text, menus and FAQ. The vendor
bill pages include **Invoice from supplier order**, shown only when the
Purchase app is installed, and **How to create invoice from xml** (Odoo 18.0 with
l10n_it_edi): creating a vendor bill by loading an e-invoice.

Every page follows the standard layout of web_context_help:

* **Contents**: the sections of the page, built by the help window
* **Description**: what invoices are, their statuses and the main fields
* **How to insert a new record** (form): step-by-step guide to create, validate
  and send an invoice or a vendor bill
* **How to duplicate a record** (form, list and kanban): where the Duplicate
  command is, what the copy keeps and what it clears or renames
* **Invoicing from sale order** (customer invoice form, only when the Sales app is installed):
  invoicing policy, invoice status, regular invoices and down payments,
  several orders at once
* **Suggestions for search** (list): menus, search, filters and groupings
* **How to update a record** (form): changing an invoice, registering payments,
  credit notes
* **How to cancel or delete record** (form and list): cancelling a draft or
  posted invoice, resetting it to draft, which invoices can be deleted
* **How to set up**: the Invoicing settings, journals, payment terms and taxes
* **Report and export file**: the invoice PDF, sending, the invoice analysis
  and the export of the invoices to a file
* **Example** button: common cases, e.g. partial payments or correcting a
  posted invoice
* **FAQ** button and **Footer**

A page for the Accounting Dashboard (journal kanban) explains the cards of
the journals, their buttons and figures, the **⋮** menu, and how journals
are archived or deleted.

Pages are in English and Italian, with the menus, buttons and statuses of the
running Odoo version.


|it| Pagine di aiuto contestuale per la lista e la maschera delle fatture, mostrate
da web_context_help: fatture clienti, fatture fornitori e le loro note di
credito.

Il modello dipende dalla versione di Odoo: prima della 13.0 le pagine seguono
``account.invoice``, dalla 13.0 ``account.move``, dove una fattura è una
registrazione contabile di tipo fattura.

Le fatture clienti e le fatture fornitore hanno pagine di aiuto separate
(fatture clienti: tipi out_invoice, out_refund, out_receipt; fatture
fornitore: in_invoice, in_refund, in_receipt), ognuna con il proprio testo,
menu e domande frequenti. Le pagine delle fatture fornitore comprendono
**Fattura da ordine fornitore**, mostrata solo con l'app Acquisti installata, e **Come creare una fattura da XML** (Odoo 18.0 con
l10n_it_edi): creare una fattura fornitore caricando una fattura elettronica.

Ogni pagina segue la struttura standard di web_context_help:

* **Indice**: le sezioni della pagina, costruito dalla finestra di aiuto
* **Descrizione**: cosa sono le fatture, i loro stati e i campi principali
* **Come inserire un nuovo record** (maschera): guida passo passo per creare,
  validare e inviare una fattura o una fattura fornitore
* **Come duplicare un record** (maschera, lista e kanban): dove si trova il
  comando Duplica, cosa la copia conserva e cosa azzera o rinomina
* **Fatturazione da ordine di vendita** (maschera fattura cliente, solo con l'app Vendite
  installata): politica di fatturazione, stato fattura, fatture normali e
  anticipi, più ordini insieme
* **Suggerimenti per la ricerca** (lista): menu, ricerca, filtri e
  raggruppamenti
* **Come modificare un record** (maschera): modificare una fattura, registrare
  i pagamenti, note di credito
* **Come annullare o eliminare un record** (maschera e lista): annullare una
  fattura in bozza o confermata, riportarla in bozza, quali fatture si
  possono eliminare
* **Come configurare**: le impostazioni di Fatturazione, registri, termini di
  pagamento e imposte
* **Stampe ed esportazione**: il PDF della fattura, l'invio, l'analisi fatture
  e l'esportazione delle fatture in un file
* Pulsante **Esempio**: casi comuni, ad es. pagamenti parziali o correzione di
  una fattura registrata
* Pulsante **FAQ** e **Piè di pagina**

Una pagina per la Bacheca della contabilità (kanban dei registri) spiega le
schede dei registri, i loro pulsanti e importi, il menu **⋮**, e come si
archiviano o eliminano i registri.

Le pagine sono in inglese e in italiano, con i menu, i pulsanti e gli stati
della versione di Odoo in uso.


|thumbnail|

.. |thumbnail| image:: https://raw.githubusercontent.com/zeroincombenze/web_help/18.0/help_account_invoice/static/description/


Getting started | Primi passi
=============================

|Try Me|


Prerequisites | Prerequisiti
----------------------------

::

    cd $HOME
    # Follow statements activate deployment, installation and upgrade tools
    cd $HOME
    [[ ! -d ./tools ]] && git clone https://github.com/zeroincombenze/tools.git
    cd ./tools
    ./install_tools.sh -pUT
    source $HOME/devel/activate_tools



Installation | Installazione
----------------------------

+---------------------------------+------------------------------------------+
| |en|                            | |it|                                     |
+---------------------------------+------------------------------------------+
| These instructions are just an  | Istruzioni di esempio valide solo per    |
| example; use on Linux CentOS 7+ | distribuzioni Linux CentOS 7+,           |
| Ubuntu 14+ and Debian 8+        | Ubuntu 14+ e Debian 8+                   |
|                                 |                                          |
| Installation is built with:     | L'installazione è costruita con:         |
+---------------------------------+------------------------------------------+
| `Zeroincombenze Tools <https://zeroincombenze-tools.readthedocs.io/>`__ |
+---------------------------------+------------------------------------------+
| Suggested deployment is:        | Posizione suggerita per l'installazione: |
+---------------------------------+------------------------------------------+
| $HOME/18.0 |
+----------------------------------------------------------------------------+

::

    # Odoo repository installation; OCB repository must be installed
    deploy_odoo clone -r web_help -b 18.0 -G zero -p $HOME/18.0
    # Upgrade virtual environment
    vem amend $HOME/18.0/venv_odoo



Upgrade | Aggiornamento
-----------------------

::

    deploy_odoo update -r web_help -b 18.0 -G zero -p $HOME/18.0
    vem amend $HOME/18.0/venv_odoo
    # Adjust following statements as per your system
    sudo systemctl restart odoo



Support | Supporto
------------------

|Zeroincombenze| This module is supported by the `SHS-AV s.r.l. <https://www.zeroincombenze.it/>`__



Get involved | Ci mettiamo in gioco
===================================

Bug reports are welcome! You can use the issue tracker to report bugs,
and/or submit pull requests on `GitHub Issues
<https://github.com/zeroincombenze/web_help/issues>`_.

In case of trouble, please check there if your issue has already been reported.



Proposals for enhancement
-------------------------

|en| If you have a proposal to change this module, you may want to send an email to <cc@shs-av.com> for initial feedback.
An Enhancement Proposal may be submitted if your idea gains ground.

|it| Se hai proposte per migliorare questo modulo, puoi inviare una mail a <cc@shs-av.com> per un iniziale contatto.



ChangeLog History | Cronologia modifiche
----------------------------------------

18.0.1.0.9 (2026-11-26)
~~~~~~~~~~~~~~~~~~~~~~~

* [NEW] Customer invoice list and form: chapter *How to create sale invoices from delivery note* (DdT), from the topic file *topic_invoice_from_ddt*
* [IMP] Customer invoice list and form: same chapter *Create down payment invoice from sale order*, from the topic file *topic_down_payment_invoice*
* [IMP] Vendor bill list and form: new chapter *How to link purchase invoice to order*, split from *Invoice from supplier order*
* [IMP] Vendor bill list and form: same chapter *Invoice from supplier order*, from the topic file *topic_bill_from_purchase*
* [IMP] Customer invoice list and form: same chapter *Invoicing from sale order*, from the topic file *topic_invoice_from_sale*
* [IMP] Vendor bill list and form: same chapter *How to insert a new bill*, from the topic file *topic_new_bill*
* [IMP] Customer invoice list and form: same chapter *How to insert a new invoice*, from the topic file *topic_new_invoice*
* [IMP] Kanban pages: section about cancel / archive and delete removed
* [IMP] Accounting Dashboard rewritten: section *Main fields and buttons* with the labels of each version, *See also*, new journal from 19.0
* [IMP] Accounting Dashboard: new section *Actions on a journal card* with the entries of the card menu for each journal type, English and Italian
* [FIX] Accounting Dashboard: sections *How to insert a new record*, *How to duplicate a record* and *How to update a record* removed, sections in the standard order, Ready / FAQ paragraph before the description title
* [IMP] Customer invoice form: all the buttons of the form explained, debit note shown as an action from 17.0, English and Italian
* [IMP] Vendor bill help (form and list): status flow drawing, all the buttons of the form, purpose of the chapters, link to the product help, English and Italian
* [IMP] Customer invoice form: status flow drawing in the Statusbar section
* [IMP] Manifest website set to https://www.zeroincombenze.it/il-software-migliora-azienda
* [IMP] New standard section *How to duplicate a record*, in form, list and kanban pages, checked on Odoo 10-19
* [IMP] Customer invoice form page rebuilt on the new chapter template: purpose, new *Statusbar* section, *Main fields and buttons* (with *Other fields*) before the steps, *Common mistakes* and *See also* (links to the help of the related objects); tab names written as tabs
* [IMP] Vendor bill form page rebuilt on the same template: *Statusbar*, *Main fields and buttons* before the steps, *Common mistakes* and *See also* with links to the related help pages
* [IMP] Vendor bill list page rebuilt on the same template: purpose, *Main fields and buttons* (columns and actions) before the steps, purpose and steps in every chapter and *See also*
* [IMP] Customer invoice list page rebuilt on the same template (see the vendor bill list page)
* [IMP] Important notices before starting in the customer invoice and vendor bill form and list pages
* [IMP] Button descriptions of the invoice pages start with the button image followed by the title
* [IMP] How to create a debit note moved to the new section *Other actions* of the invoice pages
* [IMP] Sections of the invoice pages reordered to the standard layout: Other actions, See also and Example before the FAQ, How to set up after it
* [IMP] Common mistakes of the invoice form pages: date before the last invoice and date in the future
* [IMP] New chapter Down payment invoice from sale order in the customer invoice form page
* [IMP] Send the invoice to the SdI in Other actions of the customer invoice form page
* [IMP] Send the self-invoice (reverse charge) to the SdI in Other actions of the vendor bill form page
* [IMP] Important notices and How to duplicate removed from the invoice list pages
* [IMP] Buttons removed from the invoice list pages; the section is now Main fields
* [IMP] Invoice list pages reordered to the new layout: search and the new section with the actions on the selected invoices or bills before the new record
* [IMP] Ready and FAQ paragraph moved before the Description title in the invoice pages
* [IMP] Customer invoice list: actions on the selected invoices now include credit note (Reverse), send and download or print
* [IMP] Other actions section removed from the invoice list pages; the debit note is now in the actions on the selected invoices or bills
* [IMP] Customer invoice common mistakes: empty date, missing payment terms, missing fiscal position
* [IMP] Vendor bill common mistakes: empty date, missing payment terms, missing fiscal position
* [IMP] Invoice list pages: the entries of the Actions menu on the selected records are shown as actions

18.0.1.0.8 (2026-11-22)
~~~~~~~~~~~~~~~~~~~~~~~

* [IMP] Module category changed from Hidden/Tools to Tutorial, as the apps of odoo.com

18.0.1.0.7 (2026-11-20)
~~~~~~~~~~~~~~~~~~~~~~~

* [IMP] Help pages split in customer invoices (account_invoice_out_*, move types out_invoice / out_refund / out_receipt) and vendor bills (account_invoice_in_*, move types in_invoice / in_refund / in_receipt; before 13.0 the views invoice_form / invoice_supplier_form): list and form, new record, update, cancel, set up, report, examples, FAQ and e-invoice FAQ rewritten for each side
* [IMP] Vendor bills: new chapter Invoice from supplier order (only with purchase): control policy of the product, Confirm Order, Receive Products, Create Bill, Auto-Complete, partial billing, billing status of the order
* [IMP] Vendor bills: vendor reference, bill date, payment to the vendor, credit note requested to the vendor (Ask Refund / Ask for a Credit Note up to 12.0), import of e-invoices of the vendors (only with l10n_it_edi_extension)
* [IMP] Vendor bills: new chapter How to create invoice from xml (Odoo 18.0, with l10n_it_edi): Upload from the bills list or the purchase journal card, what is imported (vendor, lines, taxes, due date, bank, attachments), duplicate check, checks before Confirm, import detail level and validation message with l10n_it_edi_extension
* [FIX] Credit note button of the invoice: Add Credit Note up to 16.0, Credit Note from 17.0; customer credit notes menu of 11.0

18.0.1.0.6 (2026-11-13)
~~~~~~~~~~~~~~~~~~~~~~~

* [IMP] Invoice form and list: new section How to cancel or delete record (Cancel Journal Entries up to 12.0, Reset to Draft then Cancel from 13.0, sequence and audit trail limits on deletion); journal dashboard: new section How to archive or delete record
* [IMP] Invoice list: new sections How to insert a new record (button Create / New) and How to update a record (click on a line); journal dashboard: the same sections (cards are not created here, ⋮ ‣ Configuration)
* [IMP] Buttons written [`Label`], shown inside a frame (menu paths, tabs and titles stay bold)

18.0.1.0.5 (2026-11-08)
~~~~~~~~~~~~~~~~~~~~~~~

* [IMP] Invoice form and invoice list: 25 e-invoice FAQ (FAQ fattura elettronica) adapted from the 10.0 helpdesk FAQ to l10n_it_edi; the cases handled automatically by Odoo 18.0 are left out
* [IMP] Every help page starts with the hint to the Ready and FAQ buttons; every FAQ page starts with the hint to the Topic button
* [IMP] Invoice FAQ: negative quantity on an invoice line and negative invoice total (Odoo 10.0 does not stop it, 11.0+ refuses it, 13.0+ can switch the draft into a credit note)
* [FIX] New invoice: Odoo 10.0 does not refuse an invoice with a negative total

18.0.1.0.4 (2026-11-06)
~~~~~~~~~~~~~~~~~~~~~~~

* [IMP] Report and export file: export of several invoices in a ZIP file (Export ZIP in 17.0, Print ‣ XML FatturaPA with l10n_it_edi in 18.0) and import of a ZIP of e-invoices made outside Odoo (only with l10n_it_edi_extension)
* [IMP] Invoice list: new chapter Other actions (Altre azioni), before How to set up: confirm invoices, register a payment, create a debit note (with account_debit_note; TD05 with l10n_it_edi_ndd_account_dn)
* [IMP] Invoice form: new chapter Other actions (Altre azioni), before How to set up: confirm the invoice, register a payment (moved here from How to update a record), create a debit note

18.0.1.0.3 (2026-11-01)
~~~~~~~~~~~~~~~~~~~~~~~

* [IMP] Invoice form: new section Invoicing from sale order (Fatturazione da ordine di vendita), shown only when the sale module is installed
* [NEW] Accounting Dashboard (journal kanban) help page: cards of sales, purchase, bank, cash, credit card and miscellaneous journals, the ⋮ menu, search, set up and FAQ

18.0.1.0.2 (2026-10-31)
~~~~~~~~~~~~~~~~~~~~~~~

* [IMP] Help pages in the standard layout: sections renamed How to insert a new record, How to update a record, Suggestions for search, How to set up, Report and export file (Italian titles too); the Report section explains how to export the records to a file

18.0.1.0.1 (2026-10-25)
~~~~~~~~~~~~~~~~~~~~~~~

* [IMP] Help pages declared with :priority: 96, the priority of the module pages: the last fallback after the pages of the administrator (requires web_context_help 18.0.1.0.6)

18.0.1.0.0 (2026-10-02)
~~~~~~~~~~~~~~~~~~~~~~~

* [NEW] Help pages for invoice list and form, English and Italian, Odoo 10 to 18 (account.invoice before 13.0, account.move since 13.0, journal entries excluded)



Credits | Ringraziamenti
========================

Copyright
---------

Odoo is a trademark of `Odoo S.A. <https://www.odoo.com/>`__ (formerly OpenERP)


Authors | Autori
----------------

* `Zeroincombenze srls <https://www.zeroincombenze.it>`__



Contributors | Partecipanti
---------------------------

* `Antonio Maria Vigliotti <antoniomaria.vigliotti@gmail.com>`__



Maintainer | Manutenzione
-------------------------

* `Antonio M. Vigliotti <antoniomaria.vigliotti@gmail.com>`__



----------------

|en| **zeroincombenze®** is a trademark of `SHS-AV s.r.l. <https://www.shs-av.com/>`__
which distributes and promotes ready-to-use **Odoo** on own cloud infrastructure.
`Zeroincombenze® distribution of Odoo <https://www.zeroincombenze.it/>`__
is mainly designed to cover Italian law and markeplace.

|it| **zeroincombenze®** è un marchio registrato da `SHS-AV s.r.l. <https://www.shs-av.com/>`__
che distribuisce e promuove **Odoo** pronto all'uso sulla propria infrastuttura.
La distribuzione `Zeroincombenze® <https://www.zeroincombenze.it/>`__ è progettata per le esigenze del mercato italiano.


|
|

This module is part of web_help project.

Last Update / Ultimo aggiornamento: 2026-12-09

.. |Maturity| image:: https://img.shields.io/badge/maturity-Alfa-black.png
    :target: https://odoo-community.org/page/development-status
    :alt: 
.. |license gpl| image:: https://img.shields.io/badge/licence-LGPL--3-7379c3.svg
    :target: http://www.gnu.org/licenses/lgpl-3.0-standalone.html
    :alt: License: LGPL-3
.. |license opl| image:: https://img.shields.io/badge/licence-OPL-7379c3.svg
    :target: https://www.odoo.com/documentation/user/14.0/legal/licenses/licenses.html
    :alt: License: OPL
.. |Try Me| image:: https://www.zeroincombenze.it/wp-content/uploads/ci-ct/prd/button-try-it-18.svg
    :target: https://erp18.zeroincombenze.it
    :alt: Try Me
.. |Zeroincombenze| image:: https://avatars0.githubusercontent.com/u/6972555?s=460&v=4
   :target: https://www.zeroincombenze.it/
   :alt: Zeroincombenze
.. |en| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/flags/en_US.png
   :target: https://www.facebook.com/Zeroincombenze-Software-gestionale-online-249494305219415/
.. |it| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/flags/it_IT.png
   :target: https://www.facebook.com/Zeroincombenze-Software-gestionale-online-249494305219415/
.. |check| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/check.png
.. |no_check| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/no_check.png
.. |menu| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/menu.png
.. |right_do| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/right_do.png
.. |exclamation| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/exclamation.png
.. |warning| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/warning.png
.. |same| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/same.png
.. |late| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/late.png
.. |halt| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/halt.png
.. |info| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/awesome/info.png
.. |xml_schema| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/certificates/iso/icons/xml-schema.png
   :target: https://github.com/zeroincombenze/grymb/blob/master/certificates/iso/scope/xml-schema.md
.. |DesktopTelematico| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/certificates/ade/icons/DesktopTelematico.png
   :target: https://github.com/zeroincombenze/grymb/blob/master/certificates/ade/scope/Desktoptelematico.md
.. |FatturaPA| image:: https://raw.githubusercontent.com/zeroincombenze/grymb/master/certificates/ade/icons/fatturapa.png
   :target: https://github.com/zeroincombenze/grymb/blob/master/certificates/ade/scope/fatturapa.md
