# Ganesh’s software engineering portfolio

[GitHub Pages](https://gani077.github.io/My_Portfolio/) · [Repository](https://github.com/Gani077/My_Portfolio)

The redesign leads with backend and full-stack projects. It replaces the old Google Drive link, duplicated icon libraries and Google Sheets form with a local PDF, inline icons and direct contact links.

## Run and maintain

The committed index.html runs directly. For local development use Python 3.9+ from this folder. No package installation is required.

    python build.py
    python -m http.server 8000 --bind 127.0.0.1

Open http://127.0.0.1:8000/ and refresh after each change. On Windows, substitute py for python if needed. The production build is python build.py and writes index.html and sitemap.xml at the repository root. It validates required files. There is no dist directory or framework router.

- Edit content.json for projects, skills, education, certifications and contacts. Use repository names relative to the GitHub profile, absolute HTTPS demo links and local WebP paths. Project screenshots are approximately 1100 × 770. Use digits only including country code for WhatsApp.
- Edit build.py for page structure, text, inline icons and metadata. Generated index.html is overwritten. Use trusted text only. Keep assets/share.jpg current when changing the headline.
- Replace assets/Sunnam_Ganesh_SDE_Resume.pdf with the public PDF or update resume in content.json. The original PDF includes phone, location and email. Review privacy before publishing any replacement.
- assets/ contains the original portrait optimized for the web, screenshots of the three Render homepages, social image, favicon, PDF and local DM Sans fonts under OFL.txt.
- style.css controls theme variables, responsive grids, transitions and reduced motion. script.js covers navigation, theme persistence, preview dialog and copying the address. cursor/cursor.js follows the pointer with a dot and a 30px ring. Increase the 52 ms time constant for a slower trail. The loop stops when settled. Touch and reduced motion keep native behavior.
- Rebuild, refresh, test links and check both themes before committing. All public assets are relative to the project root. GitHub Pages controls domain-level robots.txt.

## Contact and deployment

The original Google Apps Script endpoint in build.py receives NAME, EMAIL and MESSAGE. The form checks for a JSON result of success before clearing the fields. Keep the linked sheet private. The WhatsApp option opens a draft instead and requires the visitor to send it.

Replace assets/ganesh.webp to update the portrait. Update the social preview separately. After running python build.py, commit the generated files and changes to a feature branch. Review and merge into main, then check the Pages workflow and verify the published URL.
