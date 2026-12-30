# UNIST Data Intelligence Lab

Jekyll project site for [UNIST-DIL-web/DIL-landing_page](https://github.com/UNIST-DIL-web/DIL-landing_page). Content migrated from [Google Sites](https://sites.google.com/view/unist-dilab/home). The shared layout is adapted from the lab's Jekyll YAT template. See LICENSE.txt for theme attribution and NOTICE-MIT.txt for the original site license.

## Editing

- Home and recruitment — index.html and contact.md
- Research areas — index.html (research.md redirects old bookmarks)
- People and papers — members.md and publications.md
- Projects and events — projects.html, _data/albums.yml, gallery.html and gallery/
- Local media — assets/images/lab/
- Shared styles and navigation — assets/css/lab.css, _includes/ and _config.yml

## Preview and deployment

Run `bundle install` and `bundle exec jekyll serve`, then open http://localhost:4000/DIL-landing_page/.

Select **Settings → Pages → Source → GitHub Actions** and run **Actions → Build lab site → Run workflow** for the first deployment. Subsequent pushes to main rebuild the site. The target URL is https://unist-dil-web.github.io/DIL-landing_page/.
