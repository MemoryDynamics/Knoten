# Gate FIFO-ADDRESS-01: Sieht der Hintergrund die alten Orte?

Praeregistrierung 2026-12-27 nach
[FIFO-BACKGROUND-01](fifo_matched_drive_2026-12-27.md#ergebnis-des-registrierten-aufrufs).
Kann eine vom Kopf mitgeschriebene, aber unbeobachtete Koordinate
eine andere sichtbare Antwort erzeugen als die Wiedergabe einer
gemeinsamen Bewegung? Eine Variation: Herkunft des **ersten
verborgenen neuen Orts**. Beide Arme haben dieselbe zweite
Raumrichtung und dieselben alten Punkte; kein externer Antrieb.

## Ein notwendiges Kriterium fuer Wiedergabe

Fuer jede der vier Kombinationen $ab=00,01,10,11$ seien $S_{ab}$
die beiden moeglichen sichtbaren zweiten Inkremente einer fest
vereinbarten Praeparation. Die erste sichtbare Bewegung ist fuer
alle gleich. Es wird das **vorzeichenbehaftete** Inkrement vor
jeder Quadrierung betrachtet, damit die Auslese nicht selbst
eine Mischung der beiden alten Kraefte erzeugt.

Nullklasse: Bei festem $c$ gibt es einen von $a,b$ unabhaengigen
Hintergrund $\lambda$ mit beliebiger Verteilung, so dass
$U_{ab}=R(\lambda)+F_a(\lambda)+G_b(\lambda)$. Das umfasst das
direkte additive Lesen beider alten Orte bei gemeinsamem Kopf.
Alle Funktionen und das Hintergrundgesetz duerfen von $c$ abhaengen.
Nicht erfasst sind zusaetzliche nichtlineare gemeinsame Verarbeitung,
von den Eingaben abhaengige Hintergrundgesetze oder ein weiterer Informationsweg.

Bei jedem $\lambda$ ist $U_{00}-U_{01}-U_{10}+U_{11}=0$. Definiere

$$
\gamma=\min_{s_{ab}\in S_{ab}}|s_{00}-s_{01}-s_{10}+s_{11}|.
$$

Der Vergleich prueft alle 16 Zuordnungen, nicht nur dieselben
Vorzeichen. Bei $\gamma>4\delta$ ist es unmoeglich, bei festem
$\lambda$ jede Antwort bis auf $\delta$ in die jeweilige Menge
zu legen. Das folgt direkt aus der Dreiecksungleichung. Daher
liegt bei gleich haeufigen, unabhaengig vom Hintergrund gesetzten
Kombinationen **mindestens ein Viertel** der Antworten jeder
solchen Wiedergabe ausserhalb der Toleranz (Integration ueber
$\lambda$). Umgekehrt beweist ein kleines Minimum kein passendes
gemeinsames Gesetz. Vorausgesetzt sind vollstaendige Mengen fuer
diese Praeparation, nicht zwei Zufallsstichproben aus einem
unbekannten groesseren Ensemble.

Methodischer Bezug: [Dzhafarov und Kujala, Joint Distribution
Criterion](https://www.psych.purdue.edu/~ehtibar/publications/DzhKujSI.final.pdf).
Hier ist nur eine notwendige Bedingung fuer die additive Summe
gefragt. Kein Bell-Test, keine Folgerung auf Quantenzustaende.

## Praeparation und Eingriff

Natives $d=2$, sichtbar $x$, verborgen $z$, kein Rauschen
($\varepsilon=0$, nur Nullen am Eingang). $H=4,\alpha=1/2$,
$\eta=1/16$, Einheitsmasse, Punktablage, reine Gaussrepulsion
mit Einheitsbreite und -staerke. $u=\sqrt{2\log(4)/15},v=4u$,
$r_0=u,r_1=v$. Von neu nach alt:

$$
(0,0),\quad(r_a,1),\quad(-r_b,\sigma),\quad(2+c,0).
$$

Alle $a,b,c\in\{0,1\}$ und beide relativen Orientierungen
$\sigma=\pm1$; keine Verteilungsannahme fuer die Orientierung.
Die beiden $c$ sind vorgegebene Kontexte, keine Replikate.
Die verdeckte Richtung unterscheidet nur die Lage der alten
Punkte, nicht Kernel oder Speichermasse. Es werden praeparierte
Historien verglichen, keine spontan erzeugten Knoten.

Mit $g(x)=\exp(-x^2/2)$ und $f(x)=xg(x)$ gilt $f(u)=f(v)$.
Unabhaengig von $a,b,\sigma$ ist der erste sichtbare Ort

$$
X_c=-\eta[g(1)f(u)/8+f(2+c)/16].
$$

Der verborgene Ort $Z=-\eta g(1)[g(r_a)/4+\sigma g(r_b)/8]$
dagegen liest beide Adressen. Fuer $X=X_c$ ist

$$
U=\eta[f(X)g(Z)/4+f(X-r_a)g(Z-1)/8
                 +f(X+r_b)g(Z-\sigma)/16].
$$

- Aktiv: beide Schritte mit [unveraenderter Regel](../../../../src/emergenz_knoten/core.py)
  und FIFO-Write dazwischen.
- Wiedergabe: Nach dem ersten Schritt nur $Z$ im Kopf und
  juengsten Slot durch seinen Wert aus $a=b=0$ bei gleichem
  $\sigma,c$ ersetzen. Der erste sichtbare Ort sowie alle alten
  Orte und die statische Wirkung ihrer verborgenen Abstaende
  bleiben erhalten. Dann dieselbe Kraftregel. Dies ist ein
  gezielter Eingriff, keine zweite freie native Bahn.

## Entscheidung vor Auswertung

[Programm](../../../../experiments/current/reference/fifo_hidden_address.py)
und [synthetische Tests](../../../../tests/test_fifo_hidden_address.py).
Ein Aufruf, ein CPU-Thread, maximal 30 Sekunden, 16 erste Schritte
und je 16 aktive und kontrollierte zweite Schritte. Keine weiteren
Orte, Einstellungen, Wiederholungen oder abhaengigen Laeufe.

Alle $X,Z,U$ und Wiedergabewerte muessen der unabhaengigen
60-stelligen Formel bis auf absolut $10^{-15}$ entsprechen.
Bei festem $c$ Spannweite von $X$ und Betrag der gemischten
Differenz jeder Wiedergabe hoechstens $10^{-15}$. Bei verletzter
Kontrolle, nichtendlichen Daten oder anderem Kern technischer Stopp.

Bei $\delta=10^{-10}$ in Ortseinheiten muessen in beiden Kontexten
$\gamma>4\delta$ und alle vier Abstaende der beiden Antworten
innerhalb einer Kombination groesser als $2\delta$ sein. Nur
dann **nonadditive-support**, sonst **inconclusive**. Die Toleranz
ist eine vorgegebene numerische Aufloesung, kein empirisch
bestimmtes Messrauschen. Bei Trennung als Naechstes die Abhaengigkeit
von der binaeren Orientierung pruefen. Andernfalls keine staerkere
Aussage aus den separat bekannten verborgenen Vorzeichen ableiten.
Ein positiver Test wuerde eine reine gemeinsame Wiedergabe ausschliessen,
keinen zweiten Traeger, spontane Zufallsquelle oder Feldursprung belegen.

## Ergebnis des registrierten Aufrufs

**nonadditive-support.** Ein regulaerer Aufruf auf
[70aa2df](https://github.com/MemoryDynamics/Knoten/commit/70aa2df7e2d5c0d665eda6749428476f9aa75884).
16 vorbereitete Zustaende, je ein gemeinsamer erster Schritt und
zwei zweite Schritte. [Maschinenbericht](fifo_hidden_address_2026-12-27.json)
und [Nachrechnung aller Zuordnungen](../../../../tests/test_fifo_hidden_address_archive.py).

| Groesse | $c=0$ | $c=1$ |
|---|---:|---:|
| Kleinster Abstand der beiden Antworten einer Einstellung | $2.64180\cdot10^{-8}$ | $1.80178\cdot10^{-8}$ |
| Minimum $\gamma$ unter 16 Zuordnungen | $4.66662\cdot10^{-8}$ | $3.17300\cdot10^{-8}$ |
| Gemischte Differenz bei $\sigma=-1$ | $-1.07088\cdot10^{-7}$ | $-7.29247\cdot10^{-8}$ |
| Gemischte Differenz bei $\sigma=+1$ | $1.07082\cdot10^{-7}$ | $7.29209\cdot10^{-8}$ |

Die Spannweite des ersten sichtbaren Orts war je Kontext null.
Im Kontrollarm blieben die gemischten Differenzen unter
$4.34\cdot10^{-19}$ im Betrag. Der groesste Abstand zu den
Dezimalwerten war kleiner als $1.67\cdot10^{-18}$. Beide Minima
sind mehr als 79-mal so gross wie $4\delta$. Die Abstandspruefung
nutzt die vollstaendigen zwei Antwortwerte jeder Kombination.
Das blosse gleichgewichtete Mittel der beiden letzten Tabellenzeilen
laege dagegen in beiden Faellen unter der Toleranz im Betrag.

**Gelernt:** Bei dieser binaeren Praeparation unterscheidet schon
der zweite sichtbare Schritt den geometrisch mitbewegten Speicher
von jedem eingabeunabhaengigen additiven Abspielen. Bei weiteren
verborgenen Raumrichtungen muss die gesamte Winkelmenge geprueft
werden: Die beiden Vorzeichen genuegen dann nicht.
