import json

def summarize(papers):
    summaries = []

    for paper in papers:
        summaries.append({
            "title": paper["title"],
            "key_findings": paper["abstract"][:200]
        })

    return summaries


if __name__ == "__main__":
    example = [
        {"title": "LLM Agents", "abstract": "Large language models can act as agents..."}
    ]

    print(json.dumps(summarize(example), indent=2))