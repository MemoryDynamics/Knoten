# Gate I-TRANSPORT-02: Dieselbe Transportprobe in zwei Dimensionen

Stand: 2026-12-12. Praeregistriert; einmal freigegeben ausgefuehrt und
**bestanden** (siehe Ergebnis unten). Das [bestandene 1D-Gate](paper_i_critical_native_gate_2026-12-12.md#ergebnis-des-freigegebenen-aufrufs)
ist der Ausgangspunkt. **Nur $d$ wird von 1 auf 2 geaendert.** $H=2$,
Kernel, leerer Start, $\varepsilon/R=1/64$, Kopplungen $\eta=0,4$,
Seed-Listen, Messzeiten, Abbruchbudget und Auswertung sind identisch.
Innerhalb des 2D-Gates sind freie und kritische Updates ueber Seeds
gepaart. Ein gleicher Seed in 1D und 2D definiert keinen gepaarten
Koordinatenpfad, weil die Zahl der gezogenen Innovationen anders ist.

## Dimensionsspezifische Vorhersage

Verglichen wird wieder dieselbe primaere Observable $x_{n,1}^2/(nR^2)$
bei $t=n\varepsilon/R=1,4$. Die freie Referenz $(\varepsilon/R)^2$ und
die ungesaettigte lineare Gegenrechnung pro Koordinate bleiben exakt
wie in 1D. Die kubische Referenz ist dagegen jetzt
$dU=-|U|^2U\,dt/2+dW_2$, $U_0=0$.

Zur unabhaengigen Berechnung setze $s=|u|^2$ und
$L_m f=2s f''+(m-s^2)f'$. Bei gegebenem Anfangsvektor $u$ ist
das erste Moment von $\int_0^t U_i\,dt$ gleich $u_i a(t,s)$;
der Mittelwert der beiden zweiten Momente ist $b(t,s)$. Die
Rueckwaertsgleichungen fuer diese beiden Groessen lauten

$$
\partial_t a=L_4a-sa/2+1,\qquad
\partial_t b=L_2b+sa,\qquad a(0,s)=b(0,s)=0.
$$

Der Faktor 4 statt 2 im ersten Operator kommt aus der Ableitung
des Faktors $u_i$. Die gesuchte Referenz ist $b(t,0)/t$.
Der [Runner](../../../../paper/paper_i/scripts/critical_native_gate.py)
verwendet zentrierte Differenzen ab dem ersten positiven Gitterpunkt,
am Ursprung den einseitigen Drift $m f'(0)$, am oberen Rand Nullwerte
und Crank--Nicolson in der Zeit. Die Gitter $(s_{\max},1/\Delta s,1/\Delta t)$
sind vorab fest: `(16,32,512)`, `(16,64,1024)`, `(25,64,1024)`,
`(25,128,2048)`. Der gleiche Aufloesungscheck wie in 1D verlangt
an beiden Zeiten Uebereinstimmung innerhalb von `0.15%`.

| $t$ | Kubische 2D-Referenz | Kubische 1D-Referenz | Lineare Gegenprobe pro Koordinate |
| --- | ---: | ---: | ---: |
| 1 | 0.21774694 | 0.23770017 | 0.32556534 |
| 4 | 0.82812264 | 1.07182730 | 5.30212498 |

## Entscheidung und Grenzen

Die [Auswertungsregel aus I-TRANSPORT-01](paper_i_critical_native_gate_2026-12-12.md#vorhersage-gegenprobe-und-urteil)
gilt ohne Aenderung: freie Kontrolle muss zuerst bestehen (`+/-15%`),
kritische Intervalle werden gegen das **2D**-Band `+/-20%` geprueft.
Die 1D-Referenz bei $t=4$ liegt ausserhalb dieses neuen Bandes.
Ein Pass stuetzt in diesem Regime die dimensionsspezifische
Transportvorhersage, nicht eigenstaendiges Abbiegen oder Bildung
eines Knotens. Die deterministische Kraft hat bei $H=2$ keine
Komponente quer zum letzten Schritt. Ein Fail beendet den direkten
Dimensionsuebertrag; es gibt kein Nachstellen der Toleranzen.

Der Modus `--dimension 2 --reference-only` fuehrt nur die
deterministische Referenzrechnung aus. Ein nativer Aufruf braucht
eine einmalige Freigabe und einen vorher geprueften, beschreibbaren
Ausgabeort. Maximal fuenf Minuten auf einem CPU-Thread, nur ein Aufruf,
kein automatischer Wiederholungsversuch, kein laengerer Speicher.

## Ergebnis des freigegebenen Aufrufs

**Urteil: `pass` fuer genau $d=2,H=2,\varepsilon/R=1/64$.**
Beide Replikatgruppen mit je 2048 Seeds bestanden die freie Nullkontrolle.
Die vier Intervalle der freien Varianz relativ zum exakten Soll liegen
insgesamt zwischen `0.8926` und `1.1267`, innerhalb `0.85..1.15`.

| $n\varepsilon/R$ | Kubische 2D-Referenz | Gruppe 1: Mittel [Intervall] | Gruppe 2: Mittel [Intervall] | Lineare Gegenprobe |
| --- | ---: | ---: | ---: | ---: |
| 1 | 0.21775 | 0.21071 [0.19451, 0.22692] | 0.20922 [0.19342, 0.22502] | 0.32557 |
| 4 | 0.82812 | 0.81419 [0.75506, 0.87332] | 0.83451 [0.77717, 0.89185] | 5.30212 |

Die groesste relative Mittelwertabweichung betrug 3.92 Prozent.
Bei $t=4$ liegen beide 2D-Intervalle vollstaendig unter beiden
archivierten 1D-Intervallen. Die ungesaettigte lineare Gegenrechnung
liegt ausserhalb aller kritischen Intervalle. Die acht Intervalle
wurden aus den Endpunkten ohne erneuten Lauf nachgerechnet.
[Maschinelles Ergebnis](../../../../paper/paper_i/evidence/critical_native_gate_2d_2026-12-12/summary.json),
[freie Endpunkte](../../../../paper/paper_i/evidence/critical_native_gate_2d_2026-12-12/free_positions.npy),
[kritische Endpunkte](../../../../paper/paper_i/evidence/critical_native_gate_2d_2026-12-12/critical_positions.npy).

**Lernpunkt:** Die zusaetzliche Dimension veraendert die kritische
Varianz pro Koordinate in der vorhergesagten Richtung; damit ist die
1D-Vorhersage nicht unveraendert auf 2D uebertragbar. Bei $H=2$ wurde
dadurch keine deterministische Querantwort gezeigt. Naechster
Einzelschritt ist die Frage nach Richtungsrueckwirkung beim dritten
Speicherplatz, nicht ein weiterer Dimensions- oder Parameterscan.
