# Focused probe menu

Use only examples relevant to an observed assumption and the authorized test surface. This is not mandatory coverage. Stay within the entrypoint's controlled-target, owned-data, and resource boundaries.

## Inputs and parsing

Try a meaningful boundary: absent versus empty, whitespace-only values, the documented length limit and one character beyond, zero/negative values where accepted, and invalid numeric or date syntax. Use bounded sizes; do not turn input validation into resource-exhaustion testing.

Quotes such as `O'Brien`, literal angle brackets, mixed Unicode, combining characters, RTL text, and newlines can reveal differences between validation, storage, display, and export. Compare actual behavior with the product contract. Use harmless literal parameterization probes; never destructive SQL or host-file access attempts.

For imports/exports, check separators, escaping, round trips, and whether user text changes spreadsheet interpretation. A text renderer and a rich-text editor have different intended contracts.

## Navigation and state

Consider back/forward navigation, refreshing an in-progress flow, direct links, interrupted requests, and an empty dataset when the flow depends on prior state. Check whether recovery leaves consistent data and a usable interface.

Observe console, network, server, and stored-state evidence as needed. A warning or failed request is a lead: establish whether it is product behavior, expected validation, or test/environment failure before calling it a defect.

## Access and sessions

Use only owned test accounts and data. For a relevant resource, compare what its owner and a second test account can read or change. Choose distinct access paths based on risk rather than probing every resource automatically.

Check the documented session and role behavior after logout, credential changes, or permission changes. Do not assume every authentication architecture has the same immediate token-revocation contract.

## Concurrency and failure

Two submissions, two edits, or a retry after an interrupted response can expose atomicity or duplicate-effect problems. Use small, bounded concurrency with isolated test state and existing resource caps.

Determine the intended conflict policy before judging outcomes. Last-write-wins may be deliberate; duplicate irreversible effects or violation of a promised conflict check need separate evidence. For intermittent failures, record the initial state and observed frequency without claiming that one pass proves absence.

Inject controlled failure or delay in the local test harness when it can distinguish a cause. Avoid interfering with third-party services, real messages/payments, or another worker's instance.

## Files, data, and locale

Use small test-owned files with mismatched type/extension, empty content, bounded malformed content, or a duplicate name. No zip bombs, malicious archives, executable payloads, traversal into host files, or unbounded upload sizes.

For relevant data flows, examine filtering/sorting/pagination, missing versus duplicate records, decimal rounding, date boundaries, timezone conversion, and locale-sensitive display. Derive expected behavior from the actual contract; unfamiliar output alone is not a bug.

## Capture useful findings

Retain the starting state, actions, expected/actual result, and concise evidence. Link common symptoms to one cause when justified. Expand to related paths only when the same mechanism or a required user outcome warrants it. Stop when the requested coverage is satisfied, and disclose what remains uncertain.
