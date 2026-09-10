# CV Builder

The CV Builder context describes the information a person chooses to present in a curriculum vitae. It distinguishes structured career and education records from text retained from the earlier free-form format.

## Language

**Professional Experience**:
A coherent role or assignment performed for an organization during a defined period. The organization may be unnamed, and a substantial promotion that changes the role or responsibilities constitutes a separate Professional Experience.
_Avoid_: Job, employment, project, employer entry

**Education Entry**:
A program attended at an educational institution, whether completed, ongoing, or interrupted. A standalone certification is not an Education Entry.
_Avoid_: Certification, diploma, school entry

**Education Status**:
The participation state of an Education Entry: Completed, Ongoing, or Interrupted. It describes participation in the program and does not assert that a qualification was awarded.
_Avoid_: Graduation status, diploma status

**Structured Date**:
A CV date expressed by a year and, when known, a month; it never includes a day. An absent Structured Date represents unknown or inapplicable information rather than an invented date.
_Avoid_: Exact date, full date, placeholder date

**Highlight**:
An optional free-text point within a Professional Experience or Education Entry. Highlights form an ordered list rather than a single newline-delimited description.
_Avoid_: Description, paragraph, bullet string

**Structured Entry**:
A Professional Experience or Education Entry whose distinct CV facts are represented explicitly. It is one of the two forms a CV entry may take, alongside a Legacy Entry.
_Avoid_: Parsed entry, migrated entry

**Legacy Entry**:
A Professional Experience or Education Entry retained verbatim from the former free-form format, without inferred structured information. It remains free-form and distinguishable from a structured entry until a person explicitly confirms its conversion or removes it.
_Avoid_: Migrated entry, parsed entry, structured entry

**Draft**:
The current editable state of a CV, including changes not yet saved. A Draft may be invalid and is distinct from the last saved CV.
_Avoid_: Saved CV, published CV

**Preview**:
A visual representation of the latest valid state of the current Draft. It remains at its last valid state when the Draft is invalid and identifies when its content has not been saved.
_Avoid_: Export, saved CV

**Export**:
A printable representation of the saved CV. It is unavailable while the Draft is unsaved or invalid.
_Avoid_: Preview, draft export
