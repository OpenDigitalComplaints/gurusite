# Palliyaguru Family Website

A plain HTML/CSS site with no build step. Edit the files directly and push them to GitHub.

## Pages
| File | Page |
|---|---|
| `index.html` | Home (the two heritage photos and upcoming events) |
| `history.html` | Family history (placeholder sections) |
| `directory.html` | Family directory (passcode-protected table, `docs/directory.enc.txt`) |
| `gallery.html` | Photo gallery (placeholder tiles) |

## Updating
- **Text:** open the `.html` file and look for the `<!-- EDIT -->` comments.
- **Directory (passcode-protected):** the directory is shown as a searchable table, stored encrypted in
  `docs/directory.enc.txt` and decrypted in the browser only with the passcode. To update it or change the
  passcode: download the Google Sheet as CSV, run `python3 encrypt_directory.py directory.csv "passcode"`,
  and replace `docs/directory.enc.txt` on GitHub. **Never upload the CSV or a PDF** — the repository is public.
- **Gallery:** put photos in `images/gallery/`, then in `gallery.html` replace a tile
  `<div class="tile">…</div>` with
  `<a href="images/gallery/photo1.jpg"><img src="images/gallery/photo1.jpg" alt="Description"></a>`.
  Keep photos under ~1600px wide so pages stay fast.
- **Colours/fonts:** edit the variables at the top of `css/style.css`.
- **Navigation:** the menu is repeated in every page. If you add a page, add its link to all of them.

## Publishing on GitHub Pages
1. Create a repository, e.g. `palliyaguru-family`, and upload all these files to the root.
2. Go to **Settings → Pages**, set **Source: Deploy from a branch**, choose `main` and `/ (root)`, then save.
3. After a minute the site is live at `https://<your-username>.github.io/palliyaguru-family/`.
4. Optional: add a custom domain in the same Pages settings.

Note: a public repository makes the site, the photos and the directory PDF visible to anyone with the link.
Think about what contact details go into the PDF.
