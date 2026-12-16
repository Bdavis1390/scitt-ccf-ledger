# SCITT #517: missing-receipt tracing regression example

This is a review fixture for [Microsoft SCITT PR #517](https://github.com/microsoft/scitt-ccf-ledger/pull/517), at `f754adddb570c688994bc2835c41987352473073`. It is not an upstream patch or a live-failure reproducer. It shows which observable values the proposed native test should preserve.

- Arrange for the native test double to hold an existing HTTP 500 response and report no receipt. Assert that the response status, media type, body, and request ID are unchanged.
- Assert one correlated `FAIL` diagnostic and one final `END` record with `InternalError`, the same request ID, and the committed transaction ID.
- For the success control, assert the existing HTTP 201 response and one final `END`, with no failure diagnostic.

Run `python3 check_fixture.py` here for six offline examples. They are synthetic normalized observations, not captured ledger output. The checker makes no network connections and does not call CCF.

Separate execution evidence on the private tracing candidate based on the revision above: 23 native tracing checks, 22 upstream reproducibility checks, 14 single-node live checks, and both three-node modes passed. The no-receipt condition was covered in the native test only. The three-node runs exercised ordinary forwarding and redirects across 32 registrations. No application patch, private code, or internal logs are included here. AI assisted in preparing and running the example.
