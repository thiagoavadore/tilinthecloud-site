# BACKLOG / WORKLOG: tilinthecloud.com

Central coordination file for this repo. If you are an agent or a human about to do
work here, **read this first and keep it current.** Hard rules (voice, confidentiality,
deploy) live in [CLAUDE.md](./CLAUDE.md) and always win over anything below. Durable
decisions live as ADRs in [docs/decisions/](./docs/decisions/); this file holds the live
task board and indexes them.

---

## Working agreement (multi-agent)

1. **Claim before you work.** Move the task into *In progress* with your handle and the date.
   One task, one owner at a time. If a task is already *In progress* and it is not yours,
   pick another or coordinate, do not double-staff it.
2. **Record significant decisions as ADRs.** Copy `docs/decisions/template.md` to the next free
   `NNNN-title.md`, fill it in, and add it to the index in `docs/decisions/README.md`. Do not
   edit a past ADR; supersede it with a new one. (See ADR [0001](./docs/decisions/0001-record-architecture-decisions.md).)
3. **Keep edits small and section-scoped** to reduce merge conflicts. One ADR per decision means
   you rarely touch a file someone else is editing.
4. **Use stable IDs.** Tasks are `T##` here; decisions are `ADR-####` in `docs/decisions/`.
   Never renumber or reuse either.
5. **Flag user-blocked items** with `(needs: user)` and the exact input required, so anyone can
   see what is waiting on Thiago vs. what an agent can just do.
6. **Triage the inbox.** New bugs and feature requests arrive as GitHub Issues labeled `triage`
   (see [CONTRIBUTING.md](./CONTRIBUTING.md)). Before starting net-new work, convert open `triage`
   issues into `T##` tasks here (or decline with a one-line reason). Don't let reports sit in limbo.
7. **Set a priority.** Every Todo task and triaged issue is **Now**, **Next**, or **Later** (issue
   labels `priority: now` / `next` / `later`). Now = pick up next; Next = soon; Later = someday or v2.
   Keep the Todo list grouped by these. `BACKLOG.md` is the prioritized plan; Issues are the inbox.

---

## Status snapshot

- **Where we are:** **LIVE** at https://tilinthecloud.com (and https://www.tilinthecloud.com,
  which 301s to the apex). GitHub Pages serving with a valid Let's Encrypt cert
  (CN=tilinthecloud.com) on all four edge IPs; Enforce HTTPS is on.
- **Remote:** `git@github-personal:thiagoavadore/tilinthecloud-site.git` (uses the `github-personal`
  SSH alias from `~/.ssh/config`; plain `git@github.com` will not auth with the loaded key).
- **Direction:** "Three-Body System" (Clash Display + Switzer, ink ground, copper accent,
  animated three-body mark). See ADR [0003](./docs/decisions/0003-three-body-visual-direction.md).
- **Pending cutover (T44):** the branch `feat/personal-domain-front-door` moves the front door to
  https://thiagodefaria.com and makes the site speak as Thiago de Faria (ADR 0023). Until T44's
  runbook runs, production is still tilinthecloud.com.
- **Last updated:** 2026-12-18 by `claude` (T44 opened: move to thiagodefaria.com, ADR 0023). Prior: 2026-09-23 by `claude` (T42 closed: AI-governance positioning live, PR #13, ADR 0021). Prior: 2026-09-15 (T38 closed: GoatCounter click counting live, PR #12, live check pasted). Prior: 2026-09-15 (T38 rewritten to GoatCounter + per-channel calendar links after the lead-gen brainstorm; T39 parked). Prior: 2026-09-15 (T41: accessibility and frontend pass, PR #11). Prior: 2026-09-14 (T40: Delivery Lab offer page at `/delivery-lab/`, page gates script, ADR 0019, PR #10). Prior: 2026-06-09 (T23 deferred; T29 split into T38 website-GA4 + T39 Substack-GA4 with setup instructions). Prior: (T37: brand-voice single source of truth moved to the private vault, ADR 0018; T36 + PR #6: contact reframed call-first, duplicate email cut, book-a-call icon cache-proofed). Prior: (T35: copy pass + proof strip expanded to thirteen named
  engagements under "Where I've done the work", tagline softened. ADR 0017).

