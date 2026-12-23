# Repository logo & social preview assets

Brand assets for this repository, using the same palette as the live site
(`index.html`): background `#0a0e17`, cyan `#06b6d4`, blue `#3b82f6`,
purple `#8b5cf6`, with the ⚡ motif already used as the site favicon.

| File | Size | Use |
|---|---|---|
| `logo.svg` | 512×512 | Repository / project logo, avatar-style placements |
| `social-preview.svg` | 1280×640 | Source for the GitHub social preview image |

## Apply the GitHub social preview (repository Settings, UI only)

GitHub does not accept a social preview image through the API or from a
committed file; it is uploaded in the web UI:

1. Export `social-preview.svg` to PNG at exactly 1280×640
   (GitHub's recommended size; PNG/JPG/GIF, under 1 MB).
2. Open the repository → **Settings** → **General** → **Social preview**.
3. Click **Edit** → **Upload an image…** and choose the exported PNG.

## Optional: self-hosted Open Graph image

`index.html` currently points `og:image` at an external capsule-render URL.
To self-host instead, export `social-preview.svg` to
`assets/social-preview.png` (1280×640), then update the `og:image` meta tag
to `https://marbdalftah72-spec.github.io/portfolio/assets/social-preview.png`
and set `twitter:card` to `summary_large_image`. This is documented here
only — the existing tags were left unchanged.
