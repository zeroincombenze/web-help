 .. _wildcard:

Searching with the wildcard
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Sometimes a more specific or more difficult search is needed. Suppose, for
example, you are looking for the orders of the customers of *Settimo
Torinese*.

.. help-version:: >=17

   Use **Filters ‣ Add Custom Filter**, choose the field *Customer ‣ City* and
   the operator *contains*.

.. help-version:: <17

   The custom filter of the orders cannot reach the customer fields: search in
   the :version:`<12|**Sales ‣ Sales ‣ Customers**;*|**Sales ‣ Orders ‣
   Customers**` list with **Filters ‣ Add Custom Filter**, field *City* and
   operator *contains*.

* With the field *City*, the operator *contains* and the value ``Settimo``
  you also get records of other towns, e.g. *Settimo Milanese*.
* With the value ``Settimo Torinese`` the search is precise, even too precise:
  the customers whose city is written *Settimo T.se* are not found.

The solution is the ``%`` (percent) character, called wildcard, which means
*any value*. The value ``Settimo T%se`` finds both *Settimo Torinese* and
*Settimo T.se*, but not *Settimo Milanese*.
A search with *contains* ignores upper and lower case.

A more complex example is the search for towns named after saints, e.g.
*Santa Maria Capua Vetere*. This town may be written:

* Santa Maria di Capua Vetere
* Santa Maria Capua Vetere
* Santa Maria di C.V.
* Santa Maria CV
* S\. Maria di Capua Vetere
* S\. Maria di CV

Moreover many towns are named Santa Maria, e.g. *Santa Maria a Vico*, *Santa
Maria della Versa* and *Santa Maria Maggiore*, just to name a few. The trick
of a good search is to look for the parts that are surely in the name you are
looking for.

Imagine there are the following contacts:

.. list-table::
   :header-rows: 1

   * - #
     - Name
     - ZIP
     - City
     - State
   * - 1
     - Dr. Rossi Mario
     - 81055
     - Santa Maria Capua Vetere
     - Caserta
   * - 2
     - Mario De Rossi
     - 81055
     - Santa Maria di C.V.
     - Caserta
   * - 3
     - Rosso Forniture
     - 81055
     - S.Maria di Capua Vetere
     - Caserta
   * - 4
     - Rossi e Bianchi
     - 81028
     - S\. Maria a Vico
     - Caserta
   * - 5
     - Mario Bianchi
     - 27047
     - S.Maria della Versa
     - Pavia
   * - 6
     - Rossini
     - 28857
     - S\. Maria Maggiore
     - Verbano Cusio Ossola
   * - 7
     - Good Water S.p.A.
     - 81055
     - S\. Maria di Capua Vetere
     - Caserta
   * - 8
     - Alpha
     - 090010
     - Domus De Maria
     - Cagliari

The video below searches the *City* field of these contacts with a custom filter
(**Filters ‣ Add Custom Filter**, field *City*, operator *contains*). The filter is
not removed between searches: it is modified, by clicking on it in the search bar,
and confirmed with [`Confirm`].

#. ``maria``: all the eight contacts, because every city contains *Maria*; it is a
   search too wide to find the right town.
#. ``S%Maria``: still the eight contacts. Before *Maria* every city has an *S*
   (*S.*, *Santa* or the *s* of *Domus*), so nothing is excluded yet.
#. ``S%Maria%C%V``: four contacts, 1, 2, 3 and 7. The value reads: contains, in
   this order, "S", "Maria", "C" and "V". *S. Maria a Vico* (4) and *S. Maria
   Maggiore* (6) are not found because "C" and "V" are missing; *S.Maria della
   Versa* (5) is not found because, although it contains "V", "C" is missing;
   *Domus De Maria* (8) is not found because nothing follows *Maria*.

.. help-video:: /web_context_help/static/description/search_wildcard_v2.mp4
   :alt: Example of search with the wildcard in the contacts
   :width: 100%
