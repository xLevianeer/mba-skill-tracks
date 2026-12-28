"""
Track 07 — AI-Augmented Analytics & NLP (5 Separate Projects on Real Airline VoC Data)
"""
import json
import re
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

BASE = Path(__file__).resolve().parent
CAP = BASE.parent / "mba-analytics-portfolio"
OUT = BASE / "07_ai_nlp_analytics"
NAVY, TEAL, CORAL, AMBER = "#0F2942", "#0E8A7D", "#D9534F", "#E59A24"
plt.rcParams.update({"figure.facecolor": "white", "axes.facecolor": "#F7F9FB", "grid.color": "#E2E8F0", "axes.edgecolor": "#CBD5E1"})


def mk(name):
    d = OUT / name; d.mkdir(parents=True, exist_ok=True); return d


def main():
    p5 = json.loads((CAP / "05_ai_voc_cost_to_serve_analytics/data/processed/summary_metrics.json").read_text(encoding="utf-8"))
    ne = p5["nlp_evaluation"]

    # 7.1 Sentiment Classifier Gold-Validated Evaluation
    d1 = mk("01_voc_sentiment_classifier")
    cm = np.array(ne["confusion_matrix"])
    fig, ax = plt.subplots(figsize=(6.8, 4.8))
    ax.imshow(cm, cmap="YlGnBu")
    labs = ne["confusion_matrix_labels"]
    ax.set_xticks(range(3)); ax.set_xticklabels(labs); ax.set_yticks(range(3)); ax.set_yticklabels(labs)
    for i in range(3):
        for j in range(3):
            ax.text(j, i, str(cm[i, j]), ha="center", va="center", fontweight="bold", color=NAVY)
    ax.set_title(f"Sentiment Confusion Matrix (Acc={ne['sentiment_accuracy_pct']}%, F1={ne['sentiment_macro_f1']})", fontweight="bold", color=NAVY)
    plt.tight_layout(); plt.savefig(d1 / "summary_chart.png", dpi=160); plt.close()
    (d1 / "README.md").write_text(f"# AI/NLP 01 — Gold-Validated Sentiment Classifier\nHandle-stripped TF-IDF + Logistic Regression on 14,640 airline tweets: **{ne['sentiment_accuracy_pct']}% accuracy**, **{ne['sentiment_macro_f1']} macro-F1**.\n\n![CM](summary_chart.png)\n", encoding="utf-8")

    # 7.2 Root-Cause Theme Evidence N-Gram Extractor
    d2 = mk("02_root_cause_evidence_extractor")
    ev = ne["top_evidence_terms"]
    pd.DataFrame([(k, ", ".join(v)) for k, v in ev.items()], columns=["issue_theme", "top_evidence_terms"]).to_csv(d2 / "evidence_terms.csv", index=False)
    lines = ["# AI/NLP 02 — Root-Cause Theme Classifier & Evidence Extractor",
             f"6-class model accuracy: **{ne['theme_accuracy_pct']}%**, weighted-F1: **{ne['theme_weighted_f1']}**.\n",
             "| Issue Theme | Top Evidence N-Grams |", "|---|---|"]
    for k, v in ev.items():
        lines.append(f"| {k} | `{', '.join(v)}` |")
    (d2 / "README.md").write_text("\n".join(lines), encoding="utf-8")

    # 7.3 Zero-Hallucination Automated Anomaly Brief Generator
    d3 = mk("03_zero_hallucination_anomaly_brief")
    brief_src = CAP / "05_ai_voc_cost_to_serve_analytics/docs/automated_exec_brief.md"
    (d3 / "automated_exec_brief.md").write_text(brief_src.read_text(encoding="utf-8"), encoding="utf-8")
    (d3 / "README.md").write_text("# AI/NLP 03 — Zero-Hallucination Automated Exec Brief\nDeterministic SQL-to-narrative pipeline catching daily `z >= 1.8σ` complaint spikes with zero invented KPIs. See `automated_exec_brief.md`.\n", encoding="utf-8")

    # 7.4 Unsupervised Ticket/FAQ Auto-Clustering & Deflection Sizing
    d4 = mk("04_ticket_tfidf_auto_clustering")
    tweets = pd.read_csv(CAP / "05_ai_voc_cost_to_serve_analytics/data/raw/airline_tweets.csv")
    neg = tweets[tweets["airline_sentiment"] == "negative"]["text"].sample(2500, random_state=42).tolist()
    clean = [re.sub(r"http\S+|@\w+|[^a-zA-Z\s]", " ", t).lower() for t in neg]
    vec = TfidfVectorizer(max_features=1200, stop_words="english", min_df=5)
    X = vec.fit_transform(clean)
    km = KMeans(n_clusters=6, random_state=42, n_init=10).fit(X)
    terms = np.array(vec.get_feature_names_out())
    c_rows = []
    for k in range(6):
        top_t = terms[np.argsort(km.cluster_centers_[k])[::-1][:5]]
        cnt = int((km.labels_ == k).sum())
        c_rows.append({"cluster": f"Cluster_{k}", "tickets": cnt, "top_keywords": ", ".join(top_t)})
    cdf = pd.DataFrame(c_rows).sort_values("tickets", ascending=False)
    cdf.to_csv(d4 / "auto_clusters.csv", index=False)
    fig, ax = plt.subplots(figsize=(8.6, 4.2))
    ax.barh(cdf["cluster"], cdf["tickets"], color=TEAL)
    for i, (cnt, kw) in enumerate(zip(cdf["tickets"], cdf["top_keywords"])):
        ax.text(cnt + 10, i, f"{cnt} ({kw[:32]})", va="center", fontsize=8.0, color=NAVY)
    ax.set_title("Unsupervised TF-IDF + K-Means Complaint Clusters (n=2,500)", fontweight="bold", color=NAVY, loc="left")
    ax.set_xlim(0, cdf["tickets"].max() * 1.65); ax.grid(axis="x", alpha=0.6)
    plt.tight_layout(); plt.savefig(d4 / "summary_chart.png", dpi=160); plt.close()
    (d4 / "README.md").write_text("# AI/NLP 04 — Unsupervised Ticket Auto-Clustering\nDiscovers 6 actionable self-service FAQ buckets from 2,500 unlabeled negative complaints without manual tagging.\n\n![Clusters](summary_chart.png)\n", encoding="utf-8")

    # 7.5 Competitive Carrier Sentiment Scorecard
    d5 = mk("05_competitive_sentiment_benchmark")
    ab = pd.DataFrame(p5["airline_benchmark"]).sort_values("negative_rate_pct", ascending=True)
    ab.to_csv(d5 / "carrier_scorecard.csv", index=False)
    fig, ax = plt.subplots(figsize=(8.4, 4.2))
    cols = [TEAL if v < 50 else (AMBER if v < 65 else CORAL) for v in ab["negative_rate_pct"]]
    ax.barh(ab["airline"], ab["negative_rate_pct"], color=cols)
    for i, v in enumerate(ab["negative_rate_pct"]):
        ax.text(v + 1, i, f"{v:.1f}%", va="center", fontweight="bold", color=NAVY)
    ax.set_title("Competitive Carrier Negative Sentiment Scorecard", fontweight="bold", color=NAVY, loc="left")
    ax.set_xlim(0, 92); ax.grid(axis="x", alpha=0.6); plt.tight_layout(); plt.savefig(d5 / "summary_chart.png", dpi=160); plt.close()
    (d5 / "README.md").write_text("# AI/NLP 05 — Competitive Carrier Sentiment Benchmark\nBenchmarks 6 US carriers on negative share, volume, and viral retweet risk across 14,640 public posts.\n\n![Carriers](summary_chart.png)\n", encoding="utf-8")

    print("TRACK 07 DONE: 5 AI & NLP Analytics projects built!")


if __name__ == "__main__":
    main()
