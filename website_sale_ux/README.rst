.. |company| replace:: ADHOC SA

.. |company_logo| image:: https://raw.githubusercontent.com/ingadhoc/maintainer-tools/master/resources/adhoc-logo.png
   :alt: ADHOC SA
   :target: https://www.adhoc.com.ar

.. |icon| image:: https://raw.githubusercontent.com/ingadhoc/maintainer-tools/master/resources/adhoc-icon.png

.. image:: https://img.shields.io/badge/license-AGPL--3-blue.png
   :target: https://www.gnu.org/licenses/agpl
   :alt: License: AGPL-3

===============
Website Sale UX
===============

#. This module adds the option to "Search Website Product Category for" (public_categ_ids) on Website app`s backend search bar (Website > Product).
#. Rename "All products" to "All categories" in categories left snippet on shop.
#. Adds an option to disable returning categories on shop search bar. To do so you need to go to website settings and check option "Disable Categories Search".
#. Adds a button on the filters sidebar on ecommerce to get back to the shop page unapplying all filters previously set
#. Makes the native fields description_ecommerce and website_description visible on product.template backend view
#. A toggle button is added on website Builder for 'Product page' cutomization, called "Sale description". This button shows/hides the sale_description field on frontend view.
#. Shows the expand/collapse chevron next to the shop categories that have subcategories, on the desktop sidebar and on the mobile filters panel, when the "Collapse Category Recursive" option is enabled. Natively the chevron is hidden, so nothing tells the visitor that those categories can be expanded.
#. Keeps the product description of the product page (website_description) within the site margins when it is loaded from the backend. Natively that block is full-width because the website Builder blocks bring their own container, so text or images saved from the backend form were rendered against the screen edges. Builder blocks are left as they are, including full-width sections with a background; when a description mixes both, the paragraphs, lists and other elements loaded from the backend get the margins and the Builder blocks keep their width.
#. Skips visitor creation for bots on the recently viewed products route, which crawlers that run JS call on every product page.
#. Odoo's bot detection (``ir.http.is_a_bot``) also matches the in-app browsers of Instagram, WhatsApp and Pinterest, used by real visitors, because their user agent carries the app name. This module stops treating those browsers as bots: a browser user agent (starting with ``Mozilla/``) is no longer a bot only because of the app name, while the link preview fetchers of those apps still are.
#. Caches the ``<head>`` of website pages by host too. Natively the cache key does not include the host, so a visit by another domain of the database (like the SaaS one) caches the robots ``noindex`` meta, and the page is then served with it on the website's own domain until the cache is cleared.

Installation
============

To install this module, you need to:

#. Just install this module.

Configuration
=============

To configure this module, you need to:

#. No configuration needed.

Usage
=====

To use this module, you need to:

#. Just use the module.

.. image:: https://odoo-community.org/website/image/ir.attachment/5784_f2813bd/datas
   :alt: Try me on Runbot
   :target: http://runbot.adhoc.com.ar/

Bug Tracker
===========

Bugs are tracked on `GitHub Issues
<https://github.com/ingadhoc/website/issues>`_. In case of trouble, please
check there if your issue has already been reported. If you spotted it first,
help us smashing it by providing a detailed and welcomed feedback.

Credits
=======

Images
------

* |company| |icon|

Contributors
------------

Maintainer
----------

|company_logo|

This module is maintained by the |company|.

To contribute to this module, please visit https://www.adhoc.com.ar.
