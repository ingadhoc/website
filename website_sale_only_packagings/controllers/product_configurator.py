from odoo.addons.website_sale.controllers.product_configurator import (
    WebsiteSaleProductConfiguratorController,
)
from odoo.http import request


class WebsiteSaleOnlyPackagingsProductConfiguratorController(WebsiteSaleProductConfiguratorController):
    def _get_product_information(
        self,
        product_template,
        combination,
        currency,
        pricelist,
        so_date,
        quantity=1,
        product_uom_id=None,
        parent_combination=None,
        show_packaging=True,
        **kwargs,
    ):
        # The backend configurator routes are served by this controller too
        if not product_uom_id and getattr(request, "is_frontend", False):
            product_uom_id = product_template._get_website_packaging_uom().id or None
        return super()._get_product_information(
            product_template,
            combination,
            currency,
            pricelist,
            so_date,
            quantity=quantity,
            product_uom_id=product_uom_id,
            parent_combination=parent_combination,
            show_packaging=show_packaging,
            **kwargs,
        )