---

## Task board

### Done
- [x] **T01** Draft `CLAUDE.md` (positioning, voice rules, confidentiality, deploy target).
- [x] **T02** Propose 2-3 visual directions and get a pick. → Three-Body System (ADR 0003).
- [x] **T03** Install official `frontend-design` plugin and use it for the design pass (ADR 0007).
- [x] **T04** Build `index.html` (all five sections) + `assets/css/style.css` (full visual system).
- [x] **T05** Self-host fonts (Clash Display + Switzer woff2), no CDN (ADR 0004, 0005).
- [x] **T06** Three-body mark as `assets/favicon.svg` + header logo + hero motif.
- [x] **T07** Deploy scaffolding: `CNAME`, `.nojekyll`, `robots.txt`, `sitemap.xml`, `.gitignore`.
- [x] **T08** Verify: 0 em dashes, no forbidden names, all assets HTTP 200, responsive screenshots,
  reduced-motion + a11y basics.
- [x] **T09** Stand up coordination: `BACKLOG.md` + MADR ADRs in `docs/decisions/` (ADR 0001).
- [x] **T10** Set up issue-based intake: bug/feature issue forms, `CONTRIBUTING.md`, PR template,
  triage flow into the board (ADR 0011).
- [x] **T30** Refine the hero three-body mark: brighter orbit rings + three equal bodies (bone with
  copper rim) around the copper core. From #1, ADR 0012.
- [x] **T24** Commit v1 to `main` and push to `origin` (commit `664da1d`).
- [x] **T25** Configure GitHub Pages + DNS (GoDaddy): removed LinkedIn forwarding and the parked
  A record, added four apex A records to GitHub IPs, pointed `www` CNAME at `thiagoavadore.github.io`.
  MX/SPF/DKIM left untouched.
- [x] **T26** Enforce HTTPS enabled; cert active on all edges (verified HTTP 200 + valid cert).
- [x] **T20** Wire book-a-call button to the Google Calendar scheduling link (opens in new tab).
  Hero "Talk to me" intentionally scrolls to #contact (booking + email + form together); only the
  explicit "Book a call" line goes to Calendar. (ADR 0009.)
- [x] **T21** Contact form activated (FormSubmit confirmed; submissions now forward to info@). Kept
  FormSubmit, see ADR 0006.
- [x] **T28** Custom `404.html` in the Three-Body style (broken-orbit mark, one body drifted out;
  reuses the shared design system). Implementation, reuses ADR 0003, no new ADR.
- [x] **T31** Merge logo: three-body mark + Nexa Bold wordmark (`tilinthecloud`). Brand assets in
  `assets/brand/` (true orange); adopted in header + favicon recolored to site copper. ADR 0013.
- [x] **T27** Open Graph / social share image: `assets/brand/social/og-cover.png` (1200×630), wired as
  `og:image` + `twitter:image` in `index.html` + `404.html`. Part of the social-asset system, ADR 0014.
- [x] **T32** LinkedIn brand assets (one render pipeline with T27): company logo (replaces the dead
  pre-rebrand cloud logo) + company cover + Thiago's brand-framed personal avatar + personal header
  ("Three bodies. One program." + CTA). PNGs in `assets/brand/social/`, regenerable from `social/src/`.
  ADR 0014. `(needs: user)` to upload the four LinkedIn images to LinkedIn (manual, off-repo).
