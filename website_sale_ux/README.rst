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
#. Adds a toggle button on website Builder for 'Products list page' customization, called "Prod. Internal. Ref.". This button shows/hides the product internal reference (default_code) on frontend shop views.
#. Adds a toggle "eCommerce Desc." on the "Products Design" panel of the website Builder, which shows/hides the eCommerce description (description_ecommerce) on the product tiles of the shop, of the wishlist page and of the "Products" dynamic snippet. Natively the shop only offers the quotation description (description_sale), while the product page only shows the eCommerce one, so both can now be shown together, either of them or none. Core's own toggle is renamed from "Description" to "Quotation Desc." to tell them apart. Being an html field, the eCommerce description is clamped to 3 lines on the tile.
#. Moves the badge-style product ribbon clear of the wishlist button on the shop tiles. Natively both are placed on the same top-right corner of the tile and the button, having no ribbon z-index to compete with, paints over the label and hides it.
<<<<<<< e4543566d54c32759471cbc5a19cdbeb67fb92f0
||||||| 3a1c6a50e9fb9abde7979c61fc6dd08ed72fe4d5
#. Shows the expand/collapse chevron next to the shop categories that have subcategories, on the desktop sidebar and on the mobile filters panel, when the "Collapse Category Recursive" option is enabled. Natively the chevron is hidden, so nothing tells the visitor that those categories can be expanded.
#. Keeps the product description of the product page (website_description) within the site margins when it is loaded from the backend. Natively that block is full-width because the website Builder blocks bring their own container, so text or images saved from the backend form were rendered against the screen edges. Builder blocks are left as they are, including full-width sections with a background; when a description mixes both, the paragraphs, lists and other elements loaded from the backend get the margins and the Builder blocks keep their width.
=======
#. Shows the expand/collapse chevron next to the shop categories that have subcategories, on the desktop sidebar and on the mobile filters panel, when the "Collapse Category Recursive" option is enabled. Natively the chevron is hidden, so nothing tells the visitor that those categories can be expanded.
#. Keeps the product description of the product page (website_description) within the site margins when it is loaded from the backend. Natively that block is full-width because the website Builder blocks bring their own container, so text or images saved from the backend form were rendered against the screen edges. Builder blocks are left as they are, including full-width sections with a background; when a description mixes both, the paragraphs, lists and other elements loaded from the backend get the margins and the Builder blocks keep their width.
#. Skips visitor creation for bots on the recently viewed products route, which crawlers that run JS call on every product page.
#. Odoo's bot detection (``ir.http.is_a_bot``) also matches the in-app browsers of Instagram, WhatsApp and Pinterest, used by real visitors, because their user agent carries the app name. This module stops treating those browsers as bots: a browser user agent (starting with ``Mozilla/``) is no longer a bot only because of the app name, while the link preview fetchers of those apps still are.
>>>>>>> 818c102d304b5f086512e42f2225bedcf61d66ad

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
