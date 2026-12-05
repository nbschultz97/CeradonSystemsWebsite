# Functional conversion repair - 2026-12-05 UTC
Baseline: origin/main c64dc0e; published KESTREL and Intelligent Systems pages read live.
Logo/marks, palette, typography, imagery: unchanged. No CSS/media/font changes.
Layout: existing hero buttons and capture-row classes retained; irrelevant KESTREL email signup on commercial page replaced by a commercial contact CTA. This is a conversion repair, not aesthetic redesign.
Voice: concrete, bounded; no new prices, performance claims, certification, ROI or client claims.
KESTREL: evaluation contact CTA made visible in hero; contact intent prefills an editable questionnaire, no submission.
Existing Calendly booking retained; owner call windows remain unresolved, no change to schedule.
No external form test messages sent. Staging intercepts form POST to test fields and feedback without reaching Formspree.
Rollback all candidate edits before commit: git restore --source=c64dc0e -- static-overlay/intelligent-systems.html static-overlay/kestrel.html static-overlay/assets/js/site.js
Timestamped .bak preimages beside each edited source are excluded from publication and build.
