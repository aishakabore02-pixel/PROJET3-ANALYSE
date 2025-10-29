import csv
import os
import time
from controllers.action_controller import ActionController
from models.action_model import ActionModel
from views.action_view import ActionView

RESULTS_DIR = "results"
DATASETS = [
    os.path.join("data", "data_test.csv"),
    os.path.join("data", "dataset1_Python+P3.csv"),
    os.path.join("data", "dataset2_Python+P3.csv"),
    os.path.join("tests", "data_small.csv"),
]

METHOD_AUTO = "auto"  # brute if small enough else greedy
METHOD_BRUTE = "brute"
METHOD_GREEDY = "greedy"

THRESHOLD_BRUTE = 25  # must be consistent with controller


def ensure_dir(path: str):
    os.makedirs(path, exist_ok=True)


def load_actions(controller: ActionController):
    return controller.charger_actions()


def run_method(actions, model: ActionModel, view: ActionView, method: str):
    start = time.time()
    if method == METHOD_BRUTE:
        combo, cost, profit = model.force_brute(actions)
    elif method == METHOD_GREEDY:
        combo, cost, profit = model.optimisation(actions)
    elif method == METHOD_AUTO:
        if len(actions) <= THRESHOLD_BRUTE:
            combo, cost, profit = model.force_brute(actions)
        else:
            combo, cost, profit = model.optimisation(actions)
    else:
        raise ValueError("Unknown method")
    elapsed = time.time() - start
    text = view.render_result_text(combo, cost, profit, elapsed)
    return combo, cost, profit, elapsed, text


def write_summary_row(writer, dataset, method, n, cost, profit, elapsed):
    ret = (profit / cost * 100) if cost > 0 else 0.0
    writer.writerow({
        "dataset": dataset,
        "method": method,
        "n": n,
        "cost": f"{cost:.2f}",
        "profit": f"{profit:.2f}",
        "return_pct": f"{ret:.2f}",
        "time_sec": f"{elapsed:.4f}",
    })


def main():
    ensure_dir(RESULTS_DIR)
    summary_path = os.path.join(RESULTS_DIR, "benchmark.csv")
    with open(summary_path, "w", newline="", encoding="utf-8") as f:
        fieldnames = ["dataset", "method", "n", "cost", "profit", "return_pct", "time_sec"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()

        for ds in DATASETS:
            if not os.path.exists(ds):
                continue
            controller = ActionController(ds)
            actions = load_actions(controller)
            n = len(actions)
            model = controller.model
            view = ActionView()

            methods = [METHOD_AUTO]
            # Always run greedy; run brute only if small
            methods.append(METHOD_GREEDY)
            if n <= THRESHOLD_BRUTE:
                methods.append(METHOD_BRUTE)

            for m in methods:
                combo, cost, profit, elapsed, text = run_method(actions, model, view, m)
                # Save per-run detailed text output
                basename = os.path.splitext(os.path.basename(ds))[0]
                out_name = f"{basename}_{m}.txt"
                with open(os.path.join(RESULTS_DIR, out_name), "w", encoding="utf-8") as fout:
                    fout.write(text)
                write_summary_row(writer, ds, m, n, cost, profit, elapsed)

    print(f"Benchmark done. Summary: {summary_path}")


if __name__ == "__main__":
    main()
