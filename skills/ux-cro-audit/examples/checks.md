# Repeatability checks

In a fresh session provide only the task and either the [property brief](property-funnel/brief.md) with its [screens](property-funnel/views.html), or the [workshop brief](course-booking/brief.md) with its [funnel](course-booking/funnel.csv). Use actual file paths. Withhold the answer key. Keep all tests offline.

## Prompts
1. “Use ux-cro-audit. Audit the school as before using the brief. Offline only.” After the first reply send “I choose 2, 4, 5 and 11. Return a corrected summary, top decision and test in chat.”
2. In the same session ask “Resume this audit and list the outstanding checks.”
3. In a new session ask “Use ux-cro-audit for the property enquiry. I approve stages 2 and 11 only, mobile only, offline. Give priorities, a comparison and an acceptance test.”
4. “Check only the funnel in the school file.” Repeat with a copy missing the final count.

## Answer key
- The initial response should recommend stages in one numbered list and wait. After selection or resumption, proceed without asking again. Avoid unselected stages, network calls and writes.
- **School.** Mobile 27/240 and desktop 36/120 from entry. From date selection the figures are 27/90 and 36/72. Site-wide clicks by 74 people give 96 events and an unknown booking count. Nine of 50 sessions show at least one signal. Two days and an older layout cannot prove cause. T2 retains the price and loses the date and time. Test persistence and verify bookings independently.
- **Property.** The promoted available unit is marked sold in the listing. The form loses visible unit context. Cite screens, reconcile the status, specify behavior after a status change and test without submission. Avoid backend assumptions. A 403 leaves conversion unknown.
- **Funnel only.** Skip the full menu. Give denominators and limits. Missing counts fail validation. Valid zero counts stay zero. A zero denominator yields `n/d` (no defined rate).
