# Brolgo website

Static site for brolgo.com.au, hosted on GitHub Pages. Every push to `main` deploys automatically. There is no framework and no build step: plain HTML, CSS and vanilla JavaScript.

## Setup

* Hosting: GitHub Pages from the `main` branch. `CNAME` sets the custom domain and `.nojekyll` makes Pages serve the files as they are.
* Domain and DNS: Crazy Domains, pointed at GitHub Pages.
* Contact form: Web3Forms, sending enquiries to info@brolgo.com.au. After submitting, visitors land on `thanks.html`.
* Fonts: Google Fonts (Plus Jakarta Sans and JetBrains Mono).

## Files

* Main pages: `index.html`, `services.html`, `work.html`, `about.html`, `contact.html`
* Landing pages: `custom-software-brisbane.html`, `mvp-development-brisbane.html`, `lovable-developer-australia.html`
* Insights: `insights.html` plus the `insights-*.html` articles
* Other pages: `thanks.html` and `404.html`
* Shared styles in `styles.css`, shared script in `main.js`
* SEO: `sitemap.xml` and `robots.txt`. Update `sitemap.xml` when you add a page.
