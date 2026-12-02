# Power Automate expressions

Paste these into the **Expression** tab (without the leading `@{ }` unless noted).

## Parse the Claude response
```
json(body('HTTP')?['content'][0]?['text'])
```
If the model ever wraps the JSON in a code block, use this more robust version:
```
json(replace(replace(body('HTTP')?['content'][0]?['text'], '```json', ''), '```', ''))
```

## Deadline (Compose "Deadline")

Step A – Compose **`Bekanntgabe`** (notification date = notice date + 4 days, §122 Abs. 2 AO):
```
addDays(body('Parse_JSON')?['bescheiddatum'], 4, 'yyyy-MM-dd')
```

Step B – Compose **`FristRoh`** (+ 1 month; end-of-month is clamped automatically, e.g. 31.01 → 28/29.02):
```
addToTime(outputs('Bekanntgabe'), 1, 'Month', 'yyyy-MM-dd')
```

Step C – Compose **`Deadline`** (Saturday → Monday, Sunday → Monday, §108 Abs. 3 AO; holidays ignored):
```
if(equals(dayOfWeek(outputs('FristRoh')), 6),
   addDays(outputs('FristRoh'), 2, 'yyyy-MM-dd'),
   if(equals(dayOfWeek(outputs('FristRoh')), 0),
      addDays(outputs('FristRoh'), 1, 'yyyy-MM-dd'),
      outputs('FristRoh')))
```
(`dayOfWeek`: 0 = Sunday … 6 = Saturday)

## Days left (for card and reminders)
```
div(sub(ticks(outputs('Deadline')), ticks(formatDateTime(utcNow(), 'yyyy-MM-dd'))), 864000000000)
```

## Confidence flag for the card
```
if(less(body('Parse_JSON')?['konfidenz'], 0.8), '⚠️ Bitte prüfen – niedrige KI-Konfidenz', '✅ KI-Konfidenz hoch')
```

## Amount text
```
if(greater(body('Parse_JSON')?['betrag'], 0),
   concat('Nachzahlung ', formatNumber(body('Parse_JSON')?['betrag'], 'N2', 'de-DE'), ' €'),
   concat('Erstattung ', formatNumber(mul(body('Parse_JSON')?['betrag'], -1), 'N2', 'de-DE'), ' €'))
```

## SharePoint folder path
```
concat('/Bescheide/', replace(body('Parse_JSON')?['mandant'], '/', '-'))
```

## Expected deadlines for the sample PDFs
| Sample | Notice date | +4 days | +1 month | Weekend shift | Deadline |
|---|---|---|---|---|---|
| 01 Müller Bau – Umsatzsteuer | 2026-11-20 | 2026-11-24 | 2026-12-24 (Thu) | – | **2026-12-24** |
| 02 Schneider – Einkommensteuer | 2026-11-25 | 2026-11-29 | 2026-12-29 (Tue) | – | **2026-12-29** |
| 03 Kaya Design – Gewerbesteuer | 2026-11-12 | 2026-11-16 | 2026-12-16 (Wed) | – | **2026-12-16** |
| 04 Nordlicht Software – Körperschaftsteuer | 2026-11-30 | 2026-12-04 | 2027-01-04 (Mon) | – | **2027-01-04** |
| 05 Weber – Einkommensteuer (weekend shift) | 2026-11-28 | 2026-12-02 | 2027-01-02 (Sat) | +2 | **2027-01-04** |
| 06 Not a notice (invoice) | – | – | – | – | AI should return `sonstiges` |
