# UNIST Data Intelligence Lab

https://unist-dil-web.github.io/DIL-landing_page/

## Member contact details

Edit [_data/homepages.yml](_data/homepages.yml) for both Current Members and Alumni. Keep names unchanged. Use a plain email address for `email` and full URLs for `homepage`, `cv` and `github`. Empty values (`""`) stay hidden. Only enter details intended for public display.

## Editing

- Home — index.html
- Recent News — add awards and announcements at the top of [_data/news.yml](_data/news.yml). The first 10 items are shown, with remaining slots filled from Conference & Journal Papers in publications.md. Keep the newest papers first and preserve their article IDs, venue and title markup.
- Research areas — index.html (research.md redirects old bookmarks)
- People and papers — members.md and publications.md
- Projects and events — projects.html, _data/albums.yml, gallery.html and gallery/
- Local media — assets/images/lab/
- Shared styles and navigation — assets/css/lab.css, _includes/ and _config.yml

## Preview and deployment

Run `bundle install` and `bundle exec jekyll serve`, then open http://localhost:4000/DIL-landing_page/.

Select **Settings → Pages → Source → GitHub Actions** and run **Actions → Build lab site → Run workflow** for the first deployment. Subsequent pushes to main rebuild the site. The target URL is https://unist-dil-web.github.io/DIL-landing_page/.
