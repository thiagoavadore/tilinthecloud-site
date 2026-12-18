# CLAUDE.md: thiagodefaria.com

Source for **thiagodefaria.com**, the website of **Thiago de Faria**, independent consultant (Netherlands). The site speaks as the person. **TilinTheCloud BV** is the legal entity that contracts and invoices; it appears once per page, in the footer legal line, and nowhere else as a brand. The old domain `tilinthecloud.com` only redirects here. See ADR 0023.

> **Coordination:** This repo is worked on by multiple agents. Before doing anything, read [BACKLOG.md](./BACKLOG.md) (the central task board) and follow its working agreement: claim tasks before starting, and record significant decisions as ADRs in [docs/decisions/](./docs/decisions/) (MADR format, one file per decision, append-only). New bugs and feature requests arrive as GitHub Issues labeled `triage`; triage them into the board per [CONTRIBUTING.md](./CONTRIBUTING.md). This CLAUDE.md holds the hard rules; BACKLOG.md holds the live state; the ADRs hold the durable decisions.

## What this is

v1 is a **single static one-pager**. It has exactly three jobs:

1. **Legitimacy**: read as credible to a cold buyer who just googled the name.
2. **State the offer**: what Thiago does, in his voice.
3. **Give a way to book**: a call link and `info@tilinthecloud.com`.

It is a **front door and conversion surface, NOT a content channel**. The writing lives on Substack ("Proof in the Pipeline", at writing.tilinthecloud.com). Do not turn this into a blog.

It began (June 2026, at `tilinthecloud.com`) as the replacement for a redirect to Thiago's personal LinkedIn, a credibility leak for cold buyers.

**Timebox: a weekend. Do not gold-plate.** Ship-fastest wins.

## Build & stack

- **Plain HTML + CSS**, no framework, no build step. Fastest path to ship a one-pager and deploy straight to GitHub Pages. (Astro was on the table; rejected as overkill for a single page with no content pipeline.)
- No JS unless a section genuinely needs it (e.g. wiring the contact form). Keep it minimal.
- One page, self-contained assets. No external runtime dependencies / CDNs where avoidable.

## Audience

**Senior technical decision-makers: CTO, VP of Engineering, Head of Architecture, Head of Platform, and the C-level and senior directors who own AI risk.** They are the buyers. Tone must read as credible to *them*, not as a futurist.

## Positioning (the thesis)

The lead is **AI governance in practice: governance that runs in the delivery system, not policy on paper.** Thiago decides with the customer who owns which rules, builds the guardrails into the pipeline, and leaves evidence that both auditors and engineers trust. Engineering-side, never compliance or legal advice. The method underneath is **"The Three-Body Program"**: three bodies (architecture, teams, AI capability) moving together, which is why governance fails when only one of them moves. Persona: **Thiago himself, a hands-on data and AI architect who still writes the code.** See ADR 0021 and ADR 0022.

## Voice constraints (HARD RULES)

> These hard rules **mirror** the canonical brand-voice source, which lives in Thiago's private vault
> (`TilinTheCloud/VOICE.md`) and governs. This public block is a deliberately small, stable subset
> (also published on the live site) so the repo and cloud-review agents stay self-contained. The
> fuller voice/audience/confidentiality guidance is in the vault. See ADR 0018.

- Voice: **direct, warm-professional.**
- **NO em dashes anywhere.** Use commas, parentheses, colons, or "but"/"and".
- **No corporate jargon**: never "leverage", "synergy", "align on", "double-click".
- **Never the futurist**: every claim anchors to something hands-on with **a number on the outcome**. Forward-looking framing for executives is allowed, but each forward claim pairs with a real implementation or a named source.
- No arrows-and-boxes consultant fluff.

## Confidentiality (DO NOT VIOLATE)

- **This entire repo is public.** GitHub Pages serves the whole tree (not just `index.html`), and the
  git history is public too. Anything committed here, drafts in `assets/`, notes in `docs/`, anywhere,
  is publicly fetchable. **Never commit internal, sensitive, or pre-announcement material.** Keep
  drafts and private notes local and gitignored (`drafts-local/`, `CLAUDE.local.md`).
