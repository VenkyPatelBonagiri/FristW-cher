# FristWächter – AI-Powered Deadline Management for Tax Firms

**Microsoft 365 · Power Automate · SharePoint · Teams · Claude API**

FristWächter automates the intake and tracking of tax assessment notices (*Steuerbescheide*) for tax and law firms. It uses AI to extract key information, calculates proposed objection deadlines (*Einspruchsfristen*), assigns cases to advisors, and sends automated reminders.

## Key Features

- **AI Document Extraction:** Extracts client, tax type, assessment date, amount, and summary from PDF notices using the Claude API.
- **Automated Filing:** Stores documents in SharePoint and tracks deadlines in a SharePoint list.
- **Deadline Calculation:** Calculates proposed deadlines with configurable date and weekend rules, subject to human verification.
- **Advisor Assignment:** Sends Teams Adaptive Cards with options to accept, reassign, or mark notices as irrelevant.
- **Automated Reminders:** Notifies responsible advisors 7 and 2 days before deadlines.
- **Error Handling:** Flags failed document processing for manual review.

## Architecture

```mermaid
flowchart LR
    A[Outlook: PDF Notice] --> B[Power Automate]
    B --> C[SharePoint: Documents]
    B --> D[Claude API: Data Extraction]
    D --> E[Deadline Calculation]
    E --> F[SharePoint: Deadline Tracker]
    F --> G[Teams: Advisor Approval]
    F --> H[Automated Reminders]
```

## Tech Stack

- **Automation:** Microsoft Power Automate
- **Document Management:** SharePoint
- **Communication:** Microsoft Teams Adaptive Cards
- **AI Integration:** Claude API via HTTP
- **Email Intake:** Microsoft Outlook

## Business Value

- Reduces manual document processing and data entry.
- Improves deadline visibility and accountability.
- Streamlines communication between advisors and staff.
- Helps reduce the risk of missed deadlines.

## Security & Limitations

- Use synthetic documents and client data for demonstrations.
- Store API credentials securely; never commit secrets to GitHub.
- AI-extracted information and calculated deadlines require human verification.
- This prototype is not a substitute for professional legal review.

## Project Status

**Prototype / In Progress** — update this status to reflect the actual implementation and testing progress.

## Future Improvements

- Confidence-based review and duplicate detection.
- Audit logging and processing analytics.
- Enhanced monitoring and retry mechanisms.