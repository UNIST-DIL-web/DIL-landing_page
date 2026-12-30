# UNIST Data Intelligence Lab

https://unist-dil-web.github.io/DIL-landing_page/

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
