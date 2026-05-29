from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "community_impact_survey.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

def main():
    df = pd.read_csv(DATA)
    summary = pd.DataFrame({
        "metric": ["Participants", "Average baseline score", "Average endline score", "Average score change", "Share improved"],
        "value": [len(df), df.baseline_score.mean(), df.endline_score.mean(), df.score_change.mean(), (df.score_change > 0).mean()]
    })
    summary.to_csv(OUT / "impact_summary.csv", index=False)

    group = df.groupby("group", as_index=False).agg(
        participants=("participant_id", "count"),
        avg_change=("score_change", "mean"),
        avg_sessions=("sessions_attended", "mean")
    ).sort_values("avg_change")
    group.to_csv(OUT / "impact_by_group.csv", index=False)

    plt.figure(figsize=(7,5))
    plt.boxplot([df.baseline_score, df.endline_score], labels=["Baseline", "Endline"])
    plt.title("Baseline and Endline Score Distribution")
    plt.ylabel("Score")
    plt.tight_layout()
    plt.savefig(OUT / "pre_post_improvement.png", dpi=160)
    plt.close()

    plt.figure(figsize=(9,5))
    plt.barh(group["group"], group["avg_change"])
    plt.title("Average Score Change by Group")
    plt.xlabel("Average Change")
    plt.tight_layout()
    plt.savefig(OUT / "impact_by_group.png", dpi=160)
    plt.close()

    brief = [
        "# Community Impact Brief",
        "",
        "This brief summarizes synthetic baseline and endline survey data for a community programme.",
        "",
        f"Average score change: {df.score_change.mean():.2f}",
        f"Share of participants who improved: {(df.score_change > 0).mean():.1%}",
        "",
        "The analysis helps show whether programme participation is associated with measurable improvement and where follow up analysis should focus."
    ]
    (OUT / "impact_brief.md").write_text("\n".join(brief), encoding="utf-8")

if __name__ == "__main__":
    main()
