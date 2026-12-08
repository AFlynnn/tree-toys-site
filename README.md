# Tree Toys website

Static site for treetoys.com. Direction B, "Proof first". Design pass of 8 Dec 2026: see "Look" below.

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

## Look (design pass, 8 Dec 2026)
- The home hero is a deep green studio with a soft pool of light on the floor, so the packs and the white boxes carry the colour. "Now put your name on it" is a plain grey studio, so the visitor's own logo colour is the only colour there. Amber (the logo's amber) is an accent only: the main buttons on dark and the thin tagline strip. A full amber stage was tried on 8 Dec and Alex found it visually overwhelming. The rest is a white page, the logo's black for type and the logo's green for links and small labels.
- No single brand is the hero. The home line-up shows WILD! Science packs, plain white boxes, and Roo Games packs on one floor: two brands we run, and yours in the middle.
- No tracked capital labels, no pill buttons, no numbered circles, no boxed cards around pictures. Pictures run large or edge to edge.
- Inner pages only picked up the new colours, type and buttons in this pass. Their layouts are still the December review ones.

## The logo boxes
- A visitor picks or drops a logo file and it is fitted onto the plain boxes, in the hero and again under "Now put your name on it". It happens in the browser. Nothing is uploaded or stored.
- `img/hero-blank.webp` is a 3D render of three plain boxes on a clear background. `img/hero-blank.json` holds the corner points of each front, side and top face in that image. The script in `build.py` (`LOGODROP`) maps a flat panel onto each face and blends it with the render's shading.
- The logo's main colour is read from the file and used for the side panels and colour bands. A white-on-clear logo gets a full colour face.
- To rebuild the art: `python3 _art/blank_boxes.py WIDTH HEIGHT SAMPLES` (needs Blender's `bpy` Python module), `python3 _art/pack_groups.py WS_IMG_DIR ROO_IMG_DIR` (pack cut-outs from the two brand site repos), then `python3 _art/to_site.py WIDTH HEIGHT`.
- The pack cut-outs are the brand sites' own images (Roo at 640 px). Swap in larger ones if the art department has them.

## Box builder prototype (`_lab/box-builder/`)
- A standalone sales tool, not linked from the site: pick a product, pick one of the ready OEM box designs, add a logo (or type a brand name), see the pack on a 3D box. Started 9 Dec 2026 as a rough version to show the team; the aim is a working tool for Nuremberg 2027 before it goes into the website.
- The pack fronts are the existing OEM designs from `Sales System/Campaign-Image-Board/final-images/NEW OEM Assets`. The logo goes on a plate over the "YOUR LOGO" mark. Nothing is uploaded; the send step is not connected.
- `python3 _lab/box-builder/make.py RENDER_DIR` rebuilds the two box images and their corner points.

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
