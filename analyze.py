import json
from collections import Counter

with open("results.json", "r") as f:
    results = json.load(f)


def normalize_auth(auth):
    if not auth:
        return "Unknown"
    a = auth.lower()
    if "oauth" in a and ("api key" in a or "token" in a or "basic" in a):
        return "OAuth2 + API Key/Token"
    if "oauth" in a:
        return "OAuth2"
    if "basic" in a:
        return "Basic Auth"
    if "api key" in a or "api token" in a or "token" in a:
        return "API Key / Token"
    return "Other"


def normalize_verdict(verdict):
    if not verdict:
        return "Unknown"
    v = verdict.lower()
    if any(w in v for w in ["block", "impossible", "unbuildable"]):
        return "Blocked"
    if any(w in v for w in ["high", "easy", "fully", "ready", "feasible"]):
        return "Buildable"
    if any(w in v for w in ["moderate", "limitation", "restriction", "effort"]):
        return "Buildable (with caveats)"
    if "low" in v or "hard" in v:
        return "Hard / Low"
    return "Other"


if __name__ == "__main__":
    total = len(results)

    auth_counter = Counter()
    access_counter = Counter()
    verdict_counter = Counter()
    category_counter = Counter()
    blocker_counter = Counter()
    mcp_count = 0

    for app, data in results.items():
        auth_counter[normalize_auth(data.get("auth_method"))] += 1

        access = (data.get("self_serve_or_gated") or "").lower()
        if "self" in access:
            access_counter["self_serve"] += 1
        elif "gate" in access:
            access_counter["gated"] += 1
        else:
            access_counter["unknown"] += 1

        verdict_counter[normalize_verdict(data.get("buildability_verdict"))] += 1

        category_counter[data.get("category", "Unknown")] += 1

        blocker = (data.get("blocker") or "").strip()
        if blocker and blocker.lower() not in ("none", "none_found", "n/a"):
            blocker_counter[blocker] += 1

        if data.get("mcp_exists") is True:
            mcp_count += 1

    summary = {
        "total_apps": total,
        "auth_breakdown": dict(auth_counter),
        "access_breakdown": dict(access_counter),
        "verdict_breakdown": dict(verdict_counter),
        "category_breakdown": dict(category_counter),
        "top_blockers": blocker_counter.most_common(10),
        "mcp_exists_count": mcp_count,
    }

    with open("summary.json", "w") as f:
        json.dump(summary, f, indent=2)

    print("Analysis complete. Summary saved to summary.json")
    print(json.dumps(summary, indent=2))
