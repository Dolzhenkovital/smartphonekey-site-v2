# SmartphoneKey website

[Open the site on GitHub Pages](https://dolzhenkovital.github.io/smartphonekey-site-v2/). Pushing updates under preview/ to main publishes the static pages automatically.

Open preview/index.html directly or serve preview/ as the web root on any static host. All 23 pages are in English and use local assets. Guides and Admin Panel links open smartphonekey.com. Contact us offers a local email draft, a booking link and a link to SmartphoneKey's online form for CRM submission and SMS preferences.

## Editing

Edit content.md and run `python build.py` with Python 3.10 or later. Keep section order and heading levels. Page templates, navigation and interactive examples live in build.py. Styles, browser behaviour and assets live under preview/. Run `python -B package.py` to rebuild, validate and save a portable HTML demo and source ZIP one level above this directory. The static pages in preview/ are the deployment files.

Under Our Teams, each heading after the introduction is a person's name. Follow it with a role, biography paragraphs and optional Markdown profile links, separated by blank lines. Keep the portrait in preview/media/ using the lowercase name with spaces replaced by hyphens, for example serhii-vynnyk.webp. Both layouts and the profile viewer use this single order. The original portraits and profile information come from SmartphoneKey's public team pages. The colour effect is applied in team.css. Profiles also expand inline with JavaScript disabled.

Keep full biographies in articles/team-{name}.html, for example articles/team-serhii-vynnyk.html. The certification and legal pages also live in articles/. Each file has title and description elements followed by a blank line and one article. The builder adds the shared page layout and versions local media URLs. Give all headings unique IDs across the site so anchors work in the single-file demo.

## Media

The home page places the white Matter logo over the reader. Its size and location are relative to the reader image. The same reader is used without this layer on the Access Control page. The mark uses the [Matter brand artwork](https://csa-iot.org/logo-and-brand-assets-library/) in [vector form](https://commons.wikimedia.org/wiki/File:Logo_of_Matter_connectivity_standard.svg).

The logo, favicon, film and film poster are from the existing SmartphoneKey site. The rendered reader is based on photos of the powered unit. Only the key changes from blue to green. Each home page business scene uses a separate 2:1 generated interior with a motion pause button. The partner illustration shows the new retail carton with turquoise print. Its QR graphic is illustrative. Manrope is included under the SIL Open Font License in preview/media/.

The product pages use experience.css and experience.js. Keep each lighting pair (residence/night and daylight/dusk) in register when replacing images. The animated plate overlay is positioned at 71.7% across and 67.5% down the 2:1 garage photo. Motion plays once per demonstration, with replay buttons and a reduced-motion alternative.

The interactive examples illustrate the supplied scenarios and do not operate real equipment or change any customer records.
