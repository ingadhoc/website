from unittest.mock import patch

from odoo import Command
from odoo.addons.l10n_ar.tests.common import TestArCommon
from odoo.addons.mail.tests.common import mail_new_test_user
from odoo.addons.website.tools import MockRequest
from odoo.addons.website_sale.models.product_template import ProductTemplate as WebsiteSaleProductTemplate
from odoo.tests import tagged


@tagged("-at_install", "post_install", "post_install_l10n")
class TestProductPriceTaxExcluded(TestArCommon):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.website = cls.env["website"].create(
            {
                "name": "AR Website",
                "company_id": cls.company_ri.id,
                "show_line_subtotals_tax_selection": "tax_included",
            }
        )
        cls.product_tmpl = cls.env["product.template"].create(
            {
                "name": "Test Product",
                "list_price": 100.0,
                "is_published": True,
                "taxes_id": [
                    Command.create(
                        {
                            "name": "IVA 21% test",
                            "type_tax_use": "sale",
                            "amount": 21,
                            "company_id": cls.company_ri.id,
                        }
                    )
                ],
            }
        )
        cls.portal_user = mail_new_test_user(
            cls.env,
            login="portal_ar_website",
            groups="base.group_portal",
            company_id=cls.company_ri.id,
            company_ids=[Command.set(cls.company_ri.ids)],
        )

    def test_portal_user_product_page_price_tax_excluded(self):
        """A portal user without read access on taxes can open the product page."""
        env = self.env(user=self.portal_user)
        self.assertFalse(env["account.tax"].has_access("read"))
        original = WebsiteSaleProductTemplate._get_additionnal_combination_info

        def without_tax_cache(template, *args, **kwargs):
            res = original(template, *args, **kwargs)
            # Do not reuse the tax values that website_sale read with sudo
            template.env.invalidate_all()
            return res

        with (
            patch.object(WebsiteSaleProductTemplate, "_get_additionnal_combination_info", without_tax_cache),
            MockRequest(env, website=self.website.with_env(env)),
        ):
            combination_info = self.product_tmpl.with_env(env)._get_combination_info()
        self.assertAlmostEqual(combination_info["price"], 121.0)
        self.assertAlmostEqual(combination_info["price_tax_excluded"], 100.0)
