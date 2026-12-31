# Copyright 2026 Markus Badberg
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).

import base64

from odoo.modules.module import get_manifest
from odoo.tests import TransactionCase, tagged
from odoo.tools import file_open

from odoo.addons.theme_noctis.models.theme_utils import (
    PALETTE_URL,
    installed_languages,
    set_palette,
    write_view_arch,
)


@tagged('post_install', '-at_install')
class TestThemeNoctis(TransactionCase):
    """Smoke tests for the Noctis theme helpers and theme application."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.website = cls.env['website'].search([], order='id', limit=1)
        cls.theme = cls.env['ir.module.module'].search(
            [('name', '=', 'theme_noctis')])

    def test_website_available(self):
        self.assertTrue(self.website, 'A website record is required for the tests')

    def test_manifest(self):
        manifest = get_manifest('theme_noctis')
        self.assertIn('theme', manifest['category'].lower())
        self.assertEqual(manifest['license'], 'LGPL-3')
        self.assertIn('website', manifest['depends'])
        self.assertTrue(manifest.get('images'))
        self.assertTrue(manifest['author'].endswith('Odoo Community Association (OCA)'))

    def test_installed_languages(self):
        langs = installed_languages(self.env)
        self.assertTrue(langs)
        self.assertTrue(all(isinstance(code, str) for code in langs))

    def test_homepage_hero_is_an_image(self):
        """The hero picture is a regular <img> element, not a CSS background.

        A background image hard-coded in the stylesheet cannot be replaced in
        the website builder; the picture has to be page content instead.
        """
        with file_open('theme_noctis/data/homepage_arch.xml') as fh:
            arch = fh.read()
        self.assertIn('class="nt-hero-bg"', arch)
        self.assertIn(
            '<img src="/theme_noctis/static/src/img/hero.jpg"', arch,
            'The demo hero must be an <img> element inside the page content')
        with file_open('theme_noctis/static/src/scss/theme.scss') as fh:
            scss = fh.read()
        self.assertNotIn(
            'url("/theme_noctis/static/src/img/hero.jpg")', scss,
            'The hero image must not be hard-coded in the stylesheet')
        self.assertIn(
            'pointer-events: none', scss,
            'The decorative hero overlay must not swallow clicks on the image')

    def test_write_view_arch(self):
        view = self.env['ir.ui.view'].create({
            'name': 'Noctis test view',
            'key': 'theme_noctis.test_view',
            'type': 'qweb',
            'arch': '<t/>',
        })
        written = write_view_arch(
            self.env, self.website, 'theme_noctis.test_view',
            'theme_noctis/data/footer_arch.xml')
        self.assertTrue(written)
        self.assertIn('nt-footer', view.with_context(lang='en_US').arch_db)

    def test_write_view_arch_unknown_key(self):
        written = write_view_arch(
            self.env, self.website, 'theme_noctis.unknown_view',
            'theme_noctis/data/footer_arch.xml')
        self.assertFalse(written)

    def test_set_palette(self):
        set_palette(self.env, self.website)
        assets = self.env['ir.asset'].with_context(active_test=False).search([
            ('target', '=', PALETTE_URL),
            ('directive', '=', 'replace'),
        ])
        self.assertEqual(len(assets.filtered('active')), 1,
                         'The palette file must be replaced exactly once')
        attachments = self.env['ir.attachment'].search([
            ('url', 'like', '%user_color_palette.scss'),
            ('website_id', '=', self.website.id),
        ])
        content = '\n'.join(
            base64.b64decode(a.datas).decode('utf-8')
            for a in attachments if a.datas
        )
        self.assertIn('#D93F87', content)

    def test_post_copy_writes_homepage(self):
        self.env['theme.utils'].with_context(
            website_id=self.website.id,
        )._theme_noctis_post_copy(self.theme)
        homepage = self.env['ir.ui.view'].search([
            ('key', '=', 'website.homepage'),
            ('website_id', '=', self.website.id),
        ], limit=1)
        self.assertTrue(homepage)
        self.assertIn('nt-hero', homepage.with_context(lang='en_US').arch_db)

    def test_reading_time(self):
        blog = self.env['blog.blog'].search([], limit=1)
        post = self.env['blog.post'].create({
            'name': 'Reading time test',
            'blog_id': blog.id,
            'content': '<p>%s</p>' % ' '.join(['Wort'] * 400),
        })
        self.assertEqual(post.reading_time, 2)
        post.content = '<p>zwei Wörter</p>'
        self.assertEqual(post.reading_time, 1)
        post.content = ''
        self.assertEqual(post.reading_time, 0)
