# Projektprioritaeten

Stand: 2026-12-31. Diese Seite enthaelt die einzige aktive
Arbeitsreihenfolge. Befunde und ihre Grenzen stehen im
[aktuellen Status](current_status.md) und im [Claim-Register](paper_claims.md).
Die [Forschungsroadmap](research_roadmap.md) haelt das langfristige Ziel fest:
eine gemeinsame Grundlage fuer Gravitation und Quantenmechanik.

Die bisherige Arbeitsfolge mit allen Detailbefunden bleibt im
[unveraenderlichen Archivstand](https://github.com/MemoryDynamics/Knoten/blob/bf7d69f833705a8da5986140f6439983d0d2c858/docs/status/project_priorities.md)
vollstaendig lesbar. Ihre Vorschlaege sind keine aktuellen
Auftraege oder Ausfuehrungsfreigaben.

## Arbeiten in Lernschritten

**Ein aktives Gate, ein Claim, eine Aenderung.** Vor dem Start stehen
im Gate: Claim und Geltungsbereich, kleinster nativer Vergleich,
genau eine neue Annahme oder Aenderung (oder keine bei einer
Validierung), Messgroesse, Gegenprobe, Grenze fuer Pass/Fail/unklar
und Abbruchbudget. Wenn kein Ausgang die naechste Entscheidung
aendert, bleibt das Gate zu. Ein Referenzmodell darf eine Kontrolle
liefern, aber keinen Lauf am Grundmodell ersetzen.

**Evidenz getrennt erfassen.** Ein Beweis gilt unter seinen Annahmen;
er bestaetigt noch nicht die Implementierung oder die Erreichbarkeit
seines Regimes. Neue dynamische Claims erst staerker einstufen, wenn
sie auch am unveraenderten nativen Update im deklarierten Regime
numerisch abgeglichen sind. Das ist noch keine empirische Bestaetigung
eines physikalischen Modells. Fixiere dazu Code-Stand, Parameter,
Rauschgesetz, Seeds, Messfenster, Toleranz und Fehlerauswertung vor
dem Lauf. Gemeinsame Zufallszahlen dienen dem gepaarten Vergleich;
unabhaengige Replikate bzw. zurueckgehaltene Seeds pruefen seine
Robustheit. Keine Auswahl guenstiger Seeds und kein Nachstellen der
Passgrenze. Zu wenig Praezision ist unklar, nicht negativ.

**Schritt, gelernt, naechster Schritt.** Beim Abschluss am Claim
genau einen Satz festhalten: Was wurde gelernt, was ist damit
ausgeschlossen oder offen, welche einzige Konsequenz folgt? Ein
technischer Abbruch lernt etwas ueber die Pipeline, nicht ueber die
Physik. Er bleibt sichtbar und reaktiviert keine verbrauchte Freigabe.
Nach etwa vier fachlich abgeschlossenen Gates (auch negative oder
fachlich unklare bei gueltigem Test) zuerst die Gates kuratieren:
Claim-Bezug und Aussagekraft pruefen, redundante oder ergebnisblinde
Folgeversuche streichen und erst dann das naechste Gate waehlen.
Technische Abbrueche zaehlen dabei nicht als fachliche Abschluesse.
Bei einem Widerspruch oder Richtungswechsel frueher kuratieren.
Zehn Zyklen sind mit jeweils **4/4** fachlich abgeschlossenen
Gates kuratiert. Die neue Runde steht bei **3/4**; derzeit
ist kein neuer Modelllauf geoeffnet.

Der [Autoresearch-Pilot](../../reports/project/meta/preregistration/receiver_balance_autoresearch_pilot_2026-12-15.md#ergebnis-des-piloten)
erprobt die begrenzte Auswahl einer reinen Auswertungsmethode:
fester Pruefer, alle Ergebnisse sichtbar, ein Holdout nach
festgeschriebener Wahl. Er aendert keine Modellregel, oeffnet
keinen Ziellauf und zaehlt nicht als fachliches Gate.

## Naechster Pruefpunkt

**[Gate I-TRANSPORT-01](../../reports/project/meta/preregistration/paper_i_critical_native_gate_2026-12-12.md#ergebnis-des-freigegebenen-aufrufs)
abgeschlossen (`pass`).** Freie Kontrolle und kritischer Vergleich
bestehen bei $d=1,H=2$ an beiden vorab gewaehlten Messzeiten. Der
fruehere technische Abbruch vor dem ersten Modellschritt zaehlt nicht.

**[Gate I-TRANSPORT-02](../../reports/project/meta/preregistration/paper_i_critical_native_gate_2d_2026-12-12.md#ergebnis-des-freigegebenen-aufrufs)
abgeschlossen (`pass`).** Bei sonst gleichen Modellparametern besteht
auch $d=2,H=2$ die freie Kontrolle und das dimensionsspezifische
Vorhersageband. Aus diesen Varianzen folgt kein eigenstaendiges Abbiegen.

**[Gate FIFO-DIRECTION-01](../../reports/project/meta/preregistration/fifo_native_transverse_gate_2026-12-14.md#ergebnis-des-freigegebenen-aufrufs)
abgeschlossen (`pass`).** Die bedingte Gegenreaktion tritt auch auf
nativ geschriebenen, verrauschten Historien auf; das ist kein Nachweis
eines eigenstaendigen Umlaufs.

**[Gate FIFO-FORMATION-01](../../reports/project/meta/preregistration/fifo_native_empty_formation_gate_2026-12-14.md#ergebnis-des-freigegebenen-aufrufs)
abgeschlossen (`pass`).** 8/8 Leerstarts schreiben selbst eine freie
L3-Umlaufspur und bestehen den Form- und Drehvergleich ueber ein
Fenster von mehr als einer vollen FIFO-Erneuerung; beide Drehsinne
sind vertreten. 8/8 gepaarte positive Kontrollen bestehen.
Das stuetzt einen Einzeltraeger, keinen Zwei-Traeger-Claim.

### Kuration nach vier Gates

| Befund | Behalten | Nicht als Folgegate wiederholen |
| --- | --- | --- |
| Transport 1D und 2D | Nativer Abgleich des kritischen Transportregimes als Paper-I-Kontrolle | Weitere Dimensionen ohne neue Transportvorhersage; kein Uebertrag auf L3 |
| Richtung | Dritter Speicherplatz im reinen Repulsionsmodell liefert bedingte Gegenreaktion | Horizontscan fuer rauschfreie geschlossene Bahnen bei strikter Repulsion |
| Formation | Festes L3-Regime erreicht ohne Anfangsspur einen selbst erneuerten Einzelumlauf | Mehr Einzelumlauf-Seeds, mehr Dimensionen oder andere Kernel nur zur Bestaetigung desselben Claims |

**[Gate FIFO-PAIR-BUDGET-01](../../reports/project/meta/preregistration/fifo_l3_shared_age_budget_2026-12-14.md#ergebnis-des-freigegebenen-archivabgleichs)
abgeschlossen (`allocation-obstruction-pass`).** Bei gleicher Uhr
bleiben auch unter idealer Zuteilung hoechstens 57.69 Prozent des
gemeinsamen lokalen L3-Antriebs. Kein Nachweis gegen neu entstehende
Paarformen, Aenderung der Zeitordnung oder starken Fremdantrieb.

**[Gate FIFO-PAIR-ECHO-01](../../reports/project/meta/preregistration/fifo_l3_expired_mark_echo_2026-12-14.md#ergebnis-des-freigegebenen-aufrufs)
abgeschlossen (`rigid-echo-counterexample-pass`).** Gleiche B-Besuche
und volle B-Erneuerung koennen trotzdem eine lage-/phasenverschobene
Rohantwort des Einzelumlaufs liefern, ohne dass A je erneuert wird.
Nach starrer Ausrichtung bleiben hoechstens 0.149 Prozent der
Rohantwort. Als explizite Gegenkontrolle behalten.

**[Gate FIFO-PAIR-FLIP-01](../../reports/project/meta/preregistration/fifo_alternating_pair_flip_obstruction_2026-12-14.md#ergebnis-des-freigegebenen-aufrufs)
abgeschlossen (`flip-obstruction-pass`).** Bei jedem endlichen
$H\ge4$ hat die lokale Verdopplung des Zweipunktwechsels bereits am
Resonanzpunkt eine wachsende Quermode; nativer Gaussabgleich 1.3545
pro Vier-Schreibschritt. Kein Scan dieses Zweigs.

**[Gate FIFO-PAIR-H3-01](../../reports/project/meta/preregistration/fifo_alternating_pair_three_slot_branch_2026-12-14.md#ergebnis-des-freigegebenen-aufrufs)
abgeschlossen (`one-sided-branch-pass`).** Nahe dem kollinearen
Drei-Platz-Flip spaltet nur ein Besuchsort auf. Bei festem
Resonanzwert existiert dieser Ast nicht; der fortgesetzte Ast ist
quer instabil (nativ 1.03178549 pro Vier-Schreibschritt).

### Kuration der Paar-Gates

| Befund | Weiterverwenden | Zurueckstellen |
| --- | --- | --- |
| Altersbudget | Lokalen Eigenantrieb gegen vermoegliche Schreibfolge bilanzieren | Zwei unveraenderte L3-Kopien durch Aufteilen einer Altersliste zusammensetzen |
| Echo | Gemeinsame Orts-/Phasenantwort als native Nullkontrolle | Rohantwort nach Erneuerung oder gleiche Besuchszeiten als Paarbeleg |
| Flip $H\ge4$ und Grenzfall $H=3$ | Analytische Stabilitaetstests vor Praeparationslaeufen | Weitere lokale Zwei-zu-Vier-Scans ohne neuen Mechanismus |

**[Gate ARCH-RECEIVER-CAL-01](../../reports/project/meta/preregistration/shared_memory_receiver_calibration_2026-12-14.md#ergebnis-des-freigegebenen-abgleichs)
abgeschlossen (`vacuum-calibration-obstruction-pass`).** Die
profilabgeglichene Sofortkontrolle hat eine andere Wellenfront;
gleiche einlaufende Feldspur transportiert auch unterschiedlich
viel Energie. Das gilt bereits ohne B, nicht erst beim Empfaenger.

**[Gate ARCH-RECEIVER-MOMENT-01](../../reports/project/meta/preregistration/shared_memory_receiver_moment_null_2026-12-14.md#ergebnis-des-freigegebenen-abgleichs)
abgeschlossen (`phase-moment-null-pass`).** Der abgeglichene
Puls ist fuer die bleibende lineare neutrale Phase des isolierten
B-Kerns eine Nullkontrolle. Ein direkt vorbereiteter Impuls
mit nichtverschwindendem Projektionsmoment ist davon zu trennen.

**[Gate ARCH-RECEIVER-BAND-01](../../reports/project/meta/preregistration/shared_memory_receiver_sidebands_2026-12-15.md#ergebnis-des-freigegebenen-abgleichs)
abgeschlossen (`sideband-bounds-pass`).** Das niedrige Band ist
eine Ein-Kanal-Nullkontrolle der idealen quadratischen Streubilanz;
das hoehere Band erlaubt in beiden Modellen einen zweiten,
negativfrequenten Kanal. Keine Konversion ist nachgewiesen.

**[Gate ARCH-RECEIVER-PROFILE-01](../../reports/project/meta/preregistration/shared_memory_receiver_profile_2026-12-15.md#technischer-abschluss-des-ersten-aufrufs):**
technisch unentschieden: Knotenlimit in der feineren adaptiven
Sensitivitaet; kein Vorzeichen von $Q'$ festgestellt. Zaehlt
nicht als fachlicher Abschluss. Kein Streuversuch.

**[Gate ARCH-RECEIVER-PROFILE-02](../../reports/project/meta/preregistration/shared_memory_receiver_profile_fixed_grid_2026-12-15.md#ergebnis-des-freigegebenen-abgleichs)
abgeschlossen (`both-negative-slope`).** Der gemeinsame Profilpunkt
besteht die numerische Festladungspruefung in beiden Modellen.
Der erste technische Abbruch zaehlt nicht als fachliches Gate.

### Kuration der Architektur-Gates

| Befund | Weiterverwenden | Nicht wiederholen |
| --- | --- | --- |
| Kalibrierung | Sender-ohne-B und separater Abgleich des einlaufenden Energieflusses | Aus Ankunftszeit oder gleicher Feldspur eine B-Antwort ableiten |
| Pulsmomente | Lineare neutrale Phase als Nullkontrolle am isolierten Kern | Ein nichtresonantes lineares Phasenecho als Zielgroesse |
| Seitenbaender | Niedriges Nullband und hoehere Zwei-Kanal-Testwahl | Weitere homogene Frequenz- oder Parameterscans |
| Gemeinsames Profil | Isolierter Kern am festen $z_0$ als Formkontrolle beider Modelle | Weiteres Tuning des Referenzkerns ohne neue Frage |

**[Gate ARCH-RECEIVER-SCATTER-01](../../reports/project/meta/preregistration/shared_memory_receiver_scattering_2026-12-15.md#ergebnis-des-registrierten-laufs)**
abgeschlossen (`no-resolved-model-contrast`). Der radiale Vergleich
bei gleichem einlaufendem Energiefluss bestaetigt die Ein-Kanal-Kontrolle.
Am festen offenen Punkt bleibt die Differenz der Konversionen
$8.25\cdot10^{-8}$ statt mindestens $10^{-3}$. Die separate Auslese
bestaetigt den Fernfluss. Keine Frequenzsuche als Folgegate.

**[Entwurfspruefung Pulsnachlauf](../../reports/reference/shared_memory_receiver_pulse_feasibility_2026-12-15.md):**
Lokale Ladungs- und Energiebilanzen samt endlichem Randterm sind
definierbar. Der gemessene Streukontrast liefert aber keine belastbare
Zielgroesse fuer einen endlichen Empfaengerlauf. Kein Lauf, kein
weiterer Gate-Zaehler.

**[Gate ARCH-RECEIVER-WRITE-01](../../reports/project/meta/preregistration/shared_memory_receiver_exterior_write_2026-12-15.md#ergebnis-des-registrierten-laufs)**
abgeschlossen (`vacuum-exterior-write-pass`). Reine Aussenpraeparation
erzeugt am Umschaltpunkt eine lokale Speicherspur bei sichtbarer
Restnorm $5.73\cdot10^{-10}$. Die spaetere sichtbare Antwort liegt
innerhalb des Kausalgebiets des zuvor beschriebenen Volumens.
Nur Vakuum, kein rotierender Kern und kein nativer FIFO.

**[Gate ARCH-RECEIVER-CORE-WRITE-01](../../reports/project/meta/preregistration/shared_memory_receiver_core_write_2026-12-23.md#ergebnis-des-registrierten-laufs)**
abgeschlossen (`fixed-exterior-cut-rejected`). Die feste neutrale
Vorlage hat rueckwaerts bei $t=-1024$ noch $0.612$ Mindestnorm in
$r\le120$; der Aussenstart verfehlt damit den Vertrag. Das sperrt den
Vorwaertslauf, nicht alle denkbaren Aussenpraeparationen.

**[Gate ARCH-RECEIVER-BOUND-01](../../reports/project/meta/preregistration/shared_memory_receiver_bound_modes_2026-12-23.md#ergebnis-des-registrierten-laufs)**
abgeschlossen (`no-resolved-bound-overlap-in-inset`). Beide
Gitter liefern null Moden. Eine getrennte analytische untere
Schranke schliesst radiale gebundene Moden in der gesamten
breiten gemeinsamen Luecke aus. Die Ursache des Innenrests
aus Core-Write ist damit nicht identifiziert.

### Kuration der letzten vier Empfaengergates

| Befund | Weiterverwenden | Zurueckstellen |
| --- | --- | --- |
| Fester Streuvergleich | Flussnormierung und Vakuum-/Sofortkontrolle | Frequenzsuche zur Vergroesserung desselben Effekts |
| Aussenstart im Vakuum | Gleiche sichtbare Cauchy-Daten und spaetere kausale Auslese als Positivkontrolle | Vakuumantwort als Empfaenger- oder FIFO-Nachweis |
| Aussenstart am Kern | Harte Innenrestschranke vor einem Vorwaertslauf | Laengere Laufzeit oder anderer Aussenschnitt fuer dieselbe Vorlage |
| Breite Luecke | Expliziter Modenausschluss | Spektralsuche in derselben Luecke oder langsame Strahlung als ungetestete Erklaerung ausgeben |

**[Entwurfspruefung am nativen FIFO](../../reports/reference/fifo_native_write_visibility_2026-12-23.md):**
Die auslaufende Echo-Marke ist im Einzelversuch mit frischer
Innovation selbst ideal nur zu 50.002 Prozent zuzuordnen. Der
aus echt aufeinanderfolgenden lokalen Writes bestimmte Drehsinn
ist in den archivierten Einzelumlaeufen nach Erneuerung lesbar
und invariant gegen eine starre Lageaenderung. Kein Paarnachweis,
kein neuer Lauf und kein weiterer Gate-Zaehler.

**[Gate FIFO-TWO-TURN-CLOCK-01](../../reports/project/meta/preregistration/fifo_native_two_turn_clock_2026-12-23.md#ergebnis-des-registrierten-aufrufs)**
abgeschlossen (`fixed-clock-tube-excluded-at-eight-sigma`). Zwei
volle L3-Umlaufbloecke mit Uebergaengen passen auf eine Uhr,
aber die integrierte native Drift verfehlt in allen vier
Vorzeichenpaaren bereits die inneren Boegen. Die notwendige
Innovation bleibt auch bei vier Sehnen Schlauchradius ueber
160 Standardabweichungen. Kein Paarsimulationslauf.

**[Entwurfspruefung zum gemeinsamen Bilanzport](../../reports/reference/fifo_pair_translation_balance_2026-12-23.md):**
Der direkte Zwei-Schreiber-Read balanciert bei starren Formen
nur fuer passend gespiegelte Quellen. Der statisch ausgeglichene
Vergleich hat dieselbe relative Ein-Schritt-Antwort im Archiv,
aber keine gemeinsame Drift. Kein neuer Lauf und kein Gate-Zaehler;
der reine Relativreadout ist kein Abschlusskriterium.

**[Gate REF-CARRIER-HANDOFF-02](../../reports/project/meta/preregistration/fifo_clocked_carrier_handoff_prepared_tail_2026-12-23.md#ergebnis-des-registrierten-aufrufs)**
abgeschlossen (`balanced-reference-two-b-writes`). A-seitige
Impulsvariation bei identischem B liefert zwei genaue B-Writes,
vollen B-Austausch, inneren Kontrast $\pi/2$ und Rueckimpuls
$1/2$ bei gemeinsamer Energie-/Impulsbilanz. Der
[erste inkonsistente Vertrag](../../reports/project/meta/preregistration/fifo_clocked_carrier_handoff_2026-12-23.md#technischer-abschluss-des-ersten-aufrufs)
zaehlt nicht. Nur eine vorbereitete klassische Positivkontrolle.

**[Gate REF-CARRIER-RETURN-01](../../reports/project/meta/preregistration/fifo_clocked_carrier_return_2026-12-23.md#ergebnis-des-registrierten-aufrufs)**
abgeschlossen (festgelegte Rueckkehr verfehlt). Vor dem zweiten
A-Write verfehlt der Traeger B beim dritten Schnitt um 4.93 bzw.
5.60. Bereits der zweite B-Kopierfehler haengt in erster Ordnung
vom alten Impuls ab. Keine Wiederholung mit nachgestellten Uhren.

**[Gate FIFO-HIDDEN-FEEDBACK-01](../../reports/project/meta/preregistration/fifo_hidden_feedback_2026-12-26.md#ergebnis-des-registrierten-aufrufs)**
abgeschlossen (verzoegerte Rueckwirkung vorhergesagt). Bei
bekannter Gaussrepulsion und $H=3$ reichen fuenf sichtbare
Positionen zur Vorhersage in zwei vorbereiteten Faellen. Ein
Abspielen nur der verborgenen Bewegung reproduziert den ersten
sichtbaren Write nach Auslenkung exakt, verfehlt den zweiten
in beiden Faellen. Kein Nachweis eines weiteren Traegers.

### Kuration von Takt, Uebergabe und Rueckwirkung

| Befund | Behalten | Nicht erneut verfolgen |
| --- | --- | --- |
| Zwei L3-Bloecke | Integrierte Drift gegen verlangte Bahn pruefen | Zwei Einzelumlaeufe nach Taktplan zu einem Paar erklaeren |
| Endliche Referenzuebergabe | Antwort nach Erneuerung mit Kosten des alten Eintrags und Rueckimpuls | Energieerhaltung als Nachweis wiederholter Uebergabe |
| Fehlende Rueckkehr | Naechstes Ereignis aus der fortgesetzten Bahn bestimmen | Rotoren oder Register zum Schliessen des Zyklus neu setzen |
| Verdeckte Koordinaten | Passive Gleichheit und sichtbare Direktantwort in der Abspielkontrolle erhalten | Gesamtantwort als isolierten Rueckwirkungseffekt ausgeben oder das Kurzfenster auf L3 uebertragen |

**[Gate REF-WINDOW-01](../../reports/project/meta/preregistration/shared_memory_response_window_2026-12-26.md#ergebnis-des-registrierten-aufrufs)**
abgeschlossen (getrennte Antwortprognosen). Zweimal acht gerundete
sichtbare Ortswerte genuegen in der linearen Referenz fuer die
Antwortbaender einer dritten Fouriermode. Deren Abstand uebersteigt
die groessere Breite um den Faktor 24. Eine einzelne Linie wird
abgelehnt. Keine Identifikation aus passiven Daten allein.

**[Gate REF-LOCAL-01](../../reports/project/meta/preregistration/shared_memory_local_transfer_2026-12-26.md#ergebnis-des-registrierten-aufrufs)**
abgeschlossen (lokale Antwort getrennt). Zwei disjunkte Messvolumen
liefern im linearen Vakuum den vorhergesagten Abspielkontrast.
Zwei Zeitgewichtungen desselben Impulses schliessen auch einen
festen nichtnegativen Rueckstellterm bei gleicher Geschwindigkeit
und Normierung aus. Weder zwei Traeger noch eine Feldherleitung.

**[Gate FIFO-ALIAS-01](../../reports/project/meta/preregistration/fifo_pair_readout_alias_2026-12-26.md#ergebnis-des-registrierten-aufrufs)**
abgeschlossen. Bei exakt gleicher Grundmode an jedem zweiten Schritt
und bekannten Startslots bleibt die Mehrdeutigkeit bei $2k$ auf
allen 16 L3-Spuren unter 0.793 Prozent einer frischen Schwankung
($|k|=1$). Die Schranke gilt nicht fuer ungenaue Messwerte.

**[Gate FIFO-OVERLAP-01](../../reports/project/meta/preregistration/fifo_two_write_overlap_2026-12-27.md#ergebnis-des-registrierten-aufrufs)**
abgeschlossen. Bei endlicher Toleranz reichen zwei zeitversetzte
Aenderungen auf jeder der 8+8 Einzelspuren fuer einen scheinbar
getrennten Kanal. Die Dichtepruefung schliesst die Rueckwirkung
bis zum Ausscheiden beider Eintraege ein. Kein unabhaengiges Feld.

### Kuration von Feldantwort und Modenvergleich

| Befund | Behalten | Nicht weiterverfolgen |
|---|---|---|
| REF-WINDOW-01 | Eingriff trennt passiv gleiche Signale | Mehr Spektrallinien als Nachweis eines aktiven Speichers |
| REF-LOCAL-01 | Raeumliche Trennung und gemeinsame Antwortprognose | Aus der gesetzten Feldgleichung eine FIFO-Herleitung machen |
| FIFO-ALIAS-01 | Exakte komplexe Reads, bekannte Startslots und Aufloesung trennen | Weitere Suche nach Richtung, Wellenzahl oder Lesetakt |
| FIFO-OVERLAP-01 | Gegenbahnen unter derselben Regel einschliesslich aller Folgekosten pruefen | Aus einer Schwellenueberschreitung einen zweiten Freiheitsgrad ableiten |

**[Gate FIFO-ORDER-01](../../reports/project/meta/preregistration/fifo_three_input_readout_2026-12-27.md#ergebnis-des-registrierten-aufrufs)**
abgeschlossen. Bereits zwei direkt gelesene alte Positionen erlauben
[perfekte Paritaet](../../reports/reference/fifo_local_setting_access_2026-12-27.md).
Bei drei getrennt praeparierten Eingaben ist das Inkrementquadrat
im ersten Schritt rein paarweise, beim zweiten nicht mehr. Die
Kontrolle mit festgehaltenem Lesepunkt bleibt paarweise. Damit
scheidet die allgemeine Identifikation dieses Quadrats mit dem
Intensitaetsgesetz getrennter linearer Amplituden aus.

**[Gate FIFO-BACKGROUND-01](../../reports/project/meta/preregistration/fifo_matched_drive_2026-12-27.md#ergebnis-des-registrierten-aufrufs)**
abgeschlossen. Bei gleichen Anfangskraeften wechseln mit den
sechs Phasen die Vorzeichen, aber jedes Gegenphasenpaar
behaelt den vorhergesagten negativen Rest. Der deterministische
Verlauf war ein vorgegebener Eingang, keine Rauschquelle aus Memory.

**[Gate FIFO-ADDRESS-01](../../reports/project/meta/preregistration/fifo_hidden_address_2026-12-27.md#ergebnis-des-registrierten-aufrufs)**
abgeschlossen. Bei einer einzigen verborgenen Raumrichtung und
festen verborgenen Laengen gibt es zwei relative Orientierungen.
Selbst ohne ihre Zuordnung zu kennen, passen die sichtbaren
Antwortmengen nicht zu einem gemeinsamen additiven Abspielen.

**[Gate FIFO-ANGLE-01](../../reports/project/meta/preregistration/fifo_hidden_angle_2026-12-27.md#ergebnis-des-registrierten-aufrufs)**
abgeschlossen. Bei freien Winkeln passen alle vier Wertebereiche
gleichzeitig zu einem additiven Hintergrund. Die Winkelkontrollen
pruefen die Formel, der Intervallschluss deckt alle Winkel ab.
Verteilungen und gemeinsam vorbereitete Antworten koennen abweichen.

### Kuration von Anregung und verborgener Bewegung

| Befund | Behalten | Nicht weiterverfolgen |
|---|---|---|
| FIFO-ORDER-01 | Bewegung des Leseorts kontrollieren | Inkrementquadrat generell als Intensitaet linearer Amplituden deuten |
| FIFO-BACKGROUND-01 | Gleiche Anfangskraft und getrennte Gegenphasen | Einen periodischen Eingang als selbsterzeugtes Rauschen ausgeben |
| FIFO-ADDRESS-01 | Vollstaendige Antwortmengen und alle Zuordnungen | Von verborgener Rueckwirkung auf einen zweiten Traeger schliessen |
| FIFO-ANGLE-01 | Wertebereich, Verteilung und gemeinsame Praeparation trennen | Die zwei binaeren Endlagen fuer beliebige Dimensionen benutzen |

Die [Abklinggrenze](../../reports/reference/fifo_orientation_and_motion_2026-12-27.md)
schliesst den kleinen rauschfreien $H=4$-Test als dauerhafte
Fluktuationsquelle aus. Keine weiteren Winkelscans. Die
Isotropierechnung ist eine analytische Aussage ueber festgelegte
Praeparationen, kein ermitteltes Gesetz ihrer Entstehung.

**[Gate FIFO-CLOCK-01](../../reports/project/meta/preregistration/fifo_l3_switch_off_2026-12-27.md#ergebnis-des-registrierten-aufrufs)**
abgeschlossen. Nach der Formation und Abschalten der Innovationen
bleiben 8/8 L3-Umlaeufe in Bewegung. Zwei sichtbare Inkremente
mit der bekannten Frequenz sagen einen weiteren vollen Austausch
voraus. Alle acht weiter angeregten Kontrollen verfehlen diese
Vorhersage auf der Skala eines frischen Impulses.

**[Gate FIFO-RETURN-01](../../reports/project/meta/preregistration/fifo_l3_projected_return_2026-12-28.md#ergebnis-des-registrierten-aufrufs)**
abgeschlossen. Bei 8/8 L3-Einzelumlaeufen trennt die zweite
sichtbare Antwort den aktiven Kopf von der passiv identischen
Wiedergabe. Die Antwort ist aus zwei sichtbaren Inkrementen und
der bekannten Kreisgeometrie vorhersagbar.

**[Gate REF-L3-SYNC-01](../../reports/project/meta/preregistration/fifo_l3_shared_mean_2026-12-28.md#ergebnis-des-registrierten-aufrufs)**
abgeschlossen. Bei gemeinsamer mittlerer Speicherdichte ist die
lineare Abstandsdynamik um Gleichlauf unabhaengig von der Zahl
der Schreiber. Auf beiden Spuren wuchs der Abstand im Paarvergleich
ueber einen Austausch stark. Das ist eine klassische Referenz.

**[Gate REF-L3-PHASE-01](../../reports/project/meta/preregistration/fifo_l3_phase_mean_2026-12-28.md#ergebnis-des-registrierten-aufrufs)**
abgeschlossen. Fuer gedrehte Kopien derselben kreisnahen Spur
kostet jede Phasenstreuung mittleren Vortrieb. Bei 32/32 Vergleichen
liegt der Verlust ueber der Schranke. Weder Bindungs- noch Quantentest.

### Kuration von Einzeluhr und Kollektiv

| Gate | Behalten | Streichen |
|---|---|---|
| FIFO-CLOCK-01 | Zufall bei Bildung und Fortsetzung trennen | Eine fortlaufende Uhr als Rauschquelle zaehlen |
| FIFO-RETURN-01 | Eingriff gegen passive Wiedergabe einer Einzelspur | Aus Rueckwirkung die Zahl der Quellen ablesen |
| REF-L3-SYNC-01 | Abstand und gemeinsame Bewegung getrennt messen | Gleiche Kopien bei fester Gesamtstaerke hochzaehlen |
| REF-L3-PHASE-01 | Gleiche erste Winkelmode gegen verschiedene Verteilungen | Weitere Polygonlaeufe fuer unveraenderten Einzelvortrieb |

**[Gate FIFO-READ-01](../../reports/project/meta/preregistration/fifo_l3_two_reads_2026-12-28.md#ergebnis-des-registrierten-aufrufs)**
abgeschlossen. Bei 16/16 Verlaeufen sind die beiden Ortswerte
gleichzeitig negativ und nach einem halben Umlauf positiv
korreliert. Das ist keine Detektion eines einzelnen Quants.
Die [gemeinsame Grenze fuer Interferenz und Koinzidenz](../../reports/reference/fifo_coherence_coincidence_2026-12-28.md)
verlangt dieselbe Praeparation und dieselben Armbeitraege fuer beide
Messungen. Kein Quantengate ohne begruendete Auslese.

**[Gate FIFO-WORK-01](../../reports/project/meta/preregistration/fifo_l3_cyclic_work_2026-12-28.md#ergebnis-des-registrierten-aufrufs)**
abgeschlossen. Bei L3 ersetzt das Schreiben nahezu den gesamten
Abfall des Lesepotentials. Am Kopfanschluss ist die zugefuehrte
Arbeit im geschlossenen Weg negativ. Fuer die untersuchte
Kernelklasse ist $g=1$ zugleich Passivitaetsgrenze und Schwelle
gleichfoermiger Eigenbewegung. Bei passiven Koepfen und rein
passiver Kopplung endlicher Anfangsenergie klingen die Schritte ab.

**[Gate FIFO-BRAKE-01](../../reports/project/meta/preregistration/fifo_l3_brake_2026-12-28.md#ergebnis-des-registrierten-aufrufs)**
abgeschlossen. Bei $G=1.01$ liegen alle acht Endhistorien
nachweislich im gerichteten Bereich: Die Bewegung haelt an,
die raeumliche Schleife nicht. Bei $G=0.5$ klingt die Bewegung ab.

**[Gate FIFO-BRAKE-02](../../reports/project/meta/preregistration/fifo_l3_critical_brake_2026-12-30.md#ergebnis-des-registrierten-aufrufs)**
abgeschlossen. Bei $G=1$ bestehen 8/8 Endhistorien den exakten
Bereichstest. Bei mathematisch kritischer Fortsetzung nimmt die
Leistung wie $1/n$ ab, die gesamte Lastarbeit waechst logarithmisch.

### Kuration von Auslese und Arbeit

| Gate | Behalten | Streichen |
|---|---|---|
| FIFO-READ-01 | Gleiche Praeparation und identische Auslese als Voraussetzung | Negative Ortskorrelation als Quantennachweis |
| FIFO-WORK-01 | Hin- und Rueckweg samt vollstaendigem Speicher schliessen | Abfall des Lesepotentials als verfuegbare Energie zaehlen |
| FIFO-BRAKE-01 | Gerichtete Bewegung von Bindung trennen | Positive Lastarbeit als Evidenz fuer einen stabilen Knoten |
| FIFO-BRAKE-02 | Leistung, Gesamtarbeit und Richtungsinformation getrennt auswerten | Weitere Bremsstaerken scannen oder aus dem Entfernungsexponenten auf Zufall schliessen |

Die [kritische Kopfantwort](../../reports/reference/fifo_critical_head_inertia_2026-12-30.md)
liefert analytisch denselben Faktor $B/a$ in der projizierten
Impulsantwort, im Arbeitsbedarf einer langsamen Rampe und in der
schwachen Kraftgleichung. Die freie Bahn bestimmt $a$ nicht.

**[Gate FIFO-INERTIA-01](../../reports/project/meta/preregistration/fifo_critical_impulse_work_2026-12-30.md#ergebnis-des-registrierten-aufrufs)**
abgeschlossen. Fuer beide Kraftanschluesse stimmt der symmetrische
Arbeitsschaetzer auf der feineren Rampe bis auf 0.038 Prozent
mit der spaeten Impulsmessung ueberein. Ohne Probe ist die Bewegung
dieselbe, mit Probe unterscheiden sich die Koeffizienten um Faktor 9.12.

**[Gate REF-PAIR-INERTIA-01](../../reports/project/meta/preregistration/fifo_critical_pair_balance_2026-12-30.md#ergebnis-des-registrierten-aufrufs)**
abgeschlossen. Beim ungleichen Paar traegt $B_i W_i$ die langsame
Bilanz. Der feinere Impulsfehler betraegt 0.0051 Prozent, mit
der Quellstaerke allein 1.96 Prozent und mit der Einzelprobe
50.33 Prozent. Keine absolute Masse, kein universeller freier Fall.

**[Gate REF-BLOCK-01](../../reports/project/meta/preregistration/fifo_source_blocks_2026-12-31.md#ergebnis-des-registrierten-aufrufs)**
abgeschlossen. Bei 64 B-Quellen sinkt die Streuung der Endantwort
um den Faktor 7.97, wenn die Startzeichen unabhaengig statt gemeinsam
sind. Die Belegung ist aus dem ersten Schritt exakt erschliessbar.

**[Gate REF-ASSIGN-01](../../reports/project/meta/preregistration/fifo_hidden_assignment_2026-12-31.md#ergebnis-des-registrierten-aufrufs)**
abgeschlossen. Gleiche Alterswolken, gleicher erster Leserschritt,
entgegengesetzte zweite und spaete Antwort. Die Zuordnung alter
Marken aendert hier die lokale Streuung projizierter Geschwindigkeiten.

### Kuration von Kraft und Mehrquellenfeld

| Gate | Behalten | Streichen |
|---|---|---|
| FIFO-INERTIA-01 | Impuls und Arbeit am selben Anschluss vergleichen | Aus freier Bewegung eine absolute Masse ablesen |
| REF-PAIR-INERTIA-01 | Gegenimpuls und Energie getrennt pruefen | Langsame Bilanz als exakte Erhaltung oder universellen freien Fall deuten |
| REF-BLOCK-01 | Zahl unabhaengiger Quellen und zeitliche Vorhersagbarkeit trennen | Mehr Kopien ohne neue Korrelationshypothese |
| REF-ASSIGN-01 | Bei gleichen Ortsfeldern die lokale Geschwindigkeitsverteilung kontrollieren | Verborgene Zuordnung als neue Innovation oder Quantenphase deuten |

**[Gate REF-SHIFT-01](../../reports/project/meta/preregistration/fifo_critical_initial_shift_2026-12-31.md#ergebnis-des-registrierten-aufrufs)**
abgeschlossen. Bei gleicher projizierter Geschwindigkeitsverteilung
erklaert der korrigierte Startort den fuehrenden Kontrast. Der
normierte maximale Fehler schrumpft von 4.61 auf 1.16 Prozent.

**[Gate REF-FLUX-01](../../reports/project/meta/preregistration/fifo_transverse_momentum_2026-12-31.md#ergebnis-des-registrierten-aufrufs)**
abgeschlossen. Bei 1850 Koepfen machen Gegenstroeme den Zug
schwaecher. Die [analytische Grenze](../../reports/reference/fifo_collective_momentum_gap_2026-12-31.md)
schliesst fuer die gepruefte langsame Auslese einen universellen
Schroedinger-Poisson-Abschluss aus. Kein allgemeiner Ausschluss
anderer Gedaechtnis- oder Feldzustaende.

**[Gate REF-DENSITY-01](../../reports/project/meta/preregistration/fifo_three_time_density_gate_2026-12-31.md#ergebnis-des-registrierten-aufrufs)**
abgeschlossen. Drei Dichtewerte genuegen ohne Wahl des Stroms.
Bei 200 Schreibern erreicht selbst die guenstigste positive
Altersauslese 10.69 Prozent des Betrags der freien
Referenzkruemmung. [Gleiche Vervielfachung](../../reports/reference/fifo_three_time_density_2026-12-31.md#5-endliches-beispiel-reicht-beliebig-haeufiges-kopieren)
schliesst die Luecke bei fester Gesamtlesestaerke nicht.

**Naechster Pruefpunkt, kein Lauf:** Bleibt beim selben
Kaltstart die Bewegung der Speicherorte auch dann zu klein,
wenn die Speicherdauer auf der langsamen Zeitskala endlich
bleibt ($H\delta$ fest statt $H$ fest)? Bei gleicher Gesamtmasse
der Gewichte und kritischer Eigenkopplung zuerst die Reichweite
aller Marken direkt abschaetzen, ohne eine kurzzeitige
Stromprojektion vorauszusetzen. Keine Masken- oder Kopfzahlsuche.
Nach dem naechsten fachlichen Gate zuerst kuratieren.

Die dichte Mittelung ist eine Referenzannahme und keine Herleitung
aus einer einzigen Spur.
[Referenz und nativer Pfad](architecture_decision.md#entscheidung-nach-den-paar-gates)
bleiben getrennt; die Herkunft der Fluktuationen ist offen.

**Was wir aus den Umwegen behalten.** Eine Zwei-Peak-Spur ist noch
kein Paar: Der Ringbefund trennt Auslesekoordinaten, aber nicht die
lokale Erneuerung. Ein fehlerhafter P5-D-Ergebnisweg entscheidet
keine Physik. Die nativen 1D- und 2D-Transportabgleiche betreffen
jeweils ein festes Regime; weitergehende Transportsaetze und Aussagen
zur Knotenbildung werden durch diese Transportgates nicht gestuetzt.
Kein Wechsel in Feld- oder Vektormodellvarianten aus diesen Gates.

## Eine Liste

Die folgenden Befunde und Aufgaben bleiben erhalten. Sie oeffnen
kein weiteres Gate neben dem oben genannten Pruefpunkt.

1. **Den Paartest als Grenze des bisherigen Ansatzes festhalten.**
   A und B muessen getrennt praeparierbar und ueber dasselbe Messfenster
   als Traeger erkennbar sein. Bei gleicher B-Praeparation muss die Regel
   eine A-auf-B-Antwort vorhersagen, die weder durch blosse Besuche des
   Schreibers noch durch eine einzige gemeinsame Musterkoordinate
   erklaert wird. Zwei unabhaengige Kopien und gleicher Transport ohne
   Memory-Kraft bleiben Kontrollen. Keine Forderung nach unbegrenzter
   Lebensdauer oder nach gleichzeitigem Schreiben in jedem Schritt.

   Der [alternierende Ein-Schreiber-FIFO](https://github.com/MemoryDynamics/Knoten/blob/42041d274989cce06af0b957cfa2c35f6d929a42/reports/reference/fifo_finite_alternating_pair_2026-12-03.md)
   liefert stabile Ortswechsel und eine kraftabhaengige B-Antwort gegen
   den Transportvergleich. Die bleibende Laengsantwort ist aber die
   Verschiebung der gemeinsamen Bahn; beide Orte bleiben Besuchsorte
   desselben Kopfes. Der [Ringkandidat](https://github.com/MemoryDynamics/Knoten/blob/42041d274989cce06af0b957cfa2c35f6d929a42/reports/reference/fifo_two_coordinate_ring_response_2026-12-03.md)
   hat tatsaechlich zwei lokal praeparierbare Antworten im Messfenster.
   Seine relative Koordinate relaxiert, was allein kein Ausschlussgrund
   waere. Aber die [Ankunftsverteilung des Kopfes](https://github.com/MemoryDynamics/Knoten/blob/42041d274989cce06af0b957cfa2c35f6d929a42/reports/reference/fifo_two_peak_detection_2026-12-02.md#ergebnis-fuer-endliches-fifo)
   bleibt der erklaerende Kanal, und der Traegertransfer aus dem
   vorgegebenen Ring ist nicht gezeigt. Der [freie 3D-Kreis](https://github.com/MemoryDynamics/Knoten/blob/42041d274989cce06af0b957cfa2c35f6d929a42/reports/reference/fifo_free_circle_continuum_2026-12-03.md)
   ist im rauschfreien Grenzfall ein strukturierter Einzeltraeger,
   keine Paarherleitung. Ein [geteiltes Readout](https://github.com/MemoryDynamics/Knoten/blob/42041d274989cce06af0b957cfa2c35f6d929a42/reports/reference/fifo_shared_read_circle_pair_2026-12-06.md)
   setzt den zweiten Schreiber und die Kreuzkopplung bereits ein.

   **Entscheidung:** Kein bisheriger Kandidat besteht alle Teile des
   Tests. Orts-, Rohspur- und Ringreadouts nicht weiter auf Paarbildung
   durchsuchen. Die [ausfuehrliche Befundkette](https://github.com/MemoryDynamics/Knoten/blob/42041d274989cce06af0b957cfa2c35f6d929a42/docs/status/project_priorities.md#eine-liste)
   bleibt erhalten. Das ist kein allgemeiner Ausschluss fuer nahe oder
   nichtlokale Traeger oder einen anders kontrollierten Grenzwert.
   Die [mobile Reichweitengrenze](../../reports/reference/fifo_mobile_pair_separation_2026-12-12.md)
   schliesst aber bei festen lokalen Readouts den weit getrennten
   Paargrenzfall auch fuer mitwandernde, nachtraeglich bestimmte Zentren aus.
   Wiederoeffnung nur mit einer konkret abgeleiteten zusaetzlichen
   Traegerkoordinate, deren Kopplung nicht durch die bisherigen
   Kontrollen erklaert wird. Zwei
   [selektiv auslesbare orientierte Anteile](../../reports/reference/fifo_oriented_local_addresses_2026-12-11.md)
   sind in einer vorbereiteten Spur moeglich. Ohne lokale Erneuerung
   belegt das keine eigenstaendigen Traeger, und die direkte
   Fernkopplung nimmt mit dem Abstand ab. Eine
   [exakte Vorhersage aller lokalen Writes](../../reports/reference/fifo_local_prediction_identifiability_2026-12-07.md)
   ist im verrauschten endlichen FIFO keine lokale Verdichtung:
   Sie benoetigt im Allgemeinen fast die gesamte Historie. Dieser
   Ausschluss trifft nicht approximative kollektive Variablen.
   Ein autonomes Feld, gemeinsames Schreiben
   oder ein postulierter dynamischer Kernel erfordert eine neue
   [Architekturentscheidung](architecture_decision.md). Der
   [Test auf raeumliche Vervielfachung](../../reports/reference/fifo_local_response_budget_2026-12-11.md)
   fordert dabei eine feste lokale Antwort auch bei wachsender
   Systemgroesse. Ein nur zeitlich wechselnder Kernel mit beschraenktem
   integriertem Kraftbudget kann das fuer eine feste Dichte lokaler
   Antworten nicht leisten. Als Referenz
   fuer echte Paarbindung durch gemeinsames Wellengedachtnis dienen
   [die Walking-Droplet-Experimente](https://journals.aps.org/prfluids/abstract/10.1103/PhysRevFluids.3.013604):
   Das physische, angetriebene Medium ist dort bereits vorhanden.
   Wasserstoff bleibt der spaetere Zielbenchmark; Referenztheorie und
   Emergenznachweis bleiben getrennt.

2. **Paper I unabhaengig abschliessen.**
   Die [technisch gepruefte Baseline](https://github.com/MemoryDynamics/Knoten/blob/bf7d69f833705a8da5986140f6439983d0d2c858/paper/paper_i/manuscript/README.md)
   berichtet beobachtungsgleiche lineare Relaxation. Sie benoetigt
   weder Paarwechselwirkung noch FIFO-Formation. Fuer eine PRE-Einreichung
   muss ein eigenstaendiger Beitrag gegen die nahe Literatur begruendet
   werden; die lineare Euler-Referenz ist nach Parameterzuordnung schon
   bei Aging enthalten. Zur fachlichen Sichtung steht zuerst der
   [nichtlineare Diffusionsgrenzwert](https://github.com/MemoryDynamics/Knoten/blob/codex/paper-i-finalization/paper/paper_i/research/transport_scope_2026-12-01.md)
   vom leeren Start und bei wachsendem Horizont an. Kein
   Einreichungsentscheid ohne Beweis- und Beitragspruefung. Keine weiteren Radiuslaeufe,
   solange sie die Neuheitsfrage nicht entscheiden.

3. **Referenzarbeit begrenzen und nur entscheidende offene Gates oeffnen.**
   FIFO-Existenz, lokale Stabilitaet und endliche Formation bleiben
   ein eigenstaendiger Paper-Ast. G4 und G5 liefern begrenzte Befunde,
   keinen vollstaendigen Horizonttransfer. Rotor-, Feld- und
   Teilchenbenchmarks dokumentieren Vergleichsfaelle und Gegenbeispiele.
   Vertiefung nur, wenn sie eine konkrete Entscheidung aus 1 oder 2
   beeinflusst. Kein automatischer Versuch 4 und keine Uebertragung
   einer alten Lease.

## Freigabestand

Eingefroren bleiben `p4rs-anchor-scale-transfer-pass`,
`n0-noise-stability-window-bracketed-reviewed-pass` und
`p5d-mutual-center-design-identifiable`.
**P5-D Versuch 3 technisch inconclusive: Pipeline geschlossen**;
die **Attempt-3-Lease ist verbraucht**. Die spaetere
Infrastrukturkorrektur ist keine Paar-Evidenz. Ein etwaiger neuer Ziellauf
braucht ein eigenes, outcome-blindes Protokoll und ausdrueckliche Freigabe.
Die gueltigen negativen und unentschiedenen Ergebnisse bleiben bestehen.
