# Represent CV dates without invented precision

Structured CV dates contain a required year and an optional month, never a day. Unknown dates remain absent instead of being replaced with technical placeholders, because fabricated precision would leak into validation, future ordering, and presentation and could no longer be distinguished reliably from information supplied by the person. Date ranges are rejected only when they are certainly contradictory: a missing month is never interpreted as January or December. Future dates are reserved for the expected end of an ongoing Education Entry.
