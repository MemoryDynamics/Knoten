# Gate FIFO-FORMATION-01: leerer Start am festen L3-Kandidaten

Praeregistrierung vom 2026-12-14. Geaendert wird ausschliesslich die
Anfangshistorie: vorbereiteter Umlauf gegen leeren FIFO. Kein
Kernel-, Horizont-, Rausch- oder Dimensionsvergleich innerhalb dieses Gates.

## Offene Frage

Am gleichen L3-Kandidaten hat [P3](../reviews/scalar_memory_rotating_wave_p3_formation_basin_review_2026-08-26.md)
nichtkreisfoermige, aber bereits chirale Anfangshistorien in den Umlauf
gefuehrt. [N0](../reviews/scalar_memory_rotating_wave_noise_stress_result_review_2026-09-01.md)
kontrollierte Rauschtoleranz um vorbereitete Umlaeufe, nicht Erstbildung.
Die [Erstbildung zweier Spurmaxima](../../../reference/fifo_empty_ring_formation_2026-12-03.md)
auf einem vorgegebenen Ring erfordert keine Anfangsspur, prueft aber
keinen freien Umlauf in der Ebene. Nach der [Repulsionsgrenze](fifo_native_transverse_gate_2026-12-14.md#analytische-grenze-fuer-die-wahl-des-folgegates)
gibt es hier keinen weiteren Horizontscan.

**Entscheidung:** Kann die native gemischte Regel in einem festen
Zeitfenster ohne vorher eingeschriebene Form oder Drehrichtung ihren
bekannten L3-Umlauf aufbauen? Ein Pass priorisiert spaeter die getrennte
Praeparation und Mehrtraegerfrage. Ein Fail haelt den stabilen
vorbereiteten Umlauf als Referenz, nicht als Baustein fuer Interaktion.

### Literaturabgleich

Gezielte Suche nach frei drehenden, gedaechtnisgetriebenen Einzeltraegern,
keine systematische Literaturuebersicht. [Narinder, Bechinger und Gomez-Solano, PRL 121, 078003 (2018)](https://doi.org/10.1103/PhysRevLett.121.078003)
zeigen experimentell und mit einem nichtmarkovschen Modell an
achiralen aktiven Partikeln Rotationen und Wechsel des Drehsinns.
Antrieb und viskoelastisches Medium sind gegeben; das ist weder eine
FIFO-Ablage noch Quantenphysik. Der Vergleich begrenzt den Claim:
Schon die Literatur kennt gedaechtnisbedingte Rotation. Geprueft wird
hier nur, ob der konkrete native Positionsspeicher sie aus leerem Zustand
traegt. [Kopp und Klapp, PRE 107, 024611 (2023)](https://doi.org/10.1103/PhysRevE.107.024611)
sind ein Vergleich fuer persistente Bewegung unter zeitverzoegerter
Repulsion, kein Nachweis eines freien L3-Umlaufs.

## Eingaben und Budget

Nur der publizierte L3-Punkt: $d=2$, $H=2400$, $\alpha=0.005$,
$\eta=0.075$, Speichermasse 1, Delta-Deposition,
$(\sigma_r,\sigma_a,A_r,A_a)=(1,3,1,3.5)$.
$R=0.9448058117057436$, $\theta=0.007906661462435524$.
N0-Stufe $\chi=10^{-4}$ und $\varepsilon=\chi R\sqrt\alpha$ in
beiden Armen; unabhaengige isotrope Standardnormal-Innovationen.
Pro Seed dieselbe Innovation je Update in beiden Armen. Je vier
Seeds in zwei getrennten Panels: `403000..403003`, `607000..607003`.
Beide Arme beginnen mit dem Kopf im Ursprung. Der vorbereitete Arm
beginnt mit der eingefrorenen positiven L3-Spur, um den Kopfort
verschoben; der leere schreibt erstmals nach dem ersten Schritt.
Keine Wahl der Seeds, Auslesegeometrie oder Ausrichtung nach Ergebnis.

[Runner](../../../../paper/paper_i/scripts/native_formation_gate.py):
beide Arme durchlaufen nur `core.finite_memory_step` und das native
FIFO-Schreiben aus `src` am eingefrorenen Baseline-Stand
`9ce9dbf6f387a34b7251ebe984fcaa89bf33b3ef`. Ein Test am kleinen
Nichtzielmodell vergleicht den leeren Adapter inklusive erster
FIFO-Trunkierung mit `core.simulate_finite_memory`. Alle neuen
Positionen werden gespeichert, nicht nur erkannte Umlaeufe.
Ein Aufruf, ein CPU-Thread, maximal 300 Sekunden und 192000 Updates;
kein Parameterfit, kein automatisches Wiederholen.

## Entscheidung vor dem Lauf

**Ein Arm erreicht den Zielzustand**, wenn fuer dasselbe globale
Vorzeichen $s\in\{+1,-1\}$ beide Bedingungen erfuellt sind:

1. An allen 301 Messpunkten von Update 9000 bis 12000 im Abstand
   10 gilt $D_0/R\le0.10$ zur L3-Historie mit Vorzeichen $s$.
   $D_0$ erlaubt Translation und eigentliche Rotation, aber keine
   Spiegelung. Die beiden Spiegelziele werden beide ausgewertet;
   kein spaeterer Wechsel des Ziels. Alle verglichenen Ablagen sind
   vom Lauf selbst geschrieben, das Verweilfenster ist laenger als $H$.
2. Der Kopf hat keine Nullschritte im Verweilfenster und sein mittlerer
   orientierter Winkel zwischen aufeinanderfolgenden Geschwindigkeiten
   liegt innerhalb $0.10\theta$ von $s\theta$. Diese vom Formabstand
   getrennte Beobachtung verhindert, dass ein kurzer Besuch zaehlt.

**Kontrolle zuerst:** alle acht vorbereiteten Arme muessen den
positiven Zustand erreichen; sonst technischer Stopp ohne Leerarme.
Bei gueltiger Kontrolle: in beiden Panels mindestens drei von vier
leeren Armen erfolgreich: `pass`. Kein einziger in beiden Panels
erfolgreich: `fail` im deklarierten Zeit- und Rauschfenster. Andere
Ergebnisse: `inconclusive` mit den festen Fallzahlen. Ein technischer
Ausfall ist kein fachlicher Abschluss. Ein Pass belegt erreichbare
Bildung im Test, keine universelle Wahrscheinlichkeit, keine autonome
Rauschquelle, keinen zweiten Traeger, Spin oder Wechselwirkung.
