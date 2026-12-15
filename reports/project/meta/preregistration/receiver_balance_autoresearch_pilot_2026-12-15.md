# Pilot AR-RECEIVER-01: Randfluss-Auswertung statt Parametersuche

Praeregistrierung vom 2026-12-15. Getrennt vom aktiven fachlichen
[Empfaengerpfad](shared_memory_receiver_moment_null_2026-12-14.md#ergebnis-des-freigegebenen-abgleichs).
Die [Arbeitsanweisung](../../../../experiments/current/reference/receiver_balance_program.md)
uebernimmt von [autoresearch](https://github.com/karpathy/autoresearch/blob/master/program.md)
die Trennung von geaenderter Auswertung und festem Pruefer. Kein
Upstream-Code wird ausgefuehrt oder benoetigt. Keine Feldgleichung
wird simuliert, kein wissenschaftliches Gate geoeffnet oder gezaehlt.

## Festes Pruefproblem

Ein synthetischer Kontrollsatz enthaelt eine unabhaengig aus
glatten Beta-Pulsen berechnete Volumenladung $Q(t)$ und einen
aus deren analytischer Dichte konstruierten **auswaertigen**
Randfluss $J(t)$; exakt $Q(t)-Q(0)=-\int_0^tJ$. Im
Sender-ohne-B-Arm laeuft der gesamte Puls aus. Im B-Arm
ist der Eingang derselbe; der Ausgang ist anders getaktet und
kehrt im Nullfall auf null zurueck oder laesst einen bekannten
signierten Rest im Volumen. Beide Arme enthalten eine andere
ungerade Transiente und werden mit Amplituden $-0.25,0,+0.25$
ausgelesen. In jeder Abtastung und vor beiden Auswertungen
sind alle sechs Spuren identisch gerastert.

Die feste Messgroesse bildet je Arm den geraden Kontrast
$(Q_++Q_--2Q_0)/(2\cdot0.25^2)$ und subtrahiert danach den
Sender-ohne-B-Kontrast. Sie wird getrennt aus dem Volumen
und aus dem negativen integrierten Randfluss bestimmt. Ein
Rest wird nur im festen Fenster $t\ge0.85$ bewertet, in dem
alle Sollpulse vorueber sind. Positiv bzw. negativ nur wenn
alle Werte strikt ueber $+0.025$ bzw. unter $-0.025$ liegen;
null nur wenn alle Betragswerte hoechstens $0.025$ sind;
sonst unklar. Halbe Fallzahl Null, positive und negative
Reste haben Betraege zwischen 0.06 und 0.12. Die Daten sind
hergestellte Kontrollsignale, keine Loesungen der Feldgleichung.
Gleichheit des Eingangs ist hier eine Konstruktionsbedingung,
kein numerischer Nachweis des physikalischen Flussabgleichs.

## Feste Auswahl und Stopps

- Nur die Quadratur aendert sich: Baseline Trapez, dann
  kumulatives [Simpson](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.cumulative_simpson.html),
  integrierter [PCHIP](https://docs.scipy.org/doc/scipy/reference/generated/scipy.interpolate.PchipInterpolator.html)
  und integrierter [kubischer Spline](https://docs.scipy.org/doc/scipy/reference/generated/scipy.interpolate.CubicSpline.html).
  Die Stuetzstellen bleiben unregelmaessig und unveraendert.
- Eignung: in jedem sauberen Fall maximale rohe Bilanzabweichung
  ueber alle Arme und Zeiten hoechstens 0.0015, maximaler Fehler
  des geraden Ueberschusses hoechstens 0.012, richtige Klasse auf
  beiden Messwegen. Zusaetzlich muessen beide Fehlerkontrollen
  (verkehrtes Randvorzeichen und fehlender Ausfluss) an der rohen
  Bilanz scheitern. Ein technischer Fehler zaehlt nicht als Befund.
- Acht Entwicklungsfaelle (Seed 52129), alle vier Ergebnisse
  aufbewahren. Auswahl der kleinsten maximalen Abweichung im
  geraden Ueberschuss unter geeigneten Kandidaten, dann rohe
  Abweichung, dann Reihenfolge. Ohne geeigneten Kandidaten Stopp.
- Die Auswahl separat committen und pushen. Erst danach im
  zweiten Aufruf zwolf neue Kontrollinstanzen mit unabhaengig neu
  gezogenem und protokolliertem Seed nur fuer den Gewinner auswerten.
  Fingerabdruecke und Bibliotheksversionen muessen gleich bleiben.
  Das ist ein zurueckgehaltener Instanzsatz aus derselben bekannten
  Testfamilie, kein blindes physikalisches Holdout. Kein weiterer
  Methodenversuch nach dessen Oeffnung. `pilot-pass` falls dieselben
  Kriterien dort bestehen, sonst `pilot-inconclusive`. Je Phase
  hoechstens 30 Sekunden, kein automatisches Wiederholen.

[Festgelegter Pruefer](../../../../experiments/current/reference/receiver_balance_pilot.py)
und [Vorabtests](../../../../tests/test_receiver_balance_pilot.py).

## Ergebnis des Piloten

**`pilot-pass`.** Alle vier Auswertungen stehen im
[Entwicklungsprotokoll](receiver_balance_autoresearch_development_2026-12-15.json).
Die Trapezregel verfehlte in einem von acht Faellen die Toleranz
des geraden Ueberschusses (maximal 0.014464 statt hoechstens 0.012).
Simpson, PCHIP und kubischer Spline bestanden alle acht. Unter
den geeigneten Methoden hatte der kubische Spline die kleinste
maximale Abweichung (0.00079854). Seine Auswahl wurde bei `bf39c31`
gepusht, bevor der Holdout-Seed gezogen wurde.

Im [Holdout](receiver_balance_autoresearch_holdout_2026-12-15.json)
bestand dieser eine Kandidat **12/12** Faelle: sechs Durchlaeufe,
drei positive und drei negative Reste. Die beiden absichtlich
beschaedigten Randfluss-Protokolle wurden abgewiesen. Maximaler
roher Bilanzfehler 0.00021616, maximaler Fehler im geraden
Ueberschuss 0.00091103. Eine getrennte Auswertung der gespeicherten
Zeilen kontrollierte Schwellen, Ziehungsreihenfolge und
Fingerabdruecke; kein Kandidat wurde am Holdout nachjustiert.

**Konsequenz:** Das Ablaufmuster ist fuer begrenzte numerische
Vorarbeit brauchbar. Der kubische Spline ist ein Kandidat fuer
glatte Signale dieser Familie, kein allgemeiner Integratorentscheid.
Fuer einen echten B-Vergleich bleiben Raumdiskretisierung, Auftreffen,
Sender-ohne-B-Kalibrierung, Abtastung und die Identitaet des Kerns
gesondert zu pruefen. Kein neuer Traegerbefund und kein Fortschreiben
des fachlichen Gate-Zaehlers durch diesen Pilot.
