---
name: backs-build-flow
description: "Beim Bauen, Reparieren, Prüfen, Fortsetzen oder Liefern von Arbeit, wenn Kontext, Skills und Verifikation koordiniert werden müssen, ohne den Arbeitsfluss zu verlieren."
license: MIT
---

# BACKS Build Flow

Ein Integrationsverantwortlicher führt die Anfrage vom Kontext bis zur verifizierten
Lieferung. Spezialisten geben ihm Belege zurück; sie starten den Ablauf nicht neu.
Für eine einfache Antwort ohne Build oder Untersuchung genügen die relevanten Schritte.

## Modellunabhängige Rollen

Wähle Rollen nach den tatsächlich benötigten Fähigkeiten, der Verfügbarkeit und
der aktuellen Laufzeitkonfiguration. Dasselbe geeignete Modell und derselbe
Anbieter dürfen mehrere Rollen übernehmen; weder feste Modelllisten noch eine
vorgegebene Rangfolge oder Modellvielfalt sind erforderlich. Ein unabhängiges
Review braucht eine frische, vom Autor getrennte Sitzung, die dessen Gespräch
oder Arbeitskontext nicht geerbt hat. Dokumentiere die tatsächliche Trennung;
behaupte keine Durchsetzung, die der verwendete Runner nicht unterstützt.

## Genug Kontext herstellen, um zu handeln

1. Bewahre Ziel, Einschränkungen, bestehende Autorisierung und gewünschtes Ergebnis
   des Nutzers. Wähle den Modus: **Build/Fix**, **Nur-Lese-Review**,
   **Untersuchung** oder **Fortsetzen/Liefern**. Ein Review autorisiert weder
   Änderungen noch Installation oder Deployment.
2. Verwende ein aktuelles Aufgabenpaket weiter. Andernfalls verifiziert
   [context-engineer](../context-engineer/SKILL.md) Ziel, maßgebliche Anweisungen,
   betroffenen Aufrufer-/Verbraucherpfad, vorhandene Arbeit und Abnahmeprüfung.
   [building-with-backs](../building-with-backs/SKILL.md) klärt Checkout und
   Promotion. Halte den `base_sha` vor der Änderung fest; aktualisiere
   `candidate_sha`, sobald Arbeit committet wird.
3. Wende [operator-essence](../operator-essence/SKILL.md) für den aktuellen
   Operator an: Lade den relevanten Kontextausschnitt oder führe dessen
   Insights-Initialisierung bei fehlendem Profil einmal aus. Qualitative
   Beobachtungen und quantitative Belege steuern Kommunikation und Verifikation;
   sie erteilen keine Befugnisse und schreiben keine Persona fest. Kennzeichne
   dünne Belege als vorläufig und setze nützliche autorisierte Arbeit fort.
   Verwende [intent-compiler](../intent-compiler/SKILL.md) nur bei mehrdeutiger
   Absicht; [operator-intent-deduction](../operator-intent-deduction/SKILL.md)
   entscheidet, ob eine wesentliche offene Wahl wirklich den Operator braucht.
4. **Beginne mit der Ausführung, sobald du Ziel, nächste konkrete Handlung,
   Einschränkungen und eine beobachtbare Abnahmeprüfung benennen kannst.**
   Weitere Lektüre muss eine benannte Frage klären, die diese Handlung ändern
   könnte. Kartiere nicht wiederholt das ganze Repository.

## Skills einmal zuordnen, mit Ergebnis und Ausstieg

Lade die tatsächlich relevanten Skill-Texte; Name oder Beleg allein sind keine
Anwendung. Nutze noch vorhandene, aktuelle Texte und Belege weiter. Lade nach
Kompaktierung nur nach, was die nächste Handlung braucht. Benenne für jeden
Spezialisten Zweck, erwarteten Beleg und Ausstiegskriterium; lies tiefere Referenzen
bei Bedarf. Ein aktuelles Aufgabenpaket führt Verantwortung, Zustand und nächste
Handlung ([Paket- und Übergabeformat](references/task-packet.md)). Keine doppelten Journale.

Jeder konkrete Defekt oder strittige Anspruch behält dieselbe Fund-ID, den echten
Produzenten/Konsumenten, Beleg, Verantwortlichen, Abnahmefläche, Revision/Deployment
und nächsten Check. Wiederholungen und Routen nutzen diese ID. Beleg- oder
Ursachenkorrekturen sind zurechenbare Ergänzungen; Konflikte bei unveränderlicher
Identität/Priorität erzeugen einen verknüpften Nachfolger, der den Vorgänger bewahrt.
Änderungen an behaupteter Abnahmefläche, Titel/Schweregrad, expliziter Konfidenz,
Ursache oder Entscheidung dürfen nicht still übernommen werden; fehlende optionale
Legacy-Felder bleiben kompatibel.

