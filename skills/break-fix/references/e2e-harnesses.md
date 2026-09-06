# Choose a reliable test surface

Use the repository's scripts, test configuration, fixtures, and CI recipe to learn how its tests run. Commands and installed versions in the consuming project are authoritative.

Common discovery cues include Playwright or Cypress configuration, Detox/Maestro mobile flows, Puppeteer setup, and HTTP integration tests against an application server. Read a relevant existing test when adding coverage rather than inventing new conventions.

## Exploration and regression coverage

Choose the interface that can expose the bug:
- A browser or device for rendering, navigation, session, and interaction behavior.
- HTTP against a real app for routing, access boundaries, and persistence behavior.
- An integration or unit seam for logic whose failure does not require a browser.

Exploration and the permanent test can use different tools. Preserve the part of the real flow necessary to catch the defect. Lower-layer tests do not prove browser behavior, and a visible success message does not prove the underlying data is correct.

If no harness exists, use the cheapest reliable existing seam or a small disposable reproducer. Add tooling only when it is needed for the requested verification and fits project conventions. Do not migrate frameworks or introduce a browser suite just to fix a local logic defect. Disclose coverage limitations.

## Reliable evidence

Use controlled data and wait for observable readiness or completion instead of arbitrary delays. For races, control the relevant interleaving where feasible and record observed frequency when timing cannot be made deterministic. A test that happened to pass once does not rule out a race.

Use separate state for concurrent tests. Capture the evidence relevant to the defect—UI, response, stored state, or logs—without dumping unrelated data. Demonstrate that the assertion detects the pre-fix defect when practical; distinguish a product failure from setup or selector failure.

Keep startup/build work reusable, respect resource caps, and stop only the services or disposable fixtures owned by this test. Do not disturb another test's running instance.
