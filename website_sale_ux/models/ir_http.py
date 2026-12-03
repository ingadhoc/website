from odoo import models
from odoo.http import request

# Apps whose in-app browser carries the app name in a regular browser user agent
IN_APP_BROWSERS = ("instagram", "whatsapp", "pinterest")


class IrHttp(models.AbstractModel):
    _inherit = "ir.http"

    @classmethod
    def is_a_bot(cls):
        user_agent = request.httprequest.user_agent.string.lower()
        # Link preview fetchers of those apps do not send a browser user agent, so they keep being bots
        if user_agent.startswith("mozilla/"):
            return any(bot in user_agent for bot in cls.bots if bot not in IN_APP_BROWSERS)
        return super().is_a_bot()