- [x] **T33** LinkedIn page *copy* (text companion to T32's visuals): drafts for the company page
  (tagline, overview, specialties, custom button, Dutch tagline + overview) and Thiago's personal
  profile (headline, About, top skills), synced to the brand/positioning and the voice +
  confidentiality rules. Now kept **local only** in gitignored `drafts-local/` (moved off the public
  repo, the personal draft holds pre-announcement detail). Open questions resolved and both pages
  published manually on 2026-06-09 (drafts updated to match). See ADR 0015.
- [x] **T34** Confidentiality hardening: the whole repo is served publicly by GitHub Pages, so the
  confidential names and internal drafts were purged from all git history (`git filter-repo` +
  force-push), a public-repo guardrail was added to `CLAUDE.md` + the PR template, and private content
  moved to gitignored homes (`drafts-local/`, `CLAUDE.local.md`). ADR 0015. `(needs: user)` other
  clones must re-sync (re-clone) after the history rewrite; optionally ping GitHub Support to expire
  cached refs.
- [x] **T22** `writing.tilinthecloud.com` (Substack "The Recovering CTO") is **live**: registrar CNAME +
  SSL + Substack's domain bind all verified 2026-06-09 (serves the publication, HTTP 200, no 302 to
  substack.com). The site's "Read the writing" links resolve end-to-end. Publication fully configured
  (theme, logo, bio, About, pinned welcome post, welcome email, homepage loop back to the site).
  Substack copy kept local in gitignored `drafts-local/substack-profile-copy.md`. See ADR 0016.
- [x] **T35** Copy pass on `index.html`: ran the humanizer + voice rules over the live copy (softened
  the unbacked "with a number on the outcome" tagline to "on the hook for the outcome", removed one
  "X, not Y" negation + a duplicate "deck", de-duped the contact "out of step" lines). Expanded the
  proof strip from four names to thirteen named past engagements (employment + consulting + advisory),
  recognizable-brand-first, under the honest umbrella "Where I've done the work"; dropped "as a CTO" as
  a row item. Updated `CLAUDE.md` (allowed-proof rule + landing-copy spec) to match. See ADR 0017.
