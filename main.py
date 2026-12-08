"""Write the one-shot TypeScript prompt formula to /output/entry.txt.

The formula is a reusable prompt a developer pastes to an AI coding agent
to ship a clean, zero-bug TypeScript app in a single pass. Placeholders
<APP_NAME> and <ONE-LINE DESCRIPTION> keep it adaptable to any project.
"""

import os

FORMULA = (
    "You are a senior TypeScript engineer. Build <APP_NAME>: "
    "<ONE-LINE DESCRIPTION>. Constraints: strict TS, no any / @ts-ignore / "
    "non-null assertion; every exported function fully typed with explicit "
    "return types; errors handled explicitly - typed Result or named error "
    "with a user message, never a silent catch or unhandled promise. "
    "Tests: unit tests for every export (happy, edge, failure) and run "
    "`npm test` green. Gate: `npm run build` + `npm run lint` pass with "
    "zero errors and zero warnings - fix, never suppress. Verify before "
    "shipping: run the full suite yourself and show proof (test output, "
    "build log, checklist of checks passed) - a 'works on my machine' "
    "claim is not proof. Any failure - fix the code, "
    "never delete or skip a test to make the suite green, re-run, "
    "never ship broken."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = FORMULA.strip()
    assert 1 <= len(text) <= 1000, f"formula length {len(text)} outside 1-1000 gate"
    assert text.strip(), "formula must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
