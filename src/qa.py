"""Local Q&A over the Canada law base. No cloud.
Small keyword engine now; on-device model replaces it later,
same interface: answer(question) -> str.
"""
KNOWLEDGE = [
    (("parking", "ticket", "penalty"),
     "Toronto parking penalty: request screening within 15 days, or extension + screening after. "
     "Online filing only within the window, in person after. Paying any part may end dispute rights. "
     "Email to the city is not a dispute."),
    (("ei", "sickness", "employment insurance"),
     "EI sickness benefits: 55% of average insurable weekly earnings, up to 26 weeks, "
     "600 insured hours needed, medical certificate INS5140."),
    (("health records", "phipa", "hospital records"),
     "PHIPA: you may request your complete health record and the electronic audit trail from the hospital privacy office."),
    (("storage", "container"),
     "Private storage in Canada is unsupervised. Citizen proposes state storage with a certified inventory."),
]

def answer(question: str) -> str:
    q = question.lower()
    for keys, text in KNOWLEDGE:
        if any(k in q for k in keys):
            return text
    return "I do not know yet. This question goes into the law base queue."
