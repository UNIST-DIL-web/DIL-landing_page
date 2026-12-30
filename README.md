# UNIST Data Intelligence Lab

https://unist-dil-web.github.io/DIL-landing_page/

## Member homepages

Edit [_data/homepages.yml](_data/homepages.yml). Keep the names unchanged. Enter a full URL in the quotes after a name, or leave `""` to display the name without a link. Both Members and Alumni use this file.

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
