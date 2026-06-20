def detect_persona(query):

    query = query.lower()

    technical_words = [
        "api",
        "error",
        "log",
        "server",
        "authentication",
        "configuration",
        "database",
        "bug",
        "code"
    ]

    frustrated_words = [
        "angry",
        "frustrated",
        "nothing works",
        "worst",
        "terrible",
        "hate",
        "urgent",
        "immediately"
    ]

    executive_words = [
        "business",
        "impact",
        "operations",
        "client",
        "customer",
        "deadline",
        "revenue",
        "management"
    ]

    for word in technical_words:
        if word in query:
            return "Technical Expert"

    for word in frustrated_words:
        if word in query:
            return "Frustrated User"

    for word in executive_words:
        if word in query:
            return "Business Executive"

    return "General User"