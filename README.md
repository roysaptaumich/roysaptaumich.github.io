# Saptarshi Roy’s personal website

A custom academic website for **Saptarshi Roy**, designed for GitHub Pages at:

https://roysaptaumich.github.io/

This is the intended address. The repository is being prepared privately, with GitHub Pages disabled. Uploading the files alone does not publish the website.

The simplified design follows the original Google Site: a pale warm-gray background, dark underlined links, yellow navigation accents, a centered name and quote, and a circular BAL portrait on the left beside stacked About Me, Research, Education, and Contact sections. The student recruitment paragraph sits in a translucent rounded rectangle with a soft golden sheen, subtle edge highlights, and a faint raised shadow, matching the announcements panel; the contact section lists the MBZUAI email address. The other pages use simple academic lists and the same colors. It preserves the biography, research, project portfolio, teaching, mentorship, and original external links.

## Preview

Open `index.html` in a browser. All five pages work directly from disk, with no installation or build step.

For an HTTP preview, run this command **inside this folder**, then visit http://localhost:8000:

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

## Publish on GitHub Pages

1. While signed in as **roysaptaumich**, [create a repository named roysaptaumich.github.io](https://github.com/new?name=roysaptaumich.github.io&description=Academic+website+of+Saptarshi+Roy&visibility=private). Select **Private** while preparing the site. If the repository already exists, use it. Do not initialize a new repository with a template, README, or other files.
2. On the empty repository page, choose **uploading an existing file**. Drag the **contents** of this folder into the upload area. `index.html` must be at the repository root, with `assets/` beside it. Do not upload the surrounding `personal-website` folder or the ZIP itself. Commit the files to `main`.
3. Leave **GitHub Pages disabled** during private preparation. When ready to publish, go to **Settings → Pages**. Under **Build and deployment**, select **Deploy from a branch**, then **main** and **/ (root)**. Click **Save**. Publishing from a private repository requires a supported GitHub plan; a public repository can use GitHub Pages on the free plan.
4. When GitHub finishes deploying, visit https://roysaptaumich.github.io/.

The `.nojekyll` file is included for direct static publishing. Finder may hide this dotfile; if using browser upload, press **Command–Shift–.** to show hidden files. The site also works if the empty `.nojekyll` file is omitted, because it uses ordinary HTML and asset paths.

For this root address, the GitHub repository must be named **roysaptaumich.github.io**. The local folder may still be called `personal-website`; upload its contents to the repository root. If you already created a repository named `personal-website`, rename it in **Settings → General → Repository name** before enabling Pages.

The existing course site at `https://roysaptaumich.github.io/Teaching/SDS8102_Fall2026/` stays separate. This project does not modify it.

GitHub’s official guide: https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site

## Make changes

Edit the HTML files directly in GitHub using the pencil button, then commit. GitHub Pages republishes the changes automatically.

| File | What to edit |
| --- | --- |
| `index.html` | Biography, quote, scrollable announcements, education, contact details, profile links |
| `research.html` | Publications, working preprints, thesis, research interests |
| `projects.html` | Project descriptions, figures, paper and code links |
| `people.html` | Master’s students and research engineers |
| `teaching.html` | Courses, course links, and mentorship |
| `assets/styles.css` | Colors, typography, spacing, responsive layout |
| `assets/main.js` | Publication search and topic filters |
| `assets/images/` | Portrait and original research figures |
| `assets/icons/` | Locally stored profile logos and CV icon |

### Add a publication

In `research.html`, copy an existing `<article class="paper" ...>…</article>` into the appropriate section. Update the title, URL, authors, year, venue, and `data-topics` values. Supported filter values are `generative`, `privacy`, `statistics`, and `reinforcement`; use spaces for multiple topics. The paper counts update automatically. Search and topic filters are available inside “Search and filter publications”; the full list is shown by default. Papers remain readable with JavaScript disabled.

The year labels and acceptance descriptions were retained from the original research page; a preprint year may differ from its conference year.

### Update announcements

The home-page announcements appear below the profile icons in a keyboard-accessible scrollable region. Edit the `<ul class="announcements-list">` in `index.html`; each `<li>` contains a `<time>` element and a short item with optional links. Display dates as `November, 2026` and use `datetime="2026-11"` for the machine-readable month. Add newer items at the top. Date acceptances by their notification month and awards by their award/recognition month, rather than the conference month. See the source notes below before changing dates. When printed, the complete list is shown without a scroll box.

### Announcement date sources

Month/year labels were updated on **29 November 2026**. The owner supplied November 2026 for the research grant and APSPS seminar, and October 2026 for the FSML Travel Award. The seminar took place on 25 November 2026; its display uses the same month/year precision as the other items.

| Announcement | Month | Basis |
| --- | --- | --- |
| ICLR acceptance | December, 2026 | The owner confirmed acceptance at ICLR 2027 on 17 December 2026. This is the website announcement month; the individual notification date has not been supplied. |
| NeurIPS acceptance | September, 2026 | [Official dates](https://neurips.cc/Conferences/2026/Dates): paper author notifications on 24 September. |
| STAI-X acceptance | June, 2026 | [Official conference announcements](https://statsupai.org/STAIX2026/index.html): paper/poster acceptances announced on 12 June. |
| ICML Silver Reviewer | May, 2026 | Recognition month inferred from the [ICML recognition announcement](https://www.linkedin.com/posts/sebastiano-cultrera-di-montesano-35bb8b10a_icml-2026-volunteer-and-financial-aid-activity-7460661578590461954-C3hI) (recognition completed before the 18 May aid deadline), corroborated by [HKUST's primary award record](https://researchportal.hkust.edu.hk/en/prizes/icml-2026-silver-reviewer/). This is the shared recognition month, not a verified date of the owner's individual notification. [Official program committee](https://icml.cc/Conferences/2026/ProgramCommittee#silver). |
| AISTATS acceptance | January, 2026 | [Official dates](https://virtual.aistats.org/Conferences/2026/Dates): paper decision notifications on 22 January. |
| JSM Data Challenge Expo award | August, 2025 | [Official JSM dates](https://ww2.amstat.org/meetings/jsm/2025/guidelines.cfm): 2–7 August. The [UT Austin award report](https://stat.utexas.edu/news/features/sds-postdoctoral-fellows-receive-award-joint-statistical-meetings-jsm-2025) confirms the award was received at JSM; its September publication date is not the award date. |

Unless noted otherwise above, acceptance months use each conference's published notification schedule; individual decision emails have not been inspected.

### Update your CV or portrait

The CV link beneath the portrait retains the original Dropbox URL so updates to that shared file continue to work. To change the URL, replace it in `index.html`. For a self-hosted CV, add a PDF to `assets/` and point the links to that relative path.

The displayed portrait comes from `pic_Saptarshi_Roy/BAL_4218_Original.JPG` in the owner’s local workspace. The site keeps a smaller copy at `assets/images/saptarshi-roy.jpg`, displayed in a round frame using CSS. Replace that copy to update the portrait. The Google Scholar, GitHub, LinkedIn, and CV logos below it link to the original profile destinations and include accessible labels and tooltips. The original full-resolution photos and CV working files are not included in this repository.

### If the site address changes

The navigation, images, scripts, and styles use relative paths. Update the absolute canonical and Open Graph URLs in all five HTML files, plus `robots.txt` and `sitemap.xml`, if the final site address differs from the one above.

## Checks

Run the dependency-free static checks:

```sh
python3 scripts/check_site.py
```

This checks local links and assets, anchor targets, page titles and metadata, navigation, image descriptions, publication structure, and sitemap URLs. It does not verify third-party websites or replace browser testing.

## Content provenance

Content and external link destinations were migrated from the four pages of the original Google Site on **28 November 2026**:

- https://sites.google.com/umich.edu/saptarshi-roys-home-page/home
- https://sites.google.com/umich.edu/saptarshi-roys-home-page/research
- https://sites.google.com/umich.edu/saptarshi-roys-home-page/project-portfolio
- https://sites.google.com/umich.edu/saptarshi-roys-home-page/teaching-and-mentorship

The BAL portrait and six research figures came from the owner’s supplied local files. The GitHub icon was saved locally from the original Google Site. Google Scholar and LinkedIn use locally stored SVG logos from Simple Icons 13.21.0; the CV link uses a simple document icon. Google redirect wrappers were replaced with their original destination URLs. Minor spelling, punctuation, and biography tense changes improve readability; author names, research content, course information, and links were preserved. The site uses system fonts and no third-party scripts, tracking, or build dependencies.

Announcements, grants, awards, and the updated teaching and mentorship details were reconciled against the owner’s current `CV/cv_sapta.tex` on **28 November 2026**. The CV contains additional MBZUAI and Michigan mentees beyond those listed on the original Google Site; these have been added while preserving existing profile and research links.

The project portfolio was extended on **29 November 2026** with *Low-Dimensional Adaptation of Rectified Flow* (NeurIPS 2026), placed first among the selected projects. Its summary, paper link, and code link come from the [arXiv paper](https://arxiv.org/abs/2601.15500). The portfolio image is the original “open your mind” text-to-image comparison, rendered from the owner’s local `Research/Neurips2026_Low-dim-RF/figures/flux_figures/grape_vine_N_50.pdf` and saved as `assets/images/low-dimensional-rf-open-your-mind.png`. It is also included in [Figure 4(b) of version 5](https://arxiv.org/html/2601.15500v5#S5.F4.sf2) under the paper’s [CC BY 4.0 license](https://creativecommons.org/licenses/by/4.0/). Figure credit: Saptarshi Roy, Alessandro Rinaldo, and Purnamrita Sarkar. Only PDF-to-PNG rendering was applied; the experimental images and labels are preserved. Click the portfolio image to view it at a larger size.

### Profile icon sources

- Google Scholar: https://github.com/simple-icons/simple-icons/blob/13.21.0/icons/googlescholar.svg
- LinkedIn: https://github.com/simple-icons/simple-icons/blob/13.21.0/icons/linkedin.svg
- GitHub: https://ssl.gstatic.com/atari/images/sociallinks/github_white_28dp.png
