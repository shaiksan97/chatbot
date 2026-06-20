def should_escalate(query, context):

    query = query.lower()

    escalation_keywords = [
        "billing",
        "legal",
        "lawyer",
        "refund not received",
        "account hacked",
        "account locked"
    ]

    if len(context.strip()) < 20:
        return True

    for word in escalation_keywords:
        if word in query:
            return True

    return False


def handoff_summary(persona, query, sources):

    return {
        "persona": persona,
        "issue": query,
        "documents_used": sources,
        "attempted_steps": [
            "Knowledge Base Search",
            "LLM Response"
        ],
        "recommendation": "Escalate to Human Support Agent"
    }