# Copyright 2026 Markus Badberg
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).

from odoo import api, fields, models
from odoo.tools.mail import html2plaintext

WORDS_PER_MINUTE = 200


class BlogPost(models.Model):
    _inherit = 'blog.post'

    reading_time = fields.Integer(
        string='Reading time (min.)',
        compute='_compute_reading_time',
        help='Estimated reading time in minutes (200 words per minute).',
    )

    @api.depends('content')
    def _compute_reading_time(self):
        for post in self:
            text = html2plaintext(post.content or '')
            words = len(text.split())
            post.reading_time = max(1, round(words / WORDS_PER_MINUTE)) if words else 0
