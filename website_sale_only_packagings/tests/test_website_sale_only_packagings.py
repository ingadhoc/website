from contextlib import contextmanager

from odoo.addons.website_sale.tests.common import MockRequest, WebsiteSaleCommon
from odoo.fields import Command
from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestWebsiteSaleOnlyPackagings(WebsiteSaleCommon):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls._enable_uom()
        cls.box_10 = cls.env["uom.uom"].create(
            {"name": "Box x 10 kg", "relative_factor": 10, "relative_uom_id": cls.uom_kgm.id}
        )
        cls.bag_25 = cls.env["uom.uom"].create(
            {"name": "Bag x 25 kg", "relative_factor": 25, "relative_uom_id": cls.uom_kgm.id}
        )
        cls.one_packaging = cls._create_kg_template("One packaging", cls.box_10, only_packagings=True)
        cls.two_packagings = cls._create_kg_template("Two packagings", cls.box_10 | cls.bag_25, only_packagings=True)
        cls.no_option = cls._create_kg_template("No option", cls.box_10, only_packagings=False)

    @classmethod
    def _create_kg_template(cls, name, packagings, only_packagings):
        return cls.env["product.template"].create(
            {
                "name": name,
                "type": "consu",
                "uom_id": cls.uom_kgm.id,
                "uom_ids": [Command.set(packagings.ids)],
                "only_packagings": only_packagings,
                "list_price": 100.0,
                "taxes_id": [Command.clear()],
                "website_published": True,
            }
        )

    @contextmanager
    def _shop_request(self, **kwargs):
        with MockRequest(self.env, website=self.website, **kwargs) as request:
            request.is_frontend = True
            yield request

    def test_cart_always_loads_an_allowed_packaging(self):
        """With "only packagings", the shop cart never loads the product unit."""
        cases = [
            ("one packaging and no unit loads the packaging", self.one_packaging, None, self.box_10),
            ("two packagings and no unit load the first one", self.two_packagings, None, self.box_10),
            ("two packagings keep the packaging the buyer chose", self.two_packagings, self.bag_25, self.bag_25),
            (
                "a unit that is not allowed falls back to the first packaging",
                self.two_packagings,
                self.uom_kgm,
                self.box_10,
            ),
            ("a product without the option keeps selling in its unit", self.no_option, None, self.uom_kgm),
        ]
        for label, template, uom, expected_uom in cases:
            with self.subTest(label):
                cart = self._create_so(order_line=[])
                with self._shop_request(sale_order_id=cart.id):
                    # Add 2 the way the shop does, with or without a unit
                    cart._cart_add(template.product_variant_id.id, 2, uom_id=uom.id if uom else None)
                line = cart.order_line
                self.assertEqual(line.product_uom_id, expected_uom)
                self.assertEqual(line.product_uom_qty, 2)
                # The line must use an allowed unit and charge the price of that unit
                self.assertIn(line.product_uom_id, line.allowed_uom_ids)
                self.assertEqual(line.price_unit, self.uom_kgm._compute_price(100.0, expected_uom))

    def test_shop_prices_use_the_first_packaging(self):
        """The product page and /shop prices match what the cart charges."""
        cases = [
            ("a product sold only in packagings shows its first packaging price", self.two_packagings, 1000.0),
            ("a product without the option keeps the price of its unit", self.no_option, 100.0),
        ]
        for label, template, expected_price in cases:
            with self.subTest(label), self._shop_request():
                # Product page price, before the buyer picks a unit
                self.assertEqual(template._get_combination_info()["price"], expected_price)
                # Price on the /shop tile
                prices = template._get_sales_prices(self.website)
                self.assertEqual(prices[template.id]["price_reduce"], expected_price)

    def test_sales_keeps_a_single_packaging_without_selector(self):
        """Outside the shop, Sales keeps its own packaging handling."""
        # No request: the backend product configurator must not show a one-option selector
        self.assertFalse(self.one_packaging._has_multiple_uoms())
        with self._shop_request():
            # The shop does show it, so the buyer sees which packaging is bought
            self.assertTrue(self.one_packaging._has_multiple_uoms())
