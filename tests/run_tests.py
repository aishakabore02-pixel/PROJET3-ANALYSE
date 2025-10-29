import os
import re
from controllers.action_controller import ActionController
from views.action_view import ActionView

RESULTS_DIR = os.path.join("results")
SMALL_DS = os.path.join("tests", "data_small.csv")
EXPECTED_PATH = os.path.join("tests", "expected_small.txt")

def ensure_dir(p):
    os.makedirs(p, exist_ok=True)


def parse_expected_names(path):
    # Look for line: Expected best combination (...) : G, E, H
    names = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            m = re.search(r"Expected best combination .*: (.+)$", line.strip())
            if m:
                names = [s.strip() for s in m.group(1).split(',') if s.strip()]
                break
    return set(names)


def extract_names_from_render(text):
    # Parse lines between header and the line of dashes
    lines = text.splitlines()
    names = []
    # Find the header line for table
    start = None
    for i, line in enumerate(lines):
        if line.strip().startswith("Action") and "Rendement" in line:
            start = i + 2  # skip header and dashed line
            break
    if start is None:
        return set()
    for line in lines[start:]:
        if line.strip().startswith("-"):
            break
        # Name is left column width 30
        name = line[:30].rstrip()
        if name:
            names.append(name)
    return set(names)


def run_small_dataset_test():
    ensure_dir(RESULTS_DIR)
    ctrl = ActionController(SMALL_DS)
    actions = ctrl.charger_actions()
    view = ActionView()

    # Brute force (should be allowed on small dataset)
    combo_b, cost_b, profit_b = ctrl.model.force_brute(actions)
    text_b = view.render_result_text(combo_b, cost_b, profit_b, 0.0)
    with open(os.path.join(RESULTS_DIR, "small_bruteforce.txt"), "w", encoding="utf-8") as f:
        f.write(text_b)

    # Greedy
    combo_g, cost_g, profit_g = ctrl.model.optimisation(actions)
    text_g = view.render_result_text(combo_g, cost_g, profit_g, 0.0)
    with open(os.path.join(RESULTS_DIR, "small_greedy.txt"), "w", encoding="utf-8") as f:
        f.write(text_g)

    expected = parse_expected_names(EXPECTED_PATH)
    names_b = extract_names_from_render(text_b)
    names_g = extract_names_from_render(text_g)

    print("Expected:", sorted(expected))
    print("Brute force:", sorted(names_b))
    print("Greedy:", sorted(names_g))

    ok_b = names_b == expected
    ok_g = names_g == expected

    # Summary
    with open(os.path.join(RESULTS_DIR, "small_summary.txt"), "w", encoding="utf-8") as f:
        f.write(f"Expected: {sorted(expected)}\n")
        f.write(f"Brute:    {sorted(names_b)}\n")
        f.write(f"Greedy:   {sorted(names_g)}\n")
        f.write(f"Brute matches expected: {ok_b}\n")
        f.write(f"Greedy matches expected: {ok_g}\n")

    assert ok_b, "Brute-force result does not match expected combination"
    assert ok_g, "Greedy result does not match expected combination on small dataset"


if __name__ == "__main__":
    run_small_dataset_test()
