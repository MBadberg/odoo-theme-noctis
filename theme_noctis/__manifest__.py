# Copyright 2026 Markus Badberg
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).

{
    'name': 'Noctis – Dark IT Theme',
    'summary': 'Dark, clean website theme for IT service providers and tech companies',
    'description': """
Noctis – Dark IT Theme (Odoo 19)
================================

A dark, calm website theme with a single accent colour, plenty of whitespace
and subtle animations.

Features
--------
* Dark, sticky header with uppercase navigation and a pink accent
* Homepage: hero with dark overlay, service cards, project cards,
  about section with a milestones timeline, contact CTA with a gradient
* Dark, four-column footer
* Blog styling (Website Blog): post cards, article typography, dark code
  blocks, tables, reading time and a "back to the blog" link
* Colour palette (o-color-1..5): #D93F87, #44318D, #3A86FF, #232323, #5603AD
* Fonts: Inter Tight (headings) + Inter (body)
* Scroll reveal and hover effects, respects prefers-reduced-motion

Installation
------------
1. Install the module (Apps or -i theme_noctis)
2. Website -> Settings -> Theme -> "Noctis"

All texts are demo content and can be edited in the website builder.
""",
    'category': 'Theme',
    'version': '19.0.1.2.0',
    'sequence': 200,
    'author': 'Markus Badberg, Odoo Community Association (OCA)',
    'website': 'https://github.com/MBadberg/odoo-theme-noctis',
    'maintainers': ['MBadberg'],
    'development_status': 'Production/Stable',
    'license': 'LGPL-3',
    'depends': ['website', 'website_blog'],
    'data': [
        'views/blog_templates.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'theme_noctis/static/src/scss/theme.scss',
            'theme_noctis/static/src/js/theme.js',
        ],
    },
    'images': [
        'static/description/cover.png',
        'static/description/screenshots/01-hero.png',
        'static/description/screenshots/02-services.png',
        'static/description/screenshots/03-projects.png',
        'static/description/screenshots/04-about.png',
        'static/description/screenshots/05-contact.png',
        'static/description/screenshots/06-mobile.png',
        'static/description/screenshots/07-blog.png',
        'static/description/screenshots/08-blog-post.png',
    ],
    'price': 0.0,
    'support': 'info@badberg.online',
    'installable': True,
    'auto_install': False,
    'application': False,
}
