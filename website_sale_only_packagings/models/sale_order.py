from odoo import models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    def _cart_add(self, product_id, quantity=1.0, *, uom_id=None, **kwargs):
        template = self.env["product.product"].browse(product_id).product_tmpl_id
        packaging = template._get_website_packaging_uom()
        if packaging and uom_id not in template.uom_ids.ids:
            uom_id = packaging.id
        return super()._cart_add(product_id, quantity, uom_id=uom_id, **kwargs)
