# Noctis – Dark IT Theme (Odoo 19)

Dark, calm website theme for IT service providers and tech companies: one accent colour,
plenty of whitespace and subtle animations.

![Noctis theme](theme_noctis/static/description/screenshots/01-hero.png)

## Features

* Dark, sticky header with uppercase navigation and a pink accent
* Homepage: hero with dark overlay, service cards, project cards, about section
  with a milestones timeline, contact call to action with a gradient
* Dark, four-column footer
* Colour palette `o-color-1..5`: `#D93F87`, `#44318D`, `#3A86FF`, `#232323`, `#5603AD`
* Fonts: Inter Tight (headings) and Inter (body)
* Scroll reveal and hover effects, respects `prefers-reduced-motion`
* Fully responsive, no horizontal overflow on mobile

## Installation

1. Copy the `theme_noctis` folder into your Odoo addons path (or install the module from Apps).
2. Install the module **Noctis – Dark IT Theme**.
3. Go to *Website → Site → Settings* and choose **Noctis** as theme.

Applying the theme sets the colour palette and writes the demo homepage and footer into
the website. All texts are demo content and can be edited in the website builder.

The module contains Python code, so it runs on Odoo.sh and on-premise installations
(not on Odoo Online).

## Repository layout

```
theme_noctis/                 the Odoo module
  models/theme_utils.py       _theme_noctis_post_copy (palette, homepage, footer)
  data/                       demo homepage and footer (QWeb arch)
  static/src/scss/theme.scss  header/footer/buttons + .nt-* building blocks
  static/src/js/theme.js      scroll reveal and header state
  static/description/         icon, cover, screenshots, index.html (store description)
  tests/                      smoke tests
  readme/                     OCA readme fragments
```

## Development

OCA tooling config is included (`.pre-commit-config.yaml`, ruff, pylint-odoo, eslint,
prettier). Run the tests with:

```bash
odoo-bin -c odoo.conf -d testdb -u theme_noctis --test-tags /theme_noctis --stop-after-init
```

## License

LGPL-3. See [LICENSE](LICENSE).
