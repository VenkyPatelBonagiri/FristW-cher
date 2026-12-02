"""Generates fictional sample tax notices (clearly marked as demo data) for testing FristWächter."""
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import cm
import os

OUT = os.path.dirname(os.path.abspath(__file__))

NOTICES = [
    dict(file="01_Bescheid_Mueller_Bau_USt_2024.pdf", name="Müller Bau GmbH", addr="Werkstraße 12, 10999 Musterstadt",
         stnr="27/123/45678", art="Umsatzsteuer", jahr=2024, datum="20.11.2026",
         title="Bescheid für 2024 über Umsatzsteuer",
         rows=[("Festgesetzte Umsatzsteuer", "48.320,00 €"), ("Bisher entrichtet (Voranmeldungen)", "45.110,00 €"),
               ("Verbleibende Nachzahlung", "3.210,00 €")],
         note="Abweichend von Ihrer Erklärung wurden Vorsteuerbeträge in Höhe von 3.210,00 € aus der Rechnung Nr. 2024-118 nicht anerkannt, da die Rechnung nicht die Pflichtangaben nach § 14 Abs. 4 UStG enthält.",
         vorbehalt=False, due="Die Nachzahlung ist bis zum 23.12.2026 zu entrichten."),
    dict(file="02_Bescheid_Schneider_ESt_2025.pdf", name="Anna und Tobias Schneider", addr="Lindenweg 4, 10115 Musterstadt",
         stnr="31/456/78901", art="Einkommensteuer", jahr=2025, datum="25.11.2026",
         title="Bescheid für 2025 über Einkommensteuer und Solidaritätszuschlag",
         rows=[("Festgesetzte Einkommensteuer", "21.480,00 €"), ("Anrechnung Lohnsteuer", "23.315,00 €"),
               ("Erstattung", "1.835,00 €")],
         note="Die geltend gemachten Aufwendungen für das häusliche Arbeitszimmer wurden nur in Höhe der Homeoffice-Pauschale (1.260,00 €) berücksichtigt.",
         vorbehalt=True, due="Der Erstattungsbetrag wird auf Ihr Konto überwiesen."),
    dict(file="03_Bescheid_Kaya_Design_GewSt_2024.pdf", name="Kaya Design UG (haftungsbeschränkt)", addr="Hofgasse 7, 10405 Musterstadt",
         stnr="29/789/01234", art="Gewerbesteuer", jahr=2024, datum="12.11.2026",
         title="Bescheid für 2024 über den Gewerbesteuermessbetrag",
         rows=[("Gewinn aus Gewerbebetrieb", "86.400,00 €"), ("Hinzurechnungen § 8 GewStG", "4.200,00 €"),
               ("Gewerbesteuermessbetrag", "3.171,00 €")],
         note="Die Hinzurechnung der Mietaufwendungen für Büroräume wurde abweichend von der Erklärung vorgenommen.",
         vorbehalt=False, due="Die Festsetzung der Gewerbesteuer erfolgt durch die Gemeinde."),
    dict(file="04_Bescheid_Nordlicht_KSt_2024.pdf", name="Nordlicht Software GmbH", addr="Spreeufer 21, 10178 Musterstadt",
         stnr="37/222/33344", art="Körperschaftsteuer", jahr=2024, datum="30.11.2026",
         title="Bescheid für 2024 über Körperschaftsteuer und Solidaritätszuschlag",
         rows=[("Zu versteuerndes Einkommen", "142.000,00 €"), ("Festgesetzte Körperschaftsteuer", "21.300,00 €"),
               ("Bisher geleistete Vorauszahlungen", "18.000,00 €"), ("Nachzahlung", "3.300,00 €")],
         note="Bewirtungsaufwendungen wurden zu 30 % als nicht abziehbare Betriebsausgaben behandelt.",
         vorbehalt=True, due="Die Nachzahlung ist bis zum 04.01.2027 zu entrichten."),
    dict(file="05_Bescheid_Weber_ESt_2025.pdf", name="Jonas Weber", addr="Kastanienallee 88, 10435 Musterstadt",
         stnr="31/999/11122", art="Einkommensteuer", jahr=2025, datum="28.11.2026",
         title="Bescheid für 2025 über Einkommensteuer",
         rows=[("Festgesetzte Einkommensteuer", "9.870,00 €"), ("Anrechnung Lohnsteuer", "9.120,00 €"),
               ("Nachzahlung", "750,00 €")],
         note="Kapitalerträge aus ausländischen Depots wurden nachträglich berücksichtigt.",
         vorbehalt=False, due="Die Nachzahlung ist bis zum 04.01.2027 zu entrichten."),
]


