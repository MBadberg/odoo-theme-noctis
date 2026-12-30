# Copyright 2026 Markus Badberg
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).

import logging

from odoo import models
from odoo.tools import file_open

_logger = logging.getLogger(__name__)

PALETTE = {
    'o-color-1': '#D93F87',
    'o-color-2': '#44318D',
    'o-color-3': '#3A86FF',
    'o-color-4': '#232323',
    'o-color-5': '#5603AD',
}

PALETTE_URL = '/website/static/src/scss/options/colors/user_color_palette.scss'


def set_palette(env, website):
    """Apply the theme colours as website colour palette.

    Writes the palette into the customization attachment and makes sure exactly
    one active ``replace`` asset points to it. This also cleans up legacy
    customizations (e.g. from a previous Odoo version): a second ``replace``
    directive on the same target breaks the asset bundle build.
    """
    Assets = env['website.assets'].with_context(website_id=website.id).sudo()
    Asset = env['ir.asset'].with_context(website_id=website.id, active_test=False)

    # Writes the palette; creates the customization attachment if missing.
    Assets.make_scss_customization(PALETTE_URL, dict(PALETTE))
    custom_url = Assets._make_custom_asset_url(PALETTE_URL, 'web.assets_frontend')

    rows = Asset.search([
        ('target', '=', PALETTE_URL),
        ('directive', '=', 'replace'),
    ])
    keep = rows.filtered(lambda r: r.active and r.path == custom_url)[:1]
    if not keep:
        keep = rows.filtered(lambda r: r.path == custom_url)[:1]
    if not keep:
        keep = Asset.create({
            'name': 'theme_noctis: replace user_color_palette.scss',
            'bundle': Asset._get_related_bundle(PALETTE_URL, 'web.assets_frontend'),
            'directive': 'replace',
            'path': custom_url,
            'target': PALETTE_URL,
            'website_id': website.id,
        })
    elif not keep.active:
        keep.write({'active': True})

    (rows - keep).write({'active': False})
    env.registry.clear_cache('assets')


def installed_languages(env):
    """Return the installed language codes as a list of strings."""
    langs = env['res.lang'].get_installed()
    return [lang[0] if isinstance(lang, (list, tuple)) else lang for lang in langs]


def write_view_arch(env, website, view_key, arch_file):
    """Write the QWeb arch from ``arch_file`` into the website's view ``view_key``."""
    view = env['ir.ui.view'].search([
        ('key', '=', view_key),
        ('website_id', '=', website.id),
    ], limit=1)
    if not view:
        view = env['ir.ui.view'].search([
            ('key', '=', view_key),
            ('website_id', '=', False),
        ], limit=1)
    if not view:
        _logger.warning('Noctis: no view found for key %s', view_key)
        return False
    with file_open(arch_file) as fh:
        arch = fh.read()
    for code in installed_languages(env):
        view.with_context(lang=code).write({'arch_db': arch})
    _logger.info('Noctis: %s written into view %s', arch_file, view.id)
    return True


class ThemeUtils(models.AbstractModel):
    _inherit = 'theme.utils'

    def _theme_noctis_post_copy(self, mod):
        """Apply the Noctis design when the theme is loaded on a website."""
        website = self.env['website'].get_current_website()

        # 1) Colour palette (o-color-1..5)
        set_palette(self.env, website)

        # 2) Homepage and footer markup
        write_view_arch(self.env, website, 'website.homepage',
                        'theme_noctis/data/homepage_arch.xml')
        write_view_arch(self.env, website, 'website.footer_custom',
                        'theme_noctis/data/footer_arch.xml')
