##############################################################################
#
#    Copyright (C) 2015  ADHOC SA  (http://www.adhoc.com.ar)
#    All Rights Reserved.
#
#    This program is free software: you can redistribute it and/or modify
#    it under the terms of the GNU Affero General Public License as
#    published by the Free Software Foundation, either version 3 of the
#    License, or (at your option) any later version.
#
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#    GNU Affero General Public License for more details.
#
#    You should have received a copy of the GNU Affero General Public License
#    along with this program.  If not, see <http://www.gnu.org/licenses/>.
#
##############################################################################
{
    "name": "l10n_ar Website Sale UX",
    "category": "Website/Website",
<<<<<<< 3a1c6a50e9fb9abde7979c61fc6dd08ed72fe4d5
    "version": "19.0.1.3.0",
||||||| 8216e67ea043bb00f54cb6b295df48a635244ca4
    "version": "18.0.1.4.0",
=======
    "version": "18.0.1.5.0",
>>>>>>> 733b814a5d0cbfed78b9d87a2a15a1958b9938c4
    "author": "ADHOC SA",
    "website": "www.adhoc.com.ar",
    "license": "AGPL-3",
    "depends": [
        "website_sale",
        "l10n_ar_website_sale",
    ],
    "data": [
        "views/l10n_ar_website_sale_ux.xml",
        "views/l10n_ar_website_sale_hide_taxes.xml",
        "views/portal_address_templates.xml",
    ],
    "installable": True,
    "auto_install": ["l10n_ar_website_sale"],
}
