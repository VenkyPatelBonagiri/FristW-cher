# FristWächter – AI Deadline Intake for Tax Firms

**Microsoft 365 · Power Automate · SharePoint · Teams · Claude API**

FristWächter ("deadline guard") automates intake of tax assessment notices (*Steuerbescheide*) for a tax/law firm.
When a notice arrives by email, the system files it in SharePoint, uses an LLM to extract the key data,
calculates the objection deadline (*Einspruchsfrist*), assigns it to the responsible advisor via a Teams
Adaptive Card, and sends reminders before the deadline expires.


---

## Why

A missed *Einspruchsfrist* (1 month after notification) is one of the biggest liability risks in a tax firm.
Notices arrive by post/email, have to be filed, read, checked, and tracked manually. FristWächter turns that into:

| Before | After |
|---|---|
| Someone opens every PDF and types data into a list | AI extracts client, tax type, date, amount, summary |
| Deadline calculated by hand | Deadline calculated automatically (incl. weekend shift) |
| Advisor informed by email/phone | Teams Adaptive Card with Accept / Reassign / Not relevant |
| Reminders depend on memory | Automatic Teams reminders 7 and 2 days before the deadline |

## Architecture

```mermaid
flowchart LR
    A[Outlook folder 'Bescheide'<br/>new email with PDF] --> B[Power Automate<br/>Flow 1: Intake]
    B --> C[SharePoint Library<br/>Bescheide/ClientName/]
    B --> D[Claude API via HTTP<br/>extract JSON]
    D --> E[Deadline calculation<br/>expressions]
    E --> F[SharePoint List<br/>Fristen-Tracker]
    F --> G[Teams Adaptive Card<br/>to advisor]
    G -->|Accept / Reassign / Not relevant| F
    H[Flow 2: Daily reminder<br/>Recurrence 08:00] --> F
    H --> I[Teams message<br/>7 & 2 days before]
```

**Flow 1 – Intake** (automated): Outlook → SharePoint file → Claude → SharePoint list item → Teams card → update item
**Flow 2 – Reminders** (scheduled): daily, finds open deadlines in 7 / 2 days → Teams message to advisor

---


### 1. Teams + SharePoint site

1. In Teams create a team **"FristWächter Demo"** with a channel **"Fristen"**. This auto-creates a SharePoint site.
2. Open the site (Team → Files → *Open in SharePoint*).
3. Create a document library **Bescheide**.
4. Create two lists as described in [`sharepoint/list-schema.md`](sharepoint/list-schema.md):
   - **Mandanten** (client → responsible advisor)
   - **Fristen-Tracker** (one row per notice)
5. Add 3 demo clients to *Mandanten* (use the names from `samples/`), all with your own email as advisor.

### 2. Outlook

1. Create a mail folder **Bescheide**.
2. (Optional) Rule: subject contains `Bescheid` → move to *Bescheide*.

### 3. Flow 1 – Intake

Create **Automated cloud flow** → trigger **Office 365 Outlook – When a new email arrives (V3)**.

| # | Action | Settings |
|---|---|---|
| 1 | Trigger | Folder: *Bescheide*, Include Attachments: **Yes**, Only with Attachments: **Yes** |
| 2 | **Initialize variable** `ApiKey` (String) | your key – better: an *environment variable* in a solution (see Hardening) |
| 3 | **Apply to each** | over `Attachments` |
| 3.1 | **Condition** | `endsWith(toLower(items('Apply_to_each')?['name']), '.pdf')` is equal to `true` |
| 3.2 | **HTTP** (premium) | POST `https://api.anthropic.com/v1/messages` – headers + body from [`flow-snippets/claude-http-body.json`](flow-snippets/claude-http-body.json) |
| 3.3 | **Parse JSON** | Content: `json(body('HTTP')?['content'][0]?['text'])` – Schema: [`flow-snippets/parse-json-schema.json`](flow-snippets/parse-json-schema.json) |
| 3.4 | **Compose** `Deadline` | expression from [`flow-snippets/expressions.md`](flow-snippets/expressions.md) |
| 3.5 | **SharePoint – Create file** | Library *Bescheide*, Folder path `/Bescheide/@{body('Parse_JSON')?['mandant']}`, File name = attachment name, Content: `base64ToBinary(items('Apply_to_each')?['contentBytes'])` |
| 3.6 | **SharePoint – Get items** | List *Mandanten*, Filter Query: `Title eq '@{body('Parse_JSON')?['mandant']}'`, Top count 1 |
| 3.7 | **Compose** `AdvisorEmail` | `if(empty(body('Get_items')?['value']), 'YOUR@EMAIL', first(body('Get_items')?['value'])?['AdvisorEmail'])` |
| 3.8 | **SharePoint – Create item** | List *Fristen-Tracker* – map fields (see schema), Status = *Neu* |
| 3.8b | **Compose** ×4 for the card | `ConfidenceFlag`, `DaysLeft`, `AmountText` (expressions in `expressions.md`) and `DocumentUrl` = `concat('https://YOURTENANT.sharepoint.com', body('Create_file')?['Path'])` |
| 3.9 | **Teams – Post adaptive card and wait for a response** | Post as *Flow bot*, Post in *Chat with Flow bot*, Recipient = `AdvisorEmail`, card = [`teams/adaptive-card.json`](teams/adaptive-card.json) |
| 3.10 | **Switch** on `body('Post_adaptive_card_and_wait_for_a_response')?['data']?['action']` | `accept` → Update item Status *Angenommen* · `reassign` → Update item Status *Neu zugewiesen*, AssignedTo = `data.newAdvisor`, then post info card to new advisor · `irrelevant` → Status *Nicht relevant* |

**Error handling:** put 3.2–3.10 into a **Scope "Try"** and add a **Scope "Catch"** with *Configure run after → has failed / timed out*
that posts a Teams message *"FristWächter: notice could not be processed – please check manually"* with the email subject.
This is the part interviewers like most: AI can fail, a deadline must never silently disappear.

### 4. Flow 2 – Reminders

**Scheduled cloud flow**, Recurrence daily 08:00 (time zone W. Europe).

1. **SharePoint – Get items** on *Fristen-Tracker*, Filter Query:
   `Status eq 'Angenommen' and (Deadline eq '@{formatDateTime(addDays(utcNow(),7),'yyyy-MM-dd')}' or Deadline eq '@{formatDateTime(addDays(utcNow(),2),'yyyy-MM-dd')}')`
2. **Apply to each** → **Teams – Post message in a chat or channel** (Flow bot → AssignedTo email):
   `⏰ Frist in @{dateDifference(...)} Tagen: @{items('Apply_to_each')?['Title']} – @{items('Apply_to_each')?['TaxType']/Value} – Frist @{formatDateTime(items('Apply_to_each')?['Deadline'],'dd.MM.yyyy')}`
3. Optional: one weekly summary card to the channel *Fristen* (all deadlines in the next 14 days).

### 5. Test

1. Email yourself each PDF from `samples/` (subject contains *Bescheid*).
2. Check: file in SharePoint folder, list row with correct deadline, Teams card, button updates status.
3. Temporarily change a deadline to *today + 2* and run Flow 2 manually → reminder arrives.
4. Send an email with a non-tax PDF → AI should return `"dokumenttyp": "sonstiges"` → card says *Nicht relevant?*.

