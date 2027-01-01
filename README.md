# kapilvbhatt.com

A Hugo site with no theme and no dependencies. Cloudflare Pages builds `main`
with `hugo` (version 0.147.1) and serves `public`, the same settings as before.

| What | Where |
| --- | --- |
| Articles | `data/weeks/`, one file per week |
| Subjects: names, order, merges, what is hidden | `data/categories.yaml` |
| My posts, one Markdown file each | `content/posts/` |
| Homepage words | `layouts/index.html` |
| Links at the top and bottom | `hugo.toml` |
| Redirects from the old addresses | `static/_redirects` |

## Add articles

The week in the file name is only for filing. Visitors never see it, and the
order on a page has nothing to do with it. Copy a file in `data/weeks`, name it
after the Monday, and edit it:

```yaml
date: 2026-12-21
articles:
  - text: "The [problem](https://example.com/article) is you"
    category: mental-resilience
```

`hide: reason` under an article keeps it in the data but off the site, for
example `hide: listed twice`. Delete that line to bring the article back.

## Add a post

`content/posts/2026-12-21-short-name.md`:

```markdown
---
title: A short title
date: 2026-12-21
---
The whole post.
```

Each post gets its own page with its full text. The lines that point to LinkedIn on
the homepage and the My posts page show only while this folder has no posts.

## Clean up the subjects

- Rename, merge or hide: edit `data/categories.yaml`; the comments there say how.
- Move one article: change `category` in its week's file.
- Move many: `python3 tools/categories.py export articles.csv`, edit the
  category column, then `python3 tools/categories.py apply articles.csv`.
