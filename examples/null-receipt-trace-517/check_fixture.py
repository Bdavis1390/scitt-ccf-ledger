"""Check synthetic, normalized observations for the SCITT #517 review example."""
from copy import deepcopy

REQUEST = "req-example"
TX = "2.3"

def matches(before, after, trace, missing):
    failure = {"event": "FAIL", "request": REQUEST, "tx": TX}
    completion = {"event": "END", "request": REQUEST, "tx": TX,
                  "status": before["status"]}
    if missing:
        if before["status"] != 500:
            return False
        completion["code"] = "InternalError"
    elif before["status"] != 201:
        return False
    expected = [failure, completion] if missing else [completion]
    return before == after and trace == expected

def main():
    initial = {"status": 500, "media_type": "application/json",
               "body": "synthetic test response", "request": REQUEST}
    success = {**initial, "status": 201, "media_type": "application/cose",
               "body": "synthetic receipt"}
    failure = {"event": "FAIL", "request": REQUEST, "tx": TX}
    end = {"event": "END", "request": REQUEST, "tx": TX, "status": 500,
           "code": "InternalError"}
    cases = [
        ("preserve error and log once", initial, initial, [failure, end], True, True),
        ("preserve success", success, success, [
            {"event": "END", "request": REQUEST, "tx": TX, "status": 201}], False, True),
        ("reject changed body", initial, {**initial, "body": "changed"},
         [failure, end], True, False),
        ("reject duplicates", initial, initial, [failure, end, end], True, False),
        ("reject lost error code", initial, initial,
         [failure, {k: v for k, v in end.items() if k != "code"}], True, False),
        ("reject wrong transaction", initial, initial, [failure, {**end, "tx": "2.4"}],
         True, False),
    ]
    for name, before, after, events, missing, expected in cases:
        result = matches(*deepcopy((before, after, events, missing)))
        if result != expected:
            raise SystemExit(f"FAIL: {name}: expected {expected}, got {result}")
        print(f"PASS: {name}")
    print(f"{len(cases)}/{len(cases)} synthetic examples matched expectations")

if __name__ == "__main__":
    main()