Vor der Implementierung einer nativen oder übernommenen MCP-, SDK-, Skill-, Programm-,
Harness-, Agent-, Bot- oder Modell-Erweiterung ist der eine kanonische
[Erweiterungs-Ausrichtungsvertrag](../absorb/references/extension-contract.md)
in diesem Task-Paket auszufüllen. Native Arbeit nutzt die Referenz direkt, ohne die
Prior-Art-Suche zu starten. Bei Übernahmen verantwortet [absorb](../absorb/SKILL.md)
die Fähigkeitskarte und native Integration und erreicht dieselbe Referenz über den
Schritt für die Re-Engineering-Spezifikation. Der Vertrag fügt keinen zweiten Ablauf,
keine Registry und kein Ledger hinzu. [rea-investigation](../rea-investigation/SKILL.md)
liefert bei Bedarf Entdeckungs- oder Verifikationsbelege und kehrt zum Aufrufer zurück,
ohne Absorb rekursiv neu zu starten. Normale Quelltextarbeit verwendet direkt Code und Tests.

## Die begrenzte RED → GREEN-Schleife ausführen

Binde vor Wiederholungen [bounded-loops](../bounded-loops/SKILL.md) ein: eine
`mission_id`, Frist, Versuchs-/Rundenkontingent und verbleibendes Ressourcenbudget.
Unteragenten, Modellwechsel, Reparaturbefunde und Review-Runden verbrauchen dasselbe Kontingent.

1. **RED:** [red-first](../red-first/SKILL.md) weist vor dem Fix ein tatsächlich
   scheiterndes Verhalten nach. Bewahre die versiegelte Datei und Baseline-Identität.
   Verwende bei Review oder Recherche den Belegvertrag, ohne Änderungen zu erfinden.
   Bei absichtlicher Vertragsänderung bleibt das historische RED versiegelt; ergänze
   ein getrennt benanntes Nachfolger-Fixture und führe den vollständigen installierten
   Nachfolger-Satz aus.
2. **Build:** Implementiere die kleinste vollständige Änderung an der zuständigen
   Schnittstelle; aktualisiere betroffene Verbraucher und Kompatibilitätsflächen.
   Bewahre fremde Arbeit.
3. **Lint und Tests:** [sniper-testing](../sniper-testing/SKILL.md) leitet den Umfang
   von `base_sha` bis zum aktuellen Kandidaten einschließlich relevanter ausstehender
   Arbeit ab. Führe die geltenden Lint-, Formatprüf-, Typprüf- und Verhaltenstests
   des Repositories aus. Dokumentiere genaue Befehle, Revision, Ergebnisse sowie
   nicht verfügbare oder nicht anwendbare Prüfungen. Ein sauberer Arbeitsbaum
   löscht den bereits committeten Umfang nicht.
4. **Qualität:** [clean-code-gauntlet](../clean-code-gauntlet/SKILL.md) verwendet
   denselben Umfang und dasselbe Budget für gemessene Qualität, begrenzte isolierte
   Mutation und unabhängiges Review. Ergänze separate Tests für neue Lücken,
   ohne den versiegelten RED-Test umzuschreiben.
5. **Auf Belege reagieren:** Behebe einen belegten Befund und wiederhole nur
   betroffene Prüfungen. Identische wiederholte Fehler erfordern eine geänderte
   Hypothese oder Taktik. Sichere bei erschöpften Grenzen offene Arbeit; setze
   niemals das Budget zurück und senke niemals die Prüfanforderungen.

Ein Nur-Quelltext-Ergebnis schließt keine Live-Abnahme; halte Quell-, Review-,
veröffentlichtes, installiertes und Live-Ergebnis getrennt. Führe die vorgeschriebenen
gemeinsamen Landungsprüfungen des Repositories aus,
sobald der Kandidat feststeht. Melde die tatsächlichen Fähigkeiten dieses Hosts;
erfinde keine Tools, Tests oder Reviews.

## Das angeforderte Ergebnis abschließen

Führe autorisierte Paketierung, Commit, Veröffentlichung und Verifikation aus,
wenn sie Teil des Auftrags sind. Bereite bei tatsächlich erforderlicher externer
Freigabe zuerst das vollständige prüfbare Ergebnis vor. Informiere den Nutzer über
Befunde, aktuelle Handlung, Belege und den Ort der laufenden Arbeit; beachte seine Kadenz.

Unterscheide **angeforderte Aufgabe geliefert** vom Fähigkeitsstatus **PROVEN**
des Invarianten-Fundaments. Ein fertiger lokaler Patch oder Nur-Lese-Review bedeutet
kein Live-Deployment. Fehlende oder gescheiterte Pflichtprüfungen bleiben sichtbar:
Sichere **STILL-BUILDING** mit genauem Blocker, Restkontingent und nächster Handlung.
Gib im Nur-Lese-Modus das Paket in der Antwort oder einem bereits autorisierten
externen Aufgabeneintrag zurück; lege nicht stillschweigend ein Repository-Journal
oder eine Essence-Datei an.