- [x] **T36** Contact section hierarchy: the three get-in-touch surfaces (form, call link, email) were
  styled so only the form's Send read as a button, and email appeared twice (left-column line + the
  note under Send). Reframed as call-first: promoted "Book a 30-minute call" to the copper **primary**
  button (booking ends in a scheduled meeting; the calendar flow already collects the same name/email/
  context as the form, so it's a better-outcome path, not a faster form), demoted the form's Send to
  ghost, and removed the duplicate email line (email kept only as the quiet note under Send). Touches
  `index.html` + `assets/css/style.css` only. No ADR (styling/copy refinement, no positioning/DNS change).
  Follow-up (PR #6): the icon's size lived only in CSS, so browsers on a stale cached `style.css`
  rendered the SVG at its ~300x150 default and inflated the button into a copper blob. Fixed by sizing
  the icon via HTML attributes (`width`/`height` + `stroke="currentColor"`) so it survives a stale
  stylesheet. Rule of thumb for this no-build Pages site: give inline icon SVGs explicit dimensions in
  the markup, not CSS-only (HTML and CSS cache independently).
- [x] **T37** Brand-voice single source of truth: voice/tone/audience/confidentiality were split between
  this public `CLAUDE.md`, the gitignored `CLAUDE.local.md` (confidential names), and several scattered
  vault docs, with no canonical home and a vault memory pointing the wrong way. Made the private Obsidian
  vault canonical: created `TilinTheCloud/VOICE.md` (single source) + `TilinTheCloud/CLAUDE.md` that
  imports it; moved the two confidential names out of this repo into `VOICE.md`; the site's gitignored
  `CLAUDE.local.md` now `@import`s `VOICE.md` for local enforcement (names never stored here). This public
  `CLAUDE.md` keeps only a short mirror of the hard rules + a pointer. Flipped the vault memory to name
  `VOICE.md` as canonical. See **ADR 0018**. PR carries `CLAUDE.md` + ADR 0018 + this entry only (vault
  files + `CLAUDE.local.md` are outside the public repo). Optional follow-up: de-dupe the 3 remaining
  scattered vault voice docs so they defer to `VOICE.md`.

- [x] **T40** Three-Body Delivery Lab published as a standalone offer page at `/delivery-lab/` (v1.1).
  New page shares `style.css` (additive `.lab-` rules only); home gets a nav link + one teaser band; header,
  footer and the inline motion script are identical across `index.html`, `404.html` and the Lab page (links
  made root-relative). Per-page OG card `og-delivery-lab.png` from `social/src/og-delivery-lab.html` via
  `render.sh`. Sitemap lists the URL. No pricing, no prospect names, no outcome claims (ADR 0008).
  `scripts/check_pages.py` now gates every page (forbidden strings, chrome equality, metadata, assets):
  `130 PASS, 0 FAIL, 1 WARN` (home meta description is 194 chars, pre-existing). Local serve proves
  `/delivery-lab/` 200 and `/delivery-lab` 301 to the trailing slash, matching live GitHub Pages behaviour.
  Screenshots at 1280x800 and a true 390px viewport: fold shows headline + CTA, no horizontal scroll.
  ADR 0019. PR #10. Debt: shared chrome is hand-copied in three files (held equal by the gate; partials at
  v2). Live check 2026-09-15 after merge: `/delivery-lab/` 200, `/delivery-lab` 301 to the trailing slash, OG image 200 (Pages build 07:48:58Z).

- [x] **T41** Accessibility and frontend pass on the Lab page and shared chrome, from a specialist review
  (1 blocker, 5 should-fix, 8 nice-to-have). Fixed: content was invisible without JS (`.reveal`/`.inview`
  hid everything until the script ran) so the hide now applies only under `html.js`, set by a one-liner in
  `<head>`, plus an IntersectionObserver guard; `--bone-faint` raised to `#8A919A` (5.9:1 on ink, was 3.2:1)
  and a new `--line-control` `#5C6879` for ghost buttons, nav pill and form fields (3.3:1, was 1.3:1);
  `:focus-visible` no longer squares the pill buttons; the inline mailto link is underlined via
  `.form-note a` instead of colour only; reduced-motion also stops the arrow slide; the h1 slides without a
  fade so it counts as LCP at first paint; Switzer 600 preloaded; `theme-color` meta; `sr-only` hint on the
  two new-tab calendar links; FAQ marker glyphs get empty alt text; skip link on the home page goes to
  `#main`; the "Delivery Lab" link stays visible in the phone header down to 360px; nav and footer links get
  more tap height. Left as is (noted): `.dot` inline styles and `role="list"` on the three-cell grid mirror
  the home page; no `apple-touch-icon` PNG yet. Gate: `132 PASS, 0 FAIL, 1 WARN`; no-JS render and 320/390
  phone frames verified by screenshot. Chrome and CSS only, no copy change, no ADR.

- [x] **T38** Cookieless click counting by source with GoatCounter + per-channel calendar links (ADR 0020, PR #12,
  merged 2026-09-15 as `9d264a6`). Gates: `check_pages.py` all green, `check_clicks.py` 22 PASS. Live check
  2026-09-15: `/?utm_source=linkedin` swapped the booking href to the linkedin schedule, both clicks POSTed
  `/count` with HTTP 200, and the GoatCounter dashboard listed `click-book-linkedin` and `click-email-linkedin`
  (2 visits, Netherlands). T39 stays parked.

- [x] **T42** Lead positioning moved to AI governance in practice (vault Decision #27, ADR 0021, PR #13,
  merged 2026-09-23 as `d42b55a`). Home and Lab copy, share cards re-rendered, `CLAUDE.md` mirror synced.
  Gates: `check_pages.py` all green. Live check 2026-09-23: home serves the new title and hero, Lab subtitle
  reads "One real flow, governed and evidenced.", both OG images 200 with the committed byte sizes.
  LinkedIn and Substack covers still say "one program" (uploaded by hand, noted in the vault).
  Post Inspector kept the old images (LinkedIn caches by URL), so PR #14 (`060d82c`) adds `?v=2` to the
  share-image URLs; live check: all three pages serve `?v=2`, both images 200.
- [x] **T43** Substack renamed "Proof in the Pipeline" (byline Thiago de Faria): writing card, CLAUDE.md mirror, Substack cover re-rendered. ADR 0022.
### In progress
| ID | Task | Owner | Since |
|----|------|-------|-------|
| T44 | Move the front door to thiagodefaria.com; site speaks as Thiago de Faria (ADR 0023) | claude | 2026-12-18 |

**T44 cutover runbook.** The branch is ready and its gates are green; the steps below run in order.
`scripts/check_cutover.sh` prints PASS/FAIL for every observation named here and changes nothing.

1. `(needs: user, GitHub + GoDaddy)` Verify both domains for GitHub Pages, so nobody else can claim
   one while no repo holds it: github.com → Settings → Pages → Add a domain, for `thiagodefaria.com`
   and for `tilinthecloud.com`, then add the `TXT` record GitHub shows for each at GoDaddy.
2. `(needs: user, GoDaddy)` DNS for **thiagodefaria.com** only. Remove the forwarding or parked
   records, then add four `A` records for `@` → `185.199.108.153`, `185.199.109.153`,
   `185.199.110.153`, `185.199.111.153`, and one `CNAME` for `www` → `thiagoavadore.github.io`.
   In the `tilinthecloud.com` zone add nothing but the `TXT` record from step 1.
   Observe: `scripts/check_cutover.sh dns` is green.
3. Publish the redirect repo ahead of the switch, without a custom domain yet:
   `gh repo create thiagoavadore/tilinthecloud-redirect --public --source ~/dev/tilinthecloud-redirect --push`,
   then `gh api -X POST repos/thiagoavadore/tilinthecloud-redirect/pages -f 'source[branch]=main' -f 'source[path]=/'`.
   Observe: `gh api repos/thiagoavadore/tilinthecloud-redirect/pages --jq .status` prints `built`.
4. Switch, both halves back to back. The old domain is dark between them, and its https shows a
   certificate error until GitHub has issued the new certificate (minutes).
   - Merge the branch to `main`, then
     `gh api -X PUT repos/thiagoavadore/tilinthecloud-site/pages -f cname=thiagodefaria.com`.
   - In `~/dev/tilinthecloud-redirect`: `printf 'tilinthecloud.com\n' > CNAME`, commit, push, then
     `gh api -X PUT repos/thiagoavadore/tilinthecloud-redirect/pages -f cname=tilinthecloud.com`.
5. Observe for each repo: `gh api repos/thiagoavadore/<repo>/pages --jq '.cname, .https_certificate.state'`
   prints the domain and, after some minutes, `approved`. Then turn on Enforce HTTPS on both:
   `gh api -X PUT repos/thiagoavadore/<repo>/pages -F https_enforced=true`.
6. Observe: `scripts/check_cutover.sh` is green (new site, `www`, https, old-domain forwards, mail
   and `writing` records unchanged). Paste the output into the PR.
7. `(needs: user)` Send one message through the contact form on thiagodefaria.com. If FormSubmit
   mails an activation link to the site mailbox, click it (ADR 0006).
8. `(needs: user)` Point the outside links at the new domain: LinkedIn personal profile (website
   link, and the header image `assets/brand/social/linkedin-personal-header.png`), LinkedIn company
   page, Substack About and publication links, email signature, GitHub profile. Share one URL through
   LinkedIn Post Inspector to refresh the card.
9. Close T44: move it to Done with the PR number and the pasted live check.

Rollback at step 4: clear the redirect repo's custom domain if it already holds the old one
(`gh api -X PUT repos/thiagoavadore/tilinthecloud-redirect/pages -F cname=null`), then
`gh api -X PUT repos/thiagoavadore/tilinthecloud-site/pages -f cname=tilinthecloud.com`
and revert the merge; the old domain's DNS never changed.

### Todo / backlog

Grouped by priority (working-agreement rule 7). Triaged issues carry the matching `priority: *` label.

**Now**
- (nothing queued)

**Next**
- (nothing queued)

**Later**
- [ ] **T39** Google Analytics (GA4) on the **Substack** ("Proof in the Pipeline",
  `writing.tilinthecloud.com`). Splits the newsletter half out of the old T29. No code, Substack
  injects the tag natively. `(needs: user, Substack admin)`
  - **Set up (user):** Substack **Dashboard → Settings → Analytics** (the "Advertising analytics"
    area) → paste the GA4 **Measurement ID** (`G-XXXXXXXXXX`) into "Google Analytics Measurement ID"
    → Save. Substack handles GA4 natively and reports page views, sign-ups, and paid subscriptions
    (allow ~24h to populate).
  - **Property choice:** add a **separate Web data stream** for `writing.tilinthecloud.com` under the
    **same GA4 property** as the site (recommended: one property, two streams, so site + newsletter
    roll up but can be filtered apart).
  - **Note:** Substack's own analytics (opens, subscriber growth) stay the primary metric; GA adds web
    pageview data and a unified view with the site. Same EU/GDPR consideration as T38 applies to the
    public reading experience; Substack controls its own cookie/consent handling, verify what it
    surfaces.
  - **Verify:** GA4 Realtime shows a visit to a `writing.tilinthecloud.com` post.
  - **Parked 2026-09-15:** Substack's own stats cover the top of the funnel; revisit only if a unified view
    is ever needed.
- [ ] **T23** Add real proof-strip numbers (ADR 0008). `(needs: user)` publishable figures.
  **(Deferred 2026-06-09, not planned; revisit only if a concrete need comes up.)**

---

## Open questions (waiting on Thiago)

- Which outcome numbers are OK to publish, within the confidentiality rule (the nameable
  engagements are now the thirteen in the proof strip, ADR 0017; the two confidential former
  employers stay off-limits)? (T23)

---

## Decisions

Durable decisions are ADRs in [docs/decisions/](./docs/decisions/). Current index:

| ADR | Title | Status |
|-----|-------|--------|
| [0001](./docs/decisions/0001-record-architecture-decisions.md) | Record architecture decisions in MADR format | Accepted |
| [0002](./docs/decisions/0002-plain-html-css-no-framework.md) | Plain HTML + CSS, no framework | Accepted |
| [0003](./docs/decisions/0003-three-body-visual-direction.md) | "Three-Body System" visual direction | Accepted |
| [0004](./docs/decisions/0004-self-host-fonts.md) | Self-host fonts, no CDN | Accepted |
| [0005](./docs/decisions/0005-typography-clash-display-switzer.md) | Typography: Clash Display + Switzer | Accepted |
| [0006](./docs/decisions/0006-contact-form-formsubmit.md) | Contact form via FormSubmit, no backend | Accepted |
| [0007](./docs/decisions/0007-use-frontend-design-plugin.md) | Use the official frontend-design plugin | Accepted |
| [0008](./docs/decisions/0008-no-invented-outcome-metrics.md) | No invented outcome metrics on the proof strip | Accepted |
| [0009](./docs/decisions/0009-booking-via-google-calendar.md) | Booking via Google Calendar appointment scheduling | Accepted |
| [0010](./docs/decisions/0010-host-on-github-pages-apex.md) | Host on GitHub Pages at the apex domain | Accepted |
| [0011](./docs/decisions/0011-issue-based-intake-triage.md) | Issue-based intake, triaged into the backlog | Accepted |
| [0012](./docs/decisions/0012-three-body-mark-treatment.md) | Three-body mark visual treatment | Accepted |
| [0013](./docs/decisions/0013-merged-logo-nexa-wordmark.md) | Merged logo (three-body mark + Nexa wordmark) | Accepted |
| [0014](./docs/decisions/0014-social-share-asset-system.md) | Social / share asset system (OG card + LinkedIn assets) | Accepted |
| [0015](./docs/decisions/0015-keep-internal-material-out-of-public-repo.md) | Keep internal / sensitive material out of the public repo | Accepted |
| [0016](./docs/decisions/0016-newsletter-writing-subdomain-substack.md) | Newsletter on `writing.` subdomain via Substack custom domain | Accepted |
| [0017](./docs/decisions/0017-expand-proof-strip-to-named-engagements.md) | Expand the proof strip to named past engagements | Accepted |
| [0018](./docs/decisions/0018-brand-voice-source-of-truth-in-vault.md) | Brand voice single source of truth in the private vault | Accepted |
| [0019](./docs/decisions/0019-standalone-offer-pages.md) | Offer pages as standalone static pages under `/<offer>/` | Accepted |
