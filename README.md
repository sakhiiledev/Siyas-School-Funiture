# Siya’s School Furniture website

Static website for Siya’s School Furniture, a school furniture manufacturer in Pretoria West.
The site is a catalogue with bookings. Nothing is sold online: orders and bookings open WhatsApp
(081 704 2312) with a prefilled message.

## Pages

| Page | File |
|---|---|
| Home | `docs/index.html` |
| Catalogue with search, categories and order list | `docs/catalogue.html` |
| One page per product | `docs/product-ssf-*.html` |
| Book a visit and contact | `docs/book.html` |
| Privacy policy (placeholder) | `docs/privacy.html` |
| Not found | `docs/404.html` |

## Editing

All content (products, FAQs, contact details) lives in `build.py`. Edit it, then run:

```
python3 build.py
```

This rewrites the HTML in `docs/`. Styles are in `docs/assets/css/site.css` and behaviour
(menu, order list, filters, booking form) in `docs/assets/js/site.js`. No build tools or
packages are needed.

## Hosting

`docs/` is the whole website. It works on any static host:

- **GitHub Pages:** Settings, Pages, deploy from branch `main`, folder `/docs`.
- **Vercel or Netlify:** no build command, output directory `docs`.

## Before launch

- Product photos are AI generated stand-ins. Replace the files in `docs/assets/img/` with real photos (same names).
- Product codes (`SSF-...`) are placeholders. Confirm them with Siya’s.
- The logo files are cropped from the client logo. Swap in a flat or vector version when one exists, as the 3D logo is hard to read at small sizes.
- Fill in everything in `[square brackets]`: the "why we started" story, materials and sizes, lead time, custom orders, the four Instagram delivery photos, and the privacy policy.
- Set `og:image` to a full URL once the domain is known.
