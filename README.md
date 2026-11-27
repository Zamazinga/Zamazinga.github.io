# Oleksii Andriienko — Portfolio

Static HTML/CSS portfolio for a Computer Science student at California State University, Sacramento. Expected graduation: December 2026.

## Pages and files

- `index.html` — introduction, featured work, background, contact.
- `projects/filesystem-checker.html` — engineering case study.
- `style.css` — responsive shared styles, keyboard focus states, reduced-motion and print support.
- `source/` — copies of the implementation, format header, and verification script for direct reading.
- `evidence/` — actual terminal output and the portfolio verification log.

No JavaScript, build step, external fonts, or package dependencies are required. Open `index.html` locally or serve the folder with `python3 -m http.server 8000`.

## Publishing

Publish this folder's contents at the root of the public `Zamazinga.github.io` repository. Enable GitHub Pages from the `main` branch, root folder. The intended site URL is https://zamazinga.github.io/.

The project source links assume a public repository at https://github.com/Zamazinga/filesystem-checker. Create and populate that repository before submitting the site for assessment. This package does not itself create a repository or deploy the site.

## Evidence and attribution

The case study describes the completed C implementation and clearly identifies the course-provided scaffold, format header, Makefile, and disk fixtures. The separate project repository includes the complete attribution and build instructions. Source snapshots here should be updated together with the project repository if the implementation changes.

The evidence describes the run performed on November 27, 2026: eight disk fixtures and three input/error cases passed. Valgrind results are not claimed.

Contact: zamazingawork@gmail.com
