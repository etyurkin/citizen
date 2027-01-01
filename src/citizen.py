#!/usr/bin/env python3
"""Citizen Helper v0.1 — plain words in, prepared form out.

First scenario: Toronto parking ticket dispute.
No network, no sending. Prepares texts for the citizen to approve.
"""
import re
import sys
from dataclasses import dataclass


@dataclass
class ParkingTicket:
    penalty: str
    plate: str
    violation_date: str
    location: str
    amount: str
    reason: str


def parse_plain_words(text: str) -> dict:
    """Extract what a citizen says in plain words."""
    penalty = re.search(r"\b(PQ\d{6})\b", text, re.I)
    plate = re.search(r"\b([A-Z]{4}\d{3})\b", text)
    return {
        "penalty": penalty.group(1).upper() if penalty else None,
        "plate": plate.group(1) if plate else None,
        "raw": text,
    }


def extension_text(ticket: ParkingTicket) -> str:
    return (
        f"I could not request a screening within 15 days. {ticket.reason} "
        f"Penalty {ticket.penalty}, plate {ticket.plate}, "
        f"violation {ticket.violation_date} near {ticket.location}."
    )


def screening_text(ticket: ParkingTicket) -> str:
    return (
        f"I dispute this penalty and ask that it be cancelled in full, "
        f"including the address search fee. Penalty {ticket.penalty}, "
        f"plate {ticket.plate}, violation {ticket.violation_date} "
        f"near {ticket.location}, amount {ticket.amount}. {ticket.reason}"
    )


if __name__ == "__main__":
    text = " ".join(sys.argv[1:]) or "parking ticket PQ393537 plate DKJJ387 unfair"
    print(parse_plain_words(text))
