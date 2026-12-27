"""Rebuild the aggregate dashboard from the four reviewed analysis notebooks."""
import csv
import json
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent if Path(__file__).parent.name == 'src' else Path(__file__).resolve().parent
os.chdir(ROOT / "notebooks")
os.environ.setdefault("MPLBACKEND", "Agg")
sys.path.insert(0, str(ROOT / "src"))


def run(prefix, stop):
    """Run the repository's numbered notebook through its last required cell."""
    file, = Path(".").glob(prefix + "_*.ipynb")
    cells = json.loads(file.read_text())["cells"]
    scope = {"__name__": "__main__"}
    for cell in cells[:stop + 1]:
        if cell["cell_type"] == "code":
            exec(compile("".join(cell["source"]), file.name, "exec"), scope)
    return scope


def trust(frame):
    """Use survey weights within each age band and country."""
    counts = frame.groupby("cluster_name").weight.sum()
    return (counts / counts.sum() * 100).reindex(order, fill_value=0).round(2).tolist()


def read_table(name):
    with (ROOT / "figures" / name).open() as f:
        return list(csv.DictReader(f))


survey = run("05", 4)
age = run("02", 12)
concern = run("03", 14)
groups = run("04", 8)
order = groups["CLUSTER_ORDER"]
sample = groups["c"]
mix = {}
for country, frame in [("All countries", sample), *sample.groupby("country_name")]:
    mix[country] = {"All ages": trust(frame)}
    for label, band in frame.groupby("age_group"):
        mix[country][label] = trust(band)

test = concern["test"]
young = age["test"].age_group == "18 to 29"
truth = test.concerned == 1
flag = test.pred == 1
data = dict(
    n=len(survey["df"]), ageN=len(age["da"]), concernN=len(concern["d"]),
    trustN=len(sample), names=order, mix=mix,
    awareness=read_table("awareness_gap_with_ci.csv"),
    optimism=read_table("optimism_gap_with_ci.csv"),
    accuracy={k:round(v["balanced_acc"], 3) for k,v in age["ctrl"].items()},
    found=int((age["pred"][young] == "18 to 29").sum()), young=int(young.sum()),
    auc=concern["block_tab"].round(3).to_dict("index"),
    precision=round(float(truth[flag].mean()),3), recall=round(float(flag[truth].mean()),3),
    stability=round(float(groups["stab"][4]),3),
    silhouette=round(float(groups["silhouette_score"](groups["X"], groups["km"].labels_, sample_size=5000, random_state=42)),3),
    ward=round(float(groups["adjusted_rand_score"](groups["km"].labels_[groups["pos"]], groups["agg"].labels_)),3)
)
assert len(data["awareness"]) == len(data["optimism"]) == len(mix)-1 == 24
assert all(len(v)==4 for v in mix.values())
target = ROOT / "docs"
target.mkdir(exist_ok=True)
payload = json.dumps(data, allow_nan=False, ensure_ascii=False)
(target / "results.json").write_text(payload)
template = (ROOT / "src" / "vibe.html").read_text()
(target / "index.html").write_text(template.replace("RESULTS_HERE",payload))