def watermark(c):
    c.saveState()
    c.setFont("Helvetica-Bold", 60)
    c.setFillGray(0.88)
    c.translate(10.5 * cm, 14 * cm)
    c.rotate(40)
    c.drawCentredString(0, 0, "MUSTER – TESTDATEN")
    c.restoreState()


def notice(n):
    c = canvas.Canvas(os.path.join(OUT, n["file"]), pagesize=A4)
    watermark(c)
    y = 27.5 * cm
    c.setFont("Helvetica-Bold", 12)
    c.drawString(2 * cm, y, "Finanzamt Musterstadt (fiktiv)")
    c.setFont("Helvetica", 9)
    c.drawString(2 * cm, y - 0.5 * cm, "Demo-Dokument für ein Portfolio-Projekt – keine echte Behörde, keine echten Personen")
    c.setFont("Helvetica", 10)
    c.drawString(2 * cm, y - 2 * cm, n["name"])
    c.drawString(2 * cm, y - 2.5 * cm, n["addr"])
    c.drawRightString(19 * cm, y - 2 * cm, f"Steuernummer: {n['stnr']}")
    c.drawRightString(19 * cm, y - 2.5 * cm, f"Datum: {n['datum']}")
    c.setFont("Helvetica-Bold", 13)
    c.drawString(2 * cm, y - 4 * cm, n["title"])
    c.setFont("Helvetica", 10)
    yy = y - 5.2 * cm
    if n["vorbehalt"]:
        c.drawString(2 * cm, yy, "Der Bescheid ergeht nach § 164 AO unter dem Vorbehalt der Nachprüfung.")
        yy -= 0.8 * cm
    for label, val in n["rows"]:
        c.drawString(2 * cm, yy, label)
        c.drawRightString(19 * cm, yy, val)
        yy -= 0.6 * cm
    yy -= 0.4 * cm
    c.setFont("Helvetica-Bold", 10)
    c.drawString(2 * cm, yy, "Erläuterungen")
    c.setFont("Helvetica", 10)
    yy -= 0.6 * cm
    words, line = n["note"].split(), ""
    for w in words:
        if c.stringWidth(line + " " + w, "Helvetica", 10) > 17 * cm:
            c.drawString(2 * cm, yy, line.strip()); yy -= 0.5 * cm; line = ""
        line += " " + w
    c.drawString(2 * cm, yy, line.strip()); yy -= 0.9 * cm
    c.drawString(2 * cm, yy, n["due"]); yy -= 1.2 * cm
    c.setFont("Helvetica-Bold", 10)
    c.drawString(2 * cm, yy, "Rechtsbehelfsbelehrung")
    c.setFont("Helvetica", 9)
    yy -= 0.55 * cm
    for t in ["Gegen diesen Bescheid ist der Einspruch zulässig. Der Einspruch ist beim oben bezeichneten Finanzamt",
              "schriftlich einzureichen, diesem elektronisch zu übermitteln oder dort zur Niederschrift zu erklären.",
              "Die Frist für die Einlegung des Einspruchs beträgt einen Monat. Sie beginnt mit Ablauf des Tages,",
              "an dem Ihnen dieser Bescheid bekannt gegeben worden ist."]:
        c.drawString(2 * cm, yy, t); yy -= 0.45 * cm
    c.showPage(); c.save()


def invoice():
    c = canvas.Canvas(os.path.join(OUT, "06_Kein_Bescheid_Rechnung.pdf"), pagesize=A4)
    watermark(c)
    c.setFont("Helvetica-Bold", 14)
    c.drawString(2 * cm, 27 * cm, "Bürobedarf Beispiel GmbH (fiktiv) – Rechnung Nr. 2026-4471")
    c.setFont("Helvetica", 10)
    for i, (a, b) in enumerate([("Druckerpapier A4, 10 Kartons", "189,00 €"), ("Toner schwarz, 4 Stück", "236,00 €"),
                                ("Nettobetrag", "425,00 €"), ("USt 19 %", "80,75 €"), ("Gesamt", "505,75 €")]):
        c.drawString(2 * cm, 25 * cm - i * 0.6 * cm, a); c.drawRightString(19 * cm, 25 * cm - i * 0.6 * cm, b)
    c.drawString(2 * cm, 21 * cm, "Zahlbar innerhalb von 14 Tagen ohne Abzug.")
    c.showPage(); c.save()


if __name__ == "__main__":
    for n in NOTICES:
        notice(n)
    invoice()
    print("done")
