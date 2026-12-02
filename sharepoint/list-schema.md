# SharePoint lists

Create columns with exactly these **internal names** (create them without spaces/umlauts first, rename the display name afterwards if you like). Expressions in the flows use internal names.

## List: Mandanten

| Column | Type | Notes |
|---|---|---|
| Title | Single line of text | Client name, e.g. *Müller Bau GmbH* (exactly as on the notice) |
| ClientNo | Single line of text | e.g. `10023` |
| AdvisorEmail | Single line of text | responsible advisor (your email for the demo) |

## List: Fristen-Tracker

| Column | Type | Values / notes |
|---|---|---|
| Title | Single line of text | Client name (from AI) |
| TaxType | Choice | Einkommensteuer, Umsatzsteuer, Gewerbesteuer, Körperschaftsteuer, Sonstige |
| TaxYear | Number | e.g. 2024 |
| NoticeDate | Date only | date printed on the notice |
| Deadline | Date only | calculated objection deadline |
| Amount | Currency (EUR) | additional payment (+) or refund (−) |
| Summary | Multiple lines of text | 2–3 sentence AI summary |
| Confidence | Number (0–1, 2 decimals) | AI confidence |
| AssignedTo | Single line of text | advisor email (simpler than Person column for the demo) |
| Status | Choice | Neu, Angenommen, Neu zugewiesen, Nicht relevant, Erledigt – default *Neu* |
| DocumentLink | Hyperlink | link to file in *Bescheide* library – use `body('Create_file')?['Path']` combined with the site URL |
| SourceEmail | Single line of text | email subject, for traceability |

### Recommended views
- **Offene Fristen**: Status = Angenommen or Neu, sorted by Deadline ascending.
- **Formatting**: conditional formatting on Deadline – red if < today + 7.
