# kapilvbhatt.com

Personal website — Hugo + Decap CMS, deployed on Cloudflare Pages.

## Setup (one-time)

### 1. Push to GitHub

Create a new repo `kapilvbhatt.com` on GitHub, then:

```bash
cd kapilvbhatt.com
git init
git add .
git commit -m "Initial site"
git remote add origin https://github.com/YOUR_USERNAME/kapilvbhatt.com.git
git branch -M main
git push -u origin main
```

### 2. Connect Cloudflare Pages

1. Go to [dash.cloudflare.com](https://dash.cloudflare.com) → **Workers & Pages** → **Create**
2. Select **Connect to Git** → pick your `kapilvbhatt.com` repo
3. Build settings:
   - **Framework preset**: Hugo
   - **Build command**: `hugo`
   - **Build output directory**: `public`
   - **Environment variable**: `HUGO_VERSION` = `0.147.1`
4. Click **Save and Deploy**

### 3. Connect your domain

1. In Cloudflare Pages project → **Custom domains** → Add `kapilvbhatt.com`
2. Since the domain is already on Cloudflare Registrar, DNS is configured automatically

### 4. Enable Decap CMS (browser editor)

1. Go to GitHub → Settings → Developer Settings → OAuth Apps → New
2. App name: `Decap CMS`
3. Homepage URL: `https://kapilvbhatt.com`
4. Callback URL: `https://api.netlify.com/auth/done`
5. Copy the Client ID and Client Secret
6. Go to [app.netlify.com](https://app.netlify.com) → create a free site (just for OAuth)
7. Site settings → Access control → OAuth → Install provider → GitHub
8. Paste your Client ID and Secret
9. Update `static/admin/config.yml`: replace `YOUR_GITHUB_USERNAME` with your GitHub username

Now visit `https://kapilvbhatt.com/admin` to manage content via browser.

## Content migration

The `migrate_articles.py` script converts your WordPress "Articles of the Week"
into individual weekly posts. Your Musings and OPM content should be manually
copied as individual .md files into `content/musings/` and `content/opm/`.

## Adding content (ongoing)

**Via browser**: Go to `kapilvbhatt.com/admin`, click the section, click "New",
write your content, and hit Publish. Done.

**Via file**: Create a new .md file in the appropriate `content/` folder,
commit and push. Cloudflare auto-deploys.

## Local development (optional)

```bash
hugo server -D
# Site available at http://localhost:1313
```
