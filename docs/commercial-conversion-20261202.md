# Commercial conversion repair
Parent brand retained; commercial page intentionally independent from defense product navigation.
Only public host name Noah (owner instruction 41614/41617). Calendly profile changed and public page checked.
ARCHITECT video now native/manual, captions outside media, images open full size, no reveal-hidden content or irrelevant KESTREL signup.
Build uses static-overlay, not root legacy HTML. Do not edit root expecting deployment.
Validation: npm run build; node scripts/check-commercial-pages.mjs. Isolated Edge rendering at 1440 and390px; no overflow, images decode, video metadata, FAQ interaction.
Rollback (both pages and build filter): git revert <this-change-commit>
Do not commit beside-file .bak files. Build excludes .bak.
Booking availability and conflict calendars are independent of page rendering; do not book fictitious meetings as tests.
