from odoo import fields, models
from odoo.http import request


class ProductTemplate(models.Model):
    _inherit = "product.template"

    def _get_website_packaging_uom(self):
        """Return the packaging used by default on the shop for products sold only in packagings."""
        self.ensure_one()
        if self.only_packagings and self.type != "combo":
            return self.uom_ids[:1]
        return self.env["uom.uom"]

    def _has_multiple_uoms(self):
        # Only on the shop: the backend product configurator also uses this method
        if request and getattr(request, "is_frontend", False) and self._get_website_packaging_uom():
            return self.env["res.groups"]._is_feature_enabled("uom.group_uom")
        return super()._has_multiple_uoms()

    def _get_combination_info(
        self, combination=False, product_id=False, add_qty=1.0, uom_id=False, only_template=False
    ):
        if not uom_id:
            uom_id = self._get_website_packaging_uom().id
        return super()._get_combination_info(
            combination=combination,
            product_id=product_id,
            add_qty=add_qty,
            uom_id=uom_id,
            only_template=only_template,
        )

    def _get_sales_prices(self, website):
        res = super()._get_sales_prices(website)
        date = fields.Date.context_today(self)
        for template in self.filtered(lambda t: t._get_website_packaging_uom()):
            info = template._get_additionnal_combination_info(
                product_or_template=template,
                quantity=1.0,
                uom=template._get_website_packaging_uom(),
                date=date,
                website=website,
            )
            price_vals = res[template.id]
            price_vals["price_reduce"] = info["price"]
            # Never add a strikethrough price that other modules may have removed
            if "base_price" in price_vals and info["has_discounted_price"]:
                price_vals["base_price"] = info["list_price"]
        return res