- **Never name the confidential former employer** on the site, in copy, comments, commit
  messages, or alt text. The name is deliberately kept out of this public repo; it lives in the
  private vault (`TilinTheCloud/VOICE.md`) and is pulled into local sessions via the gitignored
  `CLAUDE.local.md` for enforcement, never stored in this repo. See ADR 0018 and ADR 0021.
- Quotable proof that IS allowed on the strip: **AWS, Nike, ASML, KLM, Rabobank, KBC, FC Utrecht, GRESB,
  LINKIT, Ticketscript, Icemobile, CHDR, INEP** (a mix of direct employment, consulting, and advisory
  work). The strip is headed **"Where I've done the work"**, a deliberately honest umbrella that claims
  no internal-employee status for any single name. **This list does NOT relax the rule above: still
  never name the confidential former employer.** See ADR 0017.

## v1 sections

1. **Hero**: the AI-governance lead (from the 30s pitch) + one-line positioning + two buttons (Talk to me / Read the writing).
2. **What I do**: the three-bodies method (governance fails when only one body moves), who it is for, the "hands-on, on the hook for the outcome" promise.
3. **Proof strip**: named past engagements under "Where I've done the work" (employment + consulting + advisory; see the allowed list above and ADR 0017).
4. **Writing**: link out to Substack ("Proof in the Pipeline", at `writing.tilinthecloud.com`).
5. **Contact**: a book-a-call link + `info@tilinthecloud.com` (wire the contact form to that address).

## Landing copy (Thiago's voice: refine wording, keep the meaning)

> Most companies now have an AI policy. Very few can show it working.
> Teams ship code with agents in days, but review, testing and approvals still run at human speed, and nobody is sure who is allowed to decide what. I fix that inside the delivery system, not in a PDF.
>
> [Talk to me] · [Read the writing]
>
> Governance fails when only one body moves. A policy for the AI changes nothing if the pipeline and the decision rights stay as they were. So we take one real piece of work, decide who owns which rules, and build the guardrails where the code ships. This is engineering work, not legal advice. Hands-on, and on the hook for the outcome.
>
> Twenty years from statistician to CTO to hands-on architect. Where I've done the work: AWS, Nike, ASML, KLM, Rabobank, KBC, FC Utrecht, GRESB, LINKIT, Ticketscript, Icemobile, CHDR, INEP.
>
> If your AI policy is a document and your agents already ship code, that is the gap I close. Let's talk: info@tilinthecloud.com

## Deploy target

- **GitHub Pages**, served at the **apex domain `thiagodefaria.com`** (ADR 0023).
- Keep a **`CNAME`** file in the repo root containing `thiagodefaria.com`.
- **DNS for `thiagodefaria.com`** (configured at the registrar, not in this repo):
  - Four `A` records for the apex → GitHub Pages IPs: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`.
  - One `www` `CNAME` → the GitHub Pages host.
- **`tilinthecloud.com` keeps its DNS zone unchanged.** Its apex stays on GitHub Pages, served by the redirect-only repo `tilinthecloud-redirect`, which forwards every path here. The zone still carries the mail records and the `writing` `CNAME` → Substack (`target.substack-custom-domains.com`) for the newsletter ("Proof in the Pipeline"). See ADR 0016.
- **NEVER point either apex at Substack, and never enable Substack's "root domain redirect" (it would hijack the front-page site, the exact failure this project undoes).**
- **Email MX is independent. DO NOT TOUCH email DNS.**
- Gates: `scripts/check_pages.py` before every push; `scripts/check_cutover.sh` reads the live domains.

## Out of scope for v1

Blog/content pages, CMS, analytics beyond the cookieless click counting in ADR 0020 (GoatCounter, no consent banner), newsletter capture, multi-page nav, dark/light toggles, animations beyond subtle. If it is not one of the five sections above, it waits for v2.
