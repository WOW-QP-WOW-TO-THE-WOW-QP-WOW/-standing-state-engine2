import test_relationship_exhaustion_guardian_243 as tests

passed = 0
failed = 0

for name, fn in sorted(vars(tests).items()):
    if name.startswith("test_") and callable(fn):
        try:
            fn()
            print(f"PASS {name}")
            passed += 1
        except Exception as exc:
            print(f"FAIL {name}: {exc}")
            failed += 1

print(f"\nRESULT: {passed} passed, {failed} failed")
raise SystemExit(1 if failed else 0)
