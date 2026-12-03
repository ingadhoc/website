<<<<<<< HEAD
||||||| MERGE BASE
=======
from odoo.tests import HttpCase, tagged

BOT_UA = "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"
BROWSER_UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
INSTAGRAM_UA = (
    "Mozilla/5.0 (iPhone; CPU iPhone OS 26_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/23G71 "
    "Instagram 457.0.0.34.70 (iPhone17,3; iOS 26_6; es_LA; es; scale=3.00; 1179x2556; IABMV/1; 1120547232) Safari/604.1"
)
WHATSAPP_PREVIEW_UA = "WhatsApp/2.23.20.0 A"


@tagged("post_install", "-at_install")
class TestRecentlyViewedBot(HttpCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.product = cls.env["product.product"].create({"name": "Test Product", "type": "consu", "is_published": True})

    def _view_product(self, user_agent):
        self.make_jsonrpc_request(
            "/shop/products/recently_viewed_update",
            {"product_id": self.product.id},
            headers={"User-Agent": user_agent},
        )

    def _assert_creates_visitor(self, user_agent, created):
        visitors = self.env["website.visitor"].search_count([])
        self._view_product(user_agent)
        self.assertEqual(self.env["website.visitor"].search_count([]), visitors + (1 if created else 0), user_agent)

    def test_bot_does_not_create_visitor(self):
        self._assert_creates_visitor(BOT_UA, created=False)
        self._assert_creates_visitor(WHATSAPP_PREVIEW_UA, created=False)

    def test_browser_creates_visitor(self):
        self._assert_creates_visitor(BROWSER_UA, created=True)
        self._assert_creates_visitor(INSTAGRAM_UA, created=True)

>>>>>>> FORWARD PORTED
