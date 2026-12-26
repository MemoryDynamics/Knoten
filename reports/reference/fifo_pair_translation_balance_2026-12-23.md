# Zwei Schreiber und ein gemeinsamer mechanischer Port sind verschiedene Annahmen

Stand: 2026-12-23. Architekturvergleich am vorhandenen
[Mehrsystem-Vertrag](../../docs/reference/operational_contract.md)
nach dem [nativen Takt-Ausschluss](../project/meta/preregistration/fifo_native_two_turn_clock_2026-12-23.md#ergebnis-des-registrierten-aufrufs).
Analytische Aussage und Ein-Schritt-Archivkontrolle; keine
neue Modellregel, keine Paar-Zieltrajektorie und kein fachlicher
Gate-Abschluss.

| Bestehender Ansatz | Eigene Erneuerung | Antwort in B bei gleicher B-Praeparation | Gemeinsame Bilanz |
| --- | --- | --- | --- |
| Nativer Ein-Schreiber-FIFO | L3 als Einzelkontrolle; zweiter Ort nicht validiert | Echo moeglich, eigenstaendiger B-Zustand nicht gezeigt | Bedingtes Lesepotential, kein physikalischer Write-/Reaktionsport |
| [Direktes Zweischreiberpaar](../../src/emergenz_knoten/reciprocal_nodes.py) | Zwei FIFO-Writes vorausgesetzt; keine allgemeine Paarstabilitaet | Kreuzantwort unmittelbar aus der anderen Historie; beim schwach geteilten [Kreisvergleich](fifo_shared_read_circle_pair_2026-12-06.md) bleibt die relative Phase instabil | Gegenseitiges Lesen ist im Allgemeinen keine Gegenkraft, siehe Beweis unten |
| [Symmetrischer Kopf-Wolke-Read](../../src/emergenz_knoten/quasistatic_pair.py) | Nur starre Formauslese, kein Write | Dieselbe relative Antwort wie der direkte Read bei eingefrorener Form und gleicher Mobilitaet | Eine gemeinsame statische Paarenergie, kein dynamischer Ausgleich beim Schreiben |
| [Verteilte skalare Altersdichte](distributed_fifo_gradient_limit_2026-12-11.md) | Verteilt vorausgesetzt, aber keine wiederkehrenden lokalisierten Traeger im positiv diffusiven Vergleich | Kein separates B-Objekt in diesem Regime | Dissipationsbilanz, nicht geschlossene Mechanik |
| [Feld-/Oszillatorreferenz](shared_memory_rotating_carrier_2026-12-06.md) | Ein lokalisierter Referenzkern, kein Zweiknoten aus dem FIFO | Kausaler Einzelkern- oder Vakuumtest; kein autonomer Paarnachlauf | Gemeinsame Feld-/Speicherbilanz aufgrund der gesetzten Wirkung; kein abgeleiteter Einstein-Kanal |

## Exakte Bedingung fuer den direkten Zwei-Read-Port

Fixiere die geordneten Formen relativ zu den Koepfen und
verschiebe nur beide Traeger starr. Sei
$\mu_i=\sum_j w_{ij}\delta_{y_{ij}-x_i}$ die gewichtete relative
Ablagemenge, $\check\mu_A$ ihr Spiegel unter $u\mapsto-u$,
$D=x_A-x_B$ und $C=(x_A+x_B)/2$. Die zwei
Kreuzdriften des vorhandenen Algorithmus mit gemeinsamem
geradem, nichtverschwindendem Gauss-Doppelkern sind

$$
b_A(D)=-\chi\nabla(K*\mu_B)(D),\qquad
b_B(D)=+\chi\nabla(K*\check\mu_A)(D).
$$

Der Spiegel im zweiten Term folgt aus der Ungeradheit von
$\nabla K$. Fuer konstante positive Umrechnungen $\lambda_i$
von Drift zu deklarierter Kraft $F_i=\lambda_i b_i$ lautet
die Summe bei $\chi\ne0$

$$
S(D)=-\chi\nabla\big[K*(\lambda_A\mu_B-\lambda_B\check\mu_A)\big](D).
$$

**Die Summe verschwindet fuer alle $D$ genau dann, wenn
$\lambda_A\mu_B=\lambda_B\check\mu_A$.** In der einen Richtung
ist das Einsetzen. In der anderen muss die Faltung konstant
sein und wegen ihres Abfalls null. Die Fouriertransformierte
des Doppelkerns ist auf einer offenen Menge ungleich null.
Also verschwindet dort die Fouriertransformierte der Differenz
der endlichen Punktmasse-Summen. Sie ist reell analytisch und
verschwindet folglich ueberall. Verschiedene relative Traeger
lassen sich somit nicht allein durch positive konstante
Mobilitaetsnormierung reziprok machen. Einzelne Abstaende,
Festlagen oder gemittelte Prozesse koennen trotzdem balancieren;
der [Bedingungstest fuer Mittelung](../../docs/reference/memory_pair_finite_separation.md)
ist eine andere Frage.

Mehr noch: Die deklarierte Arbeitsform der beiden Reads lautet
$S(D)\cdot dC+(F_A-F_B)\cdot dD/2$. Auf einem Rechteck in
$(C,D)$ ist ihr Integral fuer eine gemeinsame Translation $c$
bei $D_0$ und den Rueckweg bei $D_1$ genau
$c\cdot[S(D_0)-S(D_1)]$. Die beiden reinen Relativbeine heben
sich auf. Waere die Form auch nur auf einem offenen Bereich
exakt, muesste $S$ dort lokal konstant sein, damit analytisch
ueberall konstant und durch den Abfall null. Ohne die
Spiegelgleichheit gibt es also auf keiner offenen Menge
starrer Translationen ein gemeinsames Ortspotential dieser
beiden Reads. Das widerspricht nicht dem
[bedingten Lesepotential bei festgehaltenen Laborquellen](../../docs/reference/memory_pair_energy.md):
Hier werden die Quellen beim Verschieben ihrer Traeger
mitverschoben. Der bereits bekannte FIFO-Schreibrest kommt
noch hinzu und ist nicht Ursache dieses eingefrorenen Befunds.

Ebenso wenig schliesst der Befund eine Energie fuer ein
groesseres System aus. Wer beide Readouts als mechanische
Kraefte beibehaelt, muss im geschlossenen Modell den fehlenden
Impuls im Register, Medium oder in einer spezifizierten
Randbilanz tragen. Die mechanische Forderung betrifft den
**gesamten** Translationsimpuls, nicht einzelne Kopfdriften
([Tong, klassische Dynamik](https://www.damtp.cam.ac.uk/user/tong/dynamics/dynhtml/S2.html)).
Ein eingefrorener skalarer Taktparameter, der die zwei Reads
nur gemeinsam multipliziert, aendert den Gegenbeweis nicht.
Zeitliche Mittelung oder ein oszillierender Kernel kann nur
mit einer separaten Bilanz eine andere Aussage begruenden.

## Was ein Relativreadout nicht entscheiden kann

Bei gleicher Normierung ist die einzige gegenkraeftige
Korrektur, die $b_A-b_B$ unveraendert laesst,

$$
\widetilde b_A=\tfrac12(b_A-b_B),\qquad
\widetilde b_B=-\widetilde b_A.
$$

Sie zieht die gemeinsame Drift $(b_A+b_B)/2$ von beiden ab.
Dies implementiert der bestehende **statische** Kopf-Wolke-
Vergleich durch die halbe Summe beider Read-Potentiale.
Der Relativdrift im gleichen eingefrorenen Zustand kann also
identisch sein, obwohl nur eine der beiden Varianten
Gegenkraefte besitzt. Mit neuen Writes koennen die Trajektorien
trotzdem auseinanderlaufen; es folgt keine Zeitverlaufsaequivalenz.

Der [Archivaudit](../../experiments/current/reference/fifo_pair_translation_balance.py)
verwendet die festen L3-Einzelzellen `403000` und `607000` bei
Update 9000. Die Formen werden fuer eine algebraische Paarabfrage
starr platziert. Kopfabstaende $4R$ und $5R$ sind mit gleichem
Doppelkern, gleichem Cross-Gain $0.075$ und dem kanalfreien Arm
als Abzug verglichen. Das ist kein Paarattraktor und keine
neue Trajektorie ueber das erste Update hinaus.

| Abstand | Summe der beiden direkten Kreuzdriften |
| --- | --- |
| $4R$ | $(-0.00401491,-0.00433197)$ |
| $5R$ | $(-0.01223132,-0.00370171)$ |

Die gemeinsame Wegstrecke $R$ ergibt fuer die beiden
Koordinatenrichtungen die Rechteckintegrale
$0.00776290$ und $-0.00059547$, in Drift-mal-Ort-Einheiten,
nicht in physikalisch kalibrierten Energieeinheiten. Das
zentral invertierte Kontrollpaar liefert Summe null.
Native Ein-Schritt-Reads und getrennte radiale Auswertung
stimmen bis $2.57\cdot10^{-16}$ pro Komponente, statische
und direkte Relativantwort bis $3.28\cdot10^{-16}$ in der Norm.
Die [Tests](../../tests/test_fifo_pair_translation_balance.py)
enthalten auch eine direkte Quadratur ueber die vier Rechteckbeine.

## Konsequenz fuer die Richtungsentscheidung

**Zwei lokale Writes und ein gemeinsamer Read sind zu wenig.**
Fuer die vorhandene Referenz ist der kleinste klar benennbare
fehlende Mechanismus ein *bilanzierter dynamischer Reaktionsport*:
Er muss die Gegenwirkung und den Write-/Austrittsbeitrag derselben
Zustaende tragen, die A und B getrennt erneuern. Der statische
Ausgleich ist eine Nullkontrolle dafuer, kein Vorschlag, ihn
als neue Mikrodynamik einzusetzen. Ein blosses relatives
Bindungsminimum oder eine per Definition symmetrische Kraft
belegt diese Bilanz nicht. Fuer Gravitation waere zudem die
[gemeinsame erhaltene Quelle](einstein_common_source_benchmark_2026-12-07.md)
zu identifizieren; fuer Quantenmechanik folgt aus der klassischen
Bilanz noch keine Messregel.

Naechster Richtungspruefpunkt ist daher ein **gemeinsamer
Quellen-/Senken-Kontrollfall** an einem bereits bilanzierten
Referenzport: Bei fester B-Praeparation beide Traeger ueber
ihre eigene Erneuerung verfolgen und zugleich Impuls- und
Energieaenderung von Traegern, Kanal und Write-Ausgang erfassen.
Kein Ziellauf, solange diese Groessen nicht unabhaengig aus
demselben vorgegebenen Zustandsfluss folgen. Ob man eine solche
klassische Erweiterung ueberhaupt als Forschungsweg nutzen will,
bleibt getrennt von der unentschiedenen nativen Herleitung.
