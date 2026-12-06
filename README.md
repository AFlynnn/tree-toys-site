# Tree Toys website

Static site for treetoys.com. Direction B, "Proof first".

## Pages
- `index.html` home
- `make-it-yours/` OEM and own-brand offer
- `stock-our-brands/` for distributors and retailers who want WILD! Science or Roo Games
- `quality/` audits and standards
- `about/` story, film, brands, team
- `contact/` Nuremberg stands, enquiry form, office

## Editing
- Copy and structure: `build.py`. Run `python3 build.py` to regenerate the HTML (Python 3, no packages needed).
- Look: `css/site.css`.
- Images: `img/`. After adding one, add its width and height to `img/sizes.json`.
- Fonts are hosted in `fonts/` (Bricolage Grotesque and Inter, both SIL Open Font Licence). Nothing loads from Google.
- The generated HTML is committed, so hosting only needs to copy the files.

## Checking
`python3 -m http.server 8765` in this folder, then `python3 _qa/shoot.py` (needs Playwright and Chrome). It screenshots every page at 1440 and 390 wide and reports sideways scroll, broken images and fonts.

## Before this goes live
- Test build: every page carries `noindex`, `robots.txt` blocks crawlers, and a yellow bar says forms are not connected. Remove all three at launch.
- No form sends anywhere yet. When they are connected, every form goes to sales@treetoys.com.tw (each form carries `data-to`) and must pass every field and tick box so Ops can file it in the CRM.
- `[TO CONFIRM]` tags and square-bracket notes mark figures, certificates and wording that are not confirmed. The four scale figures on the home page come from the 2020 site and need Dennis's confirmation.
- `img/factory.jpg` is the 700 px photo from the current site, restored and enlarged with an AI image model (full 3504 px version is in the Artlist folder "Tree Toys website"). The Chinese company name on the building sign must be checked against the real sign before launch. Swap in the original photo if one turns up.
- `img/lab-real.jpg` and `img/paint-line.jpg` are real photos from the current site, untouched, at reduced size.
- Placeholders in square brackets still need real answers: ISO 9001 certificate holder, scope of each audit, founding story, how production is described, team names and photos.
- The film still plays from the current treetoys.com uploads folder. Move it into this site, or keep that path alive.
- Existing treetoys.com paths that emails already link to must keep working: `/hong-kong/`, `/nuremberg/`, `/nuremberg-book/`, `/nuremberg-hall-5/`, `/nuremberg-hall-10/`, `/booking-confirmed/`, the two `/tt-preview-…/` pages, the sales pages, and everything under `/wp-content/uploads/`.

## Preview on a host without folders
`python3 _qa/preview.py OUT_DIR` writes a single-entry copy with `#page` routes, used for the claude.ai preview link.
