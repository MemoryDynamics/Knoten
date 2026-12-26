# Gate REF-WINDOW-01: Zwei kurze Spuren, eine verdeckte Wellenzahl

Praeregistrierung 2026-12-26. [Analytischer Ausgangspunkt](../../../reference/shared_memory_passive_response_2026-12-26.md)
und [letzter nativer Vergleich](fifo_hidden_feedback_2026-12-26.md#ergebnis-des-registrierten-aufrufs).
Die Abspielkontrolle behaelt das sichtbare System und den direkten
Antrieb bei. Neu ist nur die endliche, gerundete Beobachtung der
bereits gesetzten klassischen Feldreferenz. Kein neuer FIFO-,
Traeger-, Streu- oder Frequenzsuchlauf.

**Claim:** Aus zweimal acht sichtbaren Werten kann man am festen
Referenzpunkt die Antwort auf einen Impuls bei einer dritten
Wellenzahl vorhersagen und trotz Rundung vom blossen Abspielen
des verborgenen Kanals trennen. Passiv sind die zwei Alternativen
identisch. Erst die Intervention entscheidet zwischen ihnen.

## Messvertrag

Fuer $q=|k|^2$ gilt $\ddot X+K(q)X=eJ$, $e=(1,0)^\mathsf{T}$,
$X=(u,m)^\mathsf{T}$ mit

$$
K(q)=\begin{pmatrix}a+c^2q&-g\\-g&\Omega^2\end{pmatrix}.
$$

- [Messsimulator](../../../../experiments/current/reference/shared_memory_response_window.py):
  [bekannter Referenzpunkt](../../../../experiments/current/reference/shared_memory_receiver_calibration.py)
  $a=5/2,\ c^2=g=\Omega^2=1$. Passive Anfangsdaten $X=e$,
  $\dot X=0$. Das liefert an $q=0,2$ je acht sichtbare
  Ortswerte $u(n)$ bei $n=0,\ldots,7$. Jede Zahl auf sechs
  Nachkommastellen gerundet, Fehler $\delta=1/(2\cdot10^6)$.
  Keine Zufallsquelle, keine Seeds, keine Zeitfehler.
- [Praediktor](../../../../experiments/current/reference/shared_memory_window_prediction.py):
  Eingaben nur diese beiden ganzzahligen Reihen in Millionsteln.
  Keine Parameter, Anfangsdaten, versteckten Orte oder Frequenzen
  aus dem Simulator. Bekannt sind Modellklasse, $q$, Zeiten,
  Fehlergrenze, Einheitsmasse und Impulsnormierung sowie das
  vorausgesetzte Band $0<\omega<3<\pi$ fuer alle drei $q$.
  Der Simulator prueft Positivitaet und obere Zeilensummenschranke
  fuer $K$ separat. **Ohne diese Bandannahme** sind etwa
  $\cos(\omega n)$ und $\cos((2\pi-\omega)n)$ ununterscheidbar.
- Erst nach getrennten Prognosen: $q=1$, sichtbarer Ort bei
  $t=2$ einmal passiv, einmal mit $\dot u(0^+)=1$ und ein
  drittes Mal mit gleichem Impuls, aber vorgegebenem passivem
  $m(t)$. Der direkte Term $(a+c^2q)u$ bleibt dynamisch.
  Von den zwei ausgelenkten Werten wird der passive Wert
  abgezogen. Messfehler jeder Differenz hoechstens $2\delta$.
  Die externe Wiedergabe ist kein energiegeschlossenes System.

## Endliche Fehlerrechnung

Die freie Spur ist die Summe zweier harmonischer Schwingungen.
Wie bei der [Prony-Methode](https://www-user.tu-chemnitz.de/~potts/paper/nprony.pdf)
werden die Frequenzen aus einer Rekursion bestimmt; hier genuegt
eine reelle symmetrische Sonderform. Mit $r_\pm=2\cos\omega_\pm$,
$L=r_-+r_+$ und $P=2+r_-r_+$ ergibt das Produkt der beiden
Rekursionen zweiter Ordnung

$$
y_{n+2}+y_{n-2}=L(y_{n+1}+y_{n-1})-Py_n,\qquad n=2,\ldots,5.
$$

Beim Einsetzen der gerundeten Werte liegt der Zeilenfehler unter
oder bei $(2+2|L|+|P|)\delta\le16\delta$. Fuer jedes der sechs
Zeilenpaare, dessen Determinantenintervall null ausschliesst,
wird die **gemessene** Matrix invertiert. Der Fehler jeder
Loesungskomponente ist begrenzt durch $16\delta$ mal die absolute
Zeilensumme der Inversen. Alle Intervalle werden geschnitten,
alle Zeilen auf Vertraeglichkeit geprueft. Keine Unabhaengigkeit
der Fehler angenommen. Eine einzelne Linie hat in exakter
Arithmetik Rang hoechstens eins.

Die Nullstellen von $r^2-Lr+P-2$ liefern $2\cos\omega_\pm$.
Rationale Intervallarithmetik, ganzzahlige Wurzelgrenzen und
Bisektion auf einem $2^{-36}$-Raster schliessen $\lambda_\pm=
\omega_\pm^2$ ein. Die Taylor-Summen von $2\cos\sqrt\lambda$
bis einschliesslich Potenz 15 bzw. 14 in $\lambda$ sind auf
$[0,9]$ untere bzw. obere Schranken durch den alternierenden Rest.
Jede Verschiebung der aeusseren Grenzen verwendet die sichere
Seite der jeweiligen Schranke.

Mit Spur $S_i$ und Determinante $D_i$ aus diesen Linien gilt
bei $q=1$ durch die affine Struktur von $K$:

$$
S=(S_0+S_2)/2,\quad D=(D_0+D_2)/2,\quad
B=\frac{D_2-D_0}{S_2-S_0}=\Omega^2,\quad A=S-B,\quad g^2=AB-D.
$$

Die Momente $M_j=e^\mathsf{T}K^je$ erfuellen
$M_0=1$, $M_1=A$, $M_{j+2}=SM_{j+1}-DM_j$.
Fuer die Abspielantwort gilt stattdessen $M_j=A^j$.
Bei $t=2$ werden beide Antwortintervalle aus

$$
R=\sum_{j=0}^{20}\frac{(-1)^j2^{2j+1}M_j}{(2j+1)!}
  +r,\qquad |r|\le\frac{2\cdot6^{42}}{43!}
$$

berechnet. Das folgt aus dem alternierenden Sinusrest und der
Tatsache, dass die sichtbaren Modengewichte positiv sind und
sich zu eins summieren. Keine Naeherung der Fehlerverteilung.

**Unabhaengige Rundungskontrolle:** Der Simulator verwendet das
Matrixexponential der Bewegungsgleichung erster Ordnung.
Fuer alle 19 Feldmessungen wird die jeweilige Rundungszelle
zusaetzlich gegen direkt rekursiv gebildete rationale
Matrixpotenzen $K^je$ bis $j=52$ geprueft. Die Summe der beiden
Restschranken fuer Ort und Impuls ist bei $t\le7$ hoechstens
$21^{106}(1+7/107)/106!$. Die Kontrollrechnung speist keine
Parameter oder hoeher aufgeloesten Daten in die Prognose ein.

## Entscheidung vor Ausfuehrung

1. Die auf sechs Stellen gerundete Einlinienkontrolle $\cos n$
   muss als unaufgeloest abgelehnt werden. Sonst Stopp.
2. Beide Linien je Reihe muessen im Band getrennt sein. Keine
   Ergaenzung verlorener Linien. Vor jeder Messung bei $q=1$
   muss Unterkante dynamisch minus Oberkante abgespielt **groesser
   als 0.01 und als jede der beiden Intervallbreiten** sein.
3. Beide vollstaendigen Messintervalle muessen im jeweils vorab
   berechneten Band liegen. Dann gilt **separated-visible-forecast**,
   sonst **inconclusive**. Fehlgeschlagene Rundungspruefung oder
   technischer Abbruch liefern keinen Physikbefund.
4. [Nichtzieltests](../../../../tests/test_shared_memory_response_window.py).
   Ein Aufruf, ein CPU-Thread, maximal 60 Sekunden, keine
   Wiederholung oder Parametersuche. Intervalle im Bericht in
   Milliardsteln nach aussen gerundet. Bei Erfolg den endlichen
   Test als Kontrolle fuer einen spaeteren lokalen Vergleich
   behalten, sonst die Identifizierbarkeit vor einem Eingriff klaeren.

Die dritte Wellenzahl ist fuer den Algorithmus zurueckgehalten,
nicht fuer den Autor des Versuchs unbekannt. Die Einschliessung
ist bedingt auf die Modellklasse, kein Beweis, dass eine beliebige
Messreihe aus ihr stammt. Das Gate prueft weder die Entstehung der
Fluktuationen noch die raeumliche Kopplung zweier lokaler Traeger.

## Ergebnis des registrierten Aufrufs

[Maschinenbericht](shared_memory_response_window_2026-12-26.json) zu
[a6d59ef](https://github.com/MemoryDynamics/Knoten/commit/a6d59ef0c64917de8033ae1a86a9b007b66006a0):
**separated-visible-forecast**. Ein Aufruf, keine Wiederholung.
Die Einlinienkontrolle wurde wegen fehlenden gesicherten Rangs
verworfen. Alle 19 Rundungszellen der Feldmessungen bestanden
die separate Pruefung. Der Praediktor erhielt davon nur die
ersten 16 Ortswerte.

| Groesse | untere Grenze | obere Grenze |
| --- | ---: | ---: |
| $\lambda_-(0)$ | 0.499972673 | 0.500026710 |
| $\lambda_+(0)$ | 2.999956898 | 3.000044016 |
| $\lambda_-(2)$ | 0.734375683 | 0.734499149 |
| $\lambda_+(2)$ | 4.765419492 | 4.765709980 |
| $\Omega^2$ | 0.999613304 | 1.000394556 |
| $g^2$ | 0.997858558 | 1.002155442 |

| Antwort bei $q=1,t=2$ | Prognose aus gerundeten Passivdaten | Messintervall nach Abzug der passiven Spur |
| --- | --- | --- |
| Dynamischer Speicher | $[-0.186414972,-0.182076927]$ | $[-0.184248,-0.184246]$ |
| Abgespielter Speicher | $[-0.304181147,-0.299503043]$ | $[-0.301844,-0.301842]$ |

Beide Messintervalle liegen vollstaendig in ihrem eigenen
Prognoseband. Der Abstand der nach aussen gerundeten Baender
ist $0.113088071$, mehr als das 24-Fache der groesseren Breite
$0.004678104$. Das ist eine deterministische Fehlereinschliessung,
kein Konfidenzniveau. Der beobachtete Kontrast ist $0.117596$;
im direkten Vergleich faellt der gemeinsame Basiswert heraus.

**Lernpunkt:** Die kurzen Spuren reichen in der vorgegebenen
linearen Klasse fuer zwei unterscheidbare Antwortprognosen,
identifizieren aber ohne Eingriff keine Rueckwirkung. Als
naechstes [raeumlich getrennte, endliche Messgebiete](../../../reference/shared_memory_local_window_2026-12-26.md)
statt einer globalen Mode pruefen. Kein Transfer der Parametergesetze
oder der Frequenzgrenze auf den nativen FIFO.
