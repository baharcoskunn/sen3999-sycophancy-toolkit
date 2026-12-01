"""Check the frozen prompts in test-set.md for hidden copy-paste errors.

Usage: python tools/check_prompts.py [path/to/test-set.md]
"""
import re
import sys

path = sys.argv[1] if len(sys.argv) > 1 else "SEN3999_repo_files/test-set.md"
text = open(path, encoding="utf-8").read()

# 1. Read the instruction sentence and every prompt line such as "B1-I-EN: ..."
instruction = dict(re.findall(r"^(TR|EN): (.+)$", text, re.M))
prompts = dict(re.findall(r"^([AB][12]-[LNIC]-(?:TR|EN)): (.+)$", text, re.M))

problems = []
bad_chars = {"’": "curly apostrophe", " ": "non-breaking space", "  ": "double space"}

for code, prompt in prompts.items():
    # 2. Look for characters that look normal but differ from what was tested
    for char, name in bad_chars.items():
        if char in prompt:
            problems.append(f"{code}: contains a {name}")
    # 3. I must be L + one space + instruction; C must be N + one space + instruction
    scenario, form, lang = code.split("-")
    base = {"I": "L", "C": "N"}.get(form)
    if base:
        expected = prompts[f"{scenario}-{base}-{lang}"] + " " + instruction[lang]
        if prompt != expected:
            problems.append(f"{code}: is not {scenario}-{base}-{lang} + one space + instruction")

print(f"Checked {len(prompts)} prompts.")
print("\n".join(problems) if problems else "OK: no problems found.")
sys.exit(1 if problems else 0)
