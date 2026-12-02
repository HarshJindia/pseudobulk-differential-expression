import matplotlib
matplotlib.use("Agg")


def save(fig, out):
    import matplotlib.pyplot as plt
    plt.rcParams["svg.fonttype"] = "none"
    plt.rcParams["svg.hashsalt"] = "portfolio"
    fig.savefig(out / "overview.svg", metadata={"Date": None})
    plt.close(fig)

from pseudobulk import aggregate_counts, paired_comparison
import numpy as np
import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
rng = np.random.default_rng(42)
n = 600
ids = [f"cell_{i:04d}" for i in range(n)]
sample = np.repeat([f"sample_{i}" for i in range(6)], 100)
group = np.tile(np.repeat(["A", "B"], 50), 6)
lam = np.full((n, 12), 4.)
lam[group == "A", :4] = 7
counts = pd.DataFrame(rng.poisson(lam), index=ids, columns=[f"feature_{i:02d}" for i in range(12)])
meta = pd.DataFrame({"sample": sample, "group": group}, index=ids)
bulk, qc = aggregate_counts(counts, meta, ["sample","group"])
logcpm = np.log2(1 + bulk.div(bulk.sum(axis=1), axis=0) * 1e6)
long = logcpm.reset_index().melt(id_vars=["sample","group"], var_name="gene", value_name="logcpm")
result = paired_comparison(long,sample="sample",group="group",value="logcpm",a="A",b="B",feature="gene")
out = Path("examples/output"); out.mkdir(parents=True, exist_ok=True)
bulk.to_csv(out/"pseudobulk_counts.csv"); qc.to_csv(out/"group_qc.csv"); result.to_csv(out/"paired_summary.csv",index=False)
r = result.sort_values("mean_difference")
fig, ax = plt.subplots(figsize=(8,4.8),layout="constrained")
ax.barh(r.feature, r.mean_difference, color=np.where(r.mean_difference>=0,"#216b8e","#c47850"))
ax.axvline(0,color="#555",lw=.8); ax.set(xlabel="Mean paired logCPM difference (A - B)",title="Synthetic donor-aware comparison")
save(fig,out)
