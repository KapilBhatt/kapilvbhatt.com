# kapilvbhatt.com

A Hugo site with no theme and no dependencies. Cloudflare Pages builds `main`
with `hugo` (version 0.147.1) and serves `public`, the same settings as before.

| What | Where |
| --- | --- |
| My writing, one Markdown file each | `content/posts/` |
| Subjects: names and order | `data/categories.yaml` |
| Homepage words | `layouts/index.html` |
| Links at the top and bottom | `hugo.toml` |
| Redirects from the old addresses | `static/_redirects` |

## Add a post

`content/posts/a-short-title.md`:

```markdown
---
title: A short title
date: 2026-12-21
subject: living-well
---
The whole post.
```

The file name becomes the address. The date is never shown: it only puts newer
posts first inside a subject. The subject is an id from `data/categories.yaml`.
