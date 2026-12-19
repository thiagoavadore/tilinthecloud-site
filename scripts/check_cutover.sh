#!/usr/bin/env bash
# Live check for the move to thiagodefaria.com (ADR 0023, T44). Run after each cutover step:
#   scripts/check_cutover.sh          # everything
#   scripts/check_cutover.sh dns      # only the DNS step (before the merge)
# Prints PASS/FAIL per observation and exits 1 on any FAIL. Reads only, changes nothing.
set -uo pipefail

NEW="thiagodefaria.com"
OLD="tilinthecloud.com"
PAGES_IPS="185.199.108.153 185.199.109.153 185.199.110.153 185.199.111.153"
fails=0

report() { # ok(0/1)  message
  if [ "$1" -eq 0 ]; then echo "PASS  $2"; else echo "FAIL  $2"; fails=$((fails + 1)); fi
}

sorted_a() { dig +short "$1" A | sort | tr '\n' ' ' | sed 's/ $//'; }

check_dns() {
  [ "$(sorted_a "$NEW")" = "$PAGES_IPS" ]
  report $? "$NEW apex resolves to the four GitHub Pages addresses (got: $(sorted_a "$NEW"))"
  dig +short "www.$NEW" CNAME | grep -q "thiagoavadore.github.io"
  report $? "www.$NEW is a CNAME to thiagoavadore.github.io"
  [ "$(sorted_a "$OLD")" = "$PAGES_IPS" ]
  report $? "$OLD apex still resolves to GitHub Pages (zone untouched)"
  dig +short "$OLD" MX | grep -q "aspmx.l.google.com"
  report $? "$OLD mail records still point at Google Workspace"
  dig +short "writing.$OLD" CNAME | grep -q "substack-custom-domains.com"
  report $? "writing.$OLD still points at Substack"
}

check_new_site() {
  local home lab
  home="$(curl -sS -m 20 "https://$NEW/")"
  echo "$home" | grep -q "<link rel=\"canonical\" href=\"https://$NEW/\""
  report $? "https://$NEW/ serves the home page with its own canonical URL"
  echo "$home" | grep -q "thiagodefaria-logo-site.svg"
  report $? "https://$NEW/ shows the thiago de faria logo"
  lab="$(curl -sS -m 20 "https://$NEW/delivery-lab/")"
  echo "$lab" | grep -q "<link rel=\"canonical\" href=\"https://$NEW/delivery-lab/\""
  report $? "https://$NEW/delivery-lab/ serves the lab page"
  [ "$(curl -sS -m 20 -o /dev/null -w '%{http_code}' "https://$NEW/assets/brand/social/og-cover.png?v=3")" = "200" ]
  report $? "the share card is reachable on $NEW"
  curl -sS -m 20 -o /dev/null -w '%{redirect_url}' "https://www.$NEW/" | grep -q "^https://$NEW/"
  report $? "https://www.$NEW/ redirects to the apex"
  curl -sS -m 20 -o /dev/null -w '%{redirect_url}' "http://$NEW/" | grep -q "^https://$NEW/"
  report $? "http://$NEW/ redirects to https (Enforce HTTPS is on)"
}

check_old_site() {
  curl -sS -m 20 "https://$OLD/" | grep -q "url=https://$NEW/\""
  report $? "https://$OLD/ forwards to https://$NEW/"
  curl -sS -m 20 "https://$OLD/delivery-lab/" | grep -q "url=https://$NEW/delivery-lab/\""
  report $? "https://$OLD/delivery-lab/ forwards to the lab page on $NEW"
  curl -sS -m 20 "https://$OLD/no-such-page" | grep -q "location.replace(\"https://$NEW\" + location.pathname"
  report $? "unknown paths on $OLD forward to the same path on $NEW"
  [ "$(curl -sS -m 20 -o /dev/null -w '%{http_code}' "https://$OLD/assets/brand/social/og-cover.png")" = "200" ]
  report $? "the old share card URL still serves an image"
  curl -sS -m 20 -o /dev/null -w '%{redirect_url}' "https://www.$OLD/" | grep -q "^https://$OLD/"
  report $? "https://www.$OLD/ redirects to the old apex, which forwards"
  curl -sS -m 20 -o /dev/null -w '%{redirect_url}' "http://$OLD/" | grep -q "^https://$OLD/"
  report $? "http://$OLD/ redirects to https (Enforce HTTPS is on)"
}

case "${1:-all}" in
  dns) check_dns ;;
  all) check_dns; check_new_site; check_old_site ;;
  *) echo "usage: $0 [dns|all]"; exit 2 ;;
esac

echo
if [ "$fails" -gt 0 ]; then echo "$fails FAIL"; exit 1; fi
echo "cutover checks green"
