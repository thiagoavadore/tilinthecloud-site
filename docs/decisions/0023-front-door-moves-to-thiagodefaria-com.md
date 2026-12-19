# 0023: Front door moves to thiagodefaria.com; the site speaks as Thiago de Faria

- **Status:** Accepted
- **Date:** 2026-12-18
- **Deciders:** thiago, claude
- **Relates to:** ADR 0010, ADR 0013, ADR 0014, ADR 0016, ADR 0018, ADR 0020, ADR 0021, T44

## Context and problem statement

The buyer hires a person, and everything else already says so: the persona is Thiago himself
(ADR 0022), his personal LinkedIn profile is the reach engine, and the newsletter masthead does not
carry the company name. "TilinTheCloud" also reads as cloud consulting, while the lead is AI
governance in practice (ADR 0021). The vault (Decisions Log #44, 2026-12-18) moves the public brand
to his own name. TilinTheCloud BV stays the legal entity that contracts and invoices.

## Considered options

- **Personal name at thiagodefaria.com, the BV in the footer legal line** (chosen)
- **Keep tilinthecloud.com and change only the copy**: every link would still carry the old name.
- **Keep the company brand**: status quo, with the positioning mismatch above.
- **Forward tilinthecloud.com at the registrar**: moves the apex off GitHub Pages onto the registrar's
  forwarders. A redirect-only GitHub Pages repo keeps the DNS zone exactly as it is.

## Decision

- **Domain.** This repo serves **thiagodefaria.com** (`CNAME`, canonical URLs, Open Graph, sitemap,
  robots). `tilinthecloud.com` stays on GitHub Pages from a separate redirect-only repo
  (`tilinthecloud-redirect`) that forwards each path to the same path here. Its DNS zone does not
  change, so the mail records and the `writing` CNAME (ADR 0016) are untouched.
- **Name.** Titles and `og:site_name` say **Thiago de Faria**. The company name appears once per page,
  in the footer: "contracting through TilinTheCloud BV (KvK 42106306)".
- **Logo.** The three-body mark joined to **thiago de faria**, in the same Nexa Bold lettering as the
  old wordmark (ADR 0013): lowercase, a small space on each side of "de", "de" in copper and the two
  names in bone (dark ground) or charcoal (light ground). `scripts/render_wordmark.py` outlines it
  from the installed font; `--accent names` flips the colours. The tilinthecloud logo files stay for
  the legal entity (invoices, the company LinkedIn page).
- **Unchanged.** `info@tilinthecloud.com`, the newsletter at `writing.tilinthecloud.com`, the
  GoatCounter site code, the FormSubmit endpoint, the palette, the mark and the type system.

## Consequences

- **Good:** one name on the site, the profile, the byline and the talks. The name survives a change
  of positioning, which the company name did not.
- **Cost / risk:**
  - GitHub Pages cannot send an HTTP 301, so the old domain redirects with a meta refresh plus
    `location.replace`, and a canonical link to the new URL.
  - A visitor who arrives through the old domain is counted as direct (ADR 0020), unless the link
    carries `utm_source`, which the redirect keeps.
  - During cutover the old domain is dark for the minutes between this repo releasing it and the
    redirect repo claiming it, and its certificate is issued again.
  - Share cards changed, so the image URLs move to `?v=3` (LinkedIn caches by URL).
- **Follow-ups:** cutover runbook in T44, checked by `scripts/check_cutover.sh`. ADR 0010's hosting
  choice stands; only its domain is superseded. Moving the newsletter subdomain is a later decision.
