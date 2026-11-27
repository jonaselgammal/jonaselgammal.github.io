# jonaselgammal.github.io

Personal website, built with [Astro](https://astro.build) and deployed to GitHub Pages from `main` via `.github/workflows/deploy.yml`.

- `npm run dev` / `npm run build`
- Static files live in `assets/` (served through the `public/assets` symlink).
- CVs: LaTeX sources in `documents/cv/{academic,industry}/main.tex`; build with
  `python3 scripts/generate_cv.py` and `python3 scripts/generate_industry_resume.py`, which copy the PDFs into `assets/files/`.
