from odoo.tests import HttpCase, tagged


@tagged("post_install", "-at_install")
class TestWebsiteHeadCache(HttpCase):
    def test_noindex_does_not_leak_between_hosts(self):
        """Given a website with its own domain, when a website.page is visited first
        by another host and then by the website domain, then only the first answer
        has the robots noindex meta."""
        website = self.env["website"].get_current_website()
        website.domain = "https://customer.example.com"
        noindex = b'<meta name="robots" content="noindex"/>'

        with self.subTest("another host gets noindex"):
            res = self.url_open("/")
            self.assertEqual(res.status_code, 200)
            self.assertIn(noindex, res.content)

        with self.subTest("the website domain does not get the cached noindex"):
            res = self.url_open("/", headers={"Host": "customer.example.com"})
            self.assertEqual(res.status_code, 200)
            self.assertNotIn(noindex, res.content)
