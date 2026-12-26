# Gate REF-LOCAL-01: Erreicht der Speicherbeitrag einen getrennten Ort?

Praeregistrierung 2026-12-26. Die [lokale Vorhersage](../../../reference/shared_memory_local_window_2026-12-26.md)
aus den [kurzen Spektren](shared_memory_response_window_2026-12-26.md#ergebnis-des-registrierten-aufrufs)
betrifft dieselbe lineare klassische Feldreferenz. Gegenueber der
globalen Einzelmode wird die Geometrie auf zwei getrennte, endliche
Gebiete umgestellt. Der [native FIFO-Vergleich](fifo_hidden_feedback_2026-12-26.md#ergebnis-des-registrierten-aufrufs)
liefert die Abspielkontrolle als Methode, aber kein gemeinsames Feld.

**Claim:** Der vorab begrenzte Kontrast der sichtbaren Antwort in B
nach einer lokalen Anfangsvariation in A bleibt im endlichen Zeitfenster
bei direkter Fourierinversion vom Abspielen der passiven Speicherspur
unterscheidbar. Ein Zusatzvergleich fragt anhand desselben Impulses,
ob auch ein frei gewaehlter, aber fester lokaler Rueckstellterm genuegt.

## Ein Impuls, zwei Messfunktionen

Fester Punkt $a=5/2,\ c^2=\Omega^2=g=1$ aus der
[Kalibrierung](../../../../experiments/current/reference/shared_memory_receiver_calibration.py).
Voller Raum ohne Raender, Radius $R=1/2$, Mittenabstand $d=2$,
Kugelvolumen $V=\pi/6$, $f_i=\mathbf1_i/\sqrt V$.
Nur die sichtbare Geschwindigkeit in A wird um $f_A$ erhoeht.
Alle Angaben betreffen die Differenz zur passiven Bahn. Die
Stoerungsenergie ist $1/2$. Es gibt keine Seeds oder Zufallszahlen.
Der Empfaenger misst nur die sichtbare Amplitude,

$$
Y_s(T)=\int_0^T e^{-st}\langle f_B,u(t)\rangle\,dt .
$$

Primaer $s=1,T=12$ wie angekuendigt. Zusatz $s=2,T=12$,
keine zweite Quelle. Nullkontrolle $s=1,T=3/4$ vor der ersten
moeglichen Ankunft bei $t=1$. Dies ist eine Konsistenzkontrolle,
kein aus Daten hergeleiteter Kausalitaetsbeweis: die endliche
Ausbreitung geht bereits in die Integrationsregel ein.

## Direkte Rechnung bei endlicher Zeit

Im dynamischen Arm ist die Matrix fuer die Wellenzahl $k$

$$
K(k)=\begin{pmatrix}k^2+a&-g\\-g&\Omega^2\end{pmatrix}.
$$

Fuer die Eigenwerte $\lambda_-<\lambda_+$ ist der Modenbeitrag
$W_s(k,T)$ die Summe der beiden folgenden Zeitintegrale mit den
Gewichten $w_-=(\Omega^2-\lambda_-)/(\lambda_+-\lambda_-)$
und $w_+=1-w_-$:

$$
I_s(\lambda,T)=\int_0^T e^{-st}\frac{\sin(\sqrt{\lambda}t)}{\sqrt{\lambda}}dt
=\frac{1-e^{-sT}[\cos(\sqrt{\lambda}T)+s\sin(\sqrt{\lambda}T)/\sqrt{\lambda}]}
{s^2+\lambda}.
$$

Beim Abspielen reagiert $m$ nicht auf den Impuls. Die sichtbare
Direktantwort bleibt $I_s(k^2+a,T)$. Im Zusatzvergleich wird
$I_s(k^2+b_*,T)$ mit $b_*=17/8$ verwendet. Keine Einsetzung des
unendlichen Laplace-Werts oder des Yukawa-Kugelfaktors als Messwert.

Fuer alle drei Arme gilt die radiale Inversion

$$
Y_s(T)=\int_0^\infty H(k)\,dk,\quad
H(k)=\frac{k^2}{12\pi}F(kR)^2\frac{\sin(kd)}{kd}W_s(k,T),\qquad
F(x)=3\frac{\sin x-x\cos x}{x^3}.
$$

Die Normierung folgt aus $V/(2\pi^2)$; $H(0)=0$ durch stetige
Fortsetzung. Beide Faktoren $F$ sind erforderlich.

**Warum kein weiterer Gitterfehler hinzukommt.** Die eindimensionale
inverse Fouriertransformierte von $F(kR)$ ist die Projektion der
normierten Kugel auf eine Achse, getragen auf $[-R,R]$. Der
Sinc-Faktor entspricht einer Gleichverteilung auf $[-d,d]$.
Die inverse Transformierte von $W_s$ ist die integrierte
eindimensionale Antwort der Wellen-/Oszillatorgleichung; wie im
[Kegelargument](../../../reference/shared_memory_retarded_receiver_2026-12-06.md)
hat sie Traeger in $[-T,T]$. Multiplikation mit $k^2$ vergroessert
den Traeger nicht. Folglich hat die inverse Transformierte des
geraden Integranden Traegerradius hoechstens $T+2R+d\le15$.
Sie ist stetig, da $H$ integrierbar ist. Bei Periode $2\pi/h=6\pi$
und $h=1/3$ trifft kein verschobenes Bild den Ursprung.
Die Fourierreihe der Periodisierung konvergiert absolut wegen
des folgenden Abfalls. Auswertung bei null liefert daher

$$
\int_0^\infty H(k)\,dk=h\sum_{j=1}^\infty H(jh).
$$

Siehe auch [Trefethen und Weideman, Korollar 5.3](https://people.maths.ox.ac.uk/trefethen/sirev56-3_385.pdf#page=20).
Die Aussage betrifft die unendliche Summe, nicht den Abbruch.

**Fehlender Hochfrequenzanteil.** Fuer $k\ge2$ ist $|F(kR)|\le24/k^2$.
Aus $e^{-sT}(1+sT)\le1$ folgt $|I_s|\le2/(s^2+\lambda)$.
Wegen der positiven Modengewichte erhaelt man im dynamischen Fall

$$
|W_s|\le\frac{2}{s^2+k^2+a-g^2/(s^2+\Omega^2)}\le\frac2{k^2}.
$$

Dieselbe letzte Schranke gilt in beiden Kontrollen. Daher
$|H(k)|\le48/(\pi k^5)$. Fuer $N=384,\ K_{\max}=Nh=128$
ist der ausgelassene Summenrest kleiner als
$12/(\pi K_{\max}^4)<4/K_{\max}^4<1.50\cdot10^{-8}$ je Messwert.
Zeitintegration geschlossen, keine Zeitdiskretisierung.

## Warum die zweite Zeitgewichtung zaehlt

Vergleichsklasse: homogene konservative skalare Gleichung
$u_{tt}-\Delta u+bu=0$, beliebiges festes $b\ge0$, keine
verborgene Anfangsvariation, gleiche Geschwindigkeit, gleiche
Einheitsmasse, Quelle und Auslese. Im unendlichen Fenster kann diese
Klasse **bei jeweils nur einer Rate** den dynamischen Wert sogar
exakt reproduzieren: $b=a-g^2/(s^2+\Omega^2)$, also $2$ fuer
$s=1$ bzw. $2.3$ fuer $s=2$. Deshalb liegt der vorab festgelegte
Vergleichswert $b_*=17/8$ zwischen beiden.

Fuer die endliche Zeit wird keine Monotonie der Schwingungen
vorausgesetzt. Nur $Y_s^b(\infty)$ nimmt streng mit $b$ ab, da
der raeumliche Kern $e^{-\sqrt{s^2+b}r}/(4\pi r)$ fuer $r>0$
streng abnimmt und beide Profile nichtnegativ sind. Die
Restintegrale begrenzen die moegliche Umkehrung:

- Bei $b\ge b_*$ ist $Y_1^b(12)-Y_1^{b_*}(12)$ hoechstens
  $2e^{-12}/\sqrt{b_*}<10^{-5}$ durch die Normschranke
  $1/\sqrt{b_*}$ fuer beide Antworten.
- Bei $0\le b\le b_*$ ist $Y_2^{b_*}(12)-Y_2^b(12)$ hoechstens
  $e^{-24}(25/4+1/(2\sqrt{b_*}))<10^{-6}$. Die erste Konstante
  folgt aus $|\sin(\omega t)/\omega|\le t$ auch bei $b=0$.

Ein Vergleichspunkt prueft damit die ganze angegebene Klasse,
nicht bloss einen von vielen Parameterwerten. Andere
Ausbreitungsgeschwindigkeiten, abweichende Quellen, weitere
Felder, Daempfung oder hoehere Ableitungen werden nicht erfasst.

## Feste Entscheidung

- [Rechenprogramm](../../../../experiments/current/reference/shared_memory_local_transfer.py)
  und [Nichtzieltests](../../../../tests/test_shared_memory_local_transfer.py).
  Ein Durchlauf mit allen drei Armen und drei Messfenstern,
  ein Thread, maximal 60 Sekunden, kein Scan, keine Wiederholung.
  Vertrauensbasis fuer elementare Funktionen und Rundung:
  mpmath.iv 1.3.0, 50 Dezimalstellen. Maximal $10^{-12}$ Breite pro
  endlicher Summe, sonst technischer Stopp. Der Bericht rundet nach
  Ergaenzung des Restes nach aussen auf Vielfache von $10^{-12}$.
- Alle drei Vorfrontintervalle muessen null enthalten. Andernfalls
  keine Interpretation. Primaer **spatial-feedback-separated**, wenn
  bei $s=1,T=12$ die dynamische Unterkante ueber $0.00072$ und
  die Abspieloberkante unter $0.00064$ liegt. Sonst die lokale
  Vorhersage als nicht bestaetigt behandeln und zuerst abgleichen.
- Nur bei primaerem Erfolg: **constant-term-excluded**, wenn auch
  nach Intervallabzug dynamisch minus Vergleich bei $s=1$ groesser
  als $10^{-5}$ und Vergleich minus dynamisch bei $s=2$ groesser
  als $10^{-6}$ ist. Sonst bleibt der Zusatzvergleich offen.
- Kein Nachweis zweier Knoten oder einer Emergenz aus FIFO. Bei
  Erfolg die trennenden Messungen als Referenz behalten, nicht
  weitere Abstaende oder Frequenzen auf groessere Effekte absuchen.

## Ergebnis des registrierten Aufrufs

[Maschinenbericht](shared_memory_local_transfer_2026-12-26.json) zu
[862c587](https://github.com/MemoryDynamics/Knoten/commit/862c587bf55f74c71207ec3f8ee164234a9db97c).
Ein Aufruf, 384 positive Stuetzstellen, keine Wiederholung. Alle
Angaben sind Einschliessungen einschliesslich Abschneidefehler,
bedingt auf die dokumentierte Rechenbasis. Vor der ersten Ankunft
liegt bei allen drei Armen null im Intervall
$[-1.4889,1.4915]\cdot10^{-8}$; die abgeschnittene Summe allein
ist nicht null.

| Arm | $Y_1(12)$ | $Y_2(12)$ |
| --- | --- | --- |
| dynamisch | [0.000756439945, 0.000756469748] | [0.000187259510, 0.000187289313] |
| abgespielt | [0.000587275744, 0.000587305547] | [0.000174688324, 0.000174718127] |
| $b_*=17/8$ | [0.000708603019, 0.000708632823] | [0.000199203358, 0.000199233162] |

**Primaer: spatial-feedback-separated.** Die dynamische Unterkante
liegt ueber 0.00072, die Abspieloberkante unter 0.00064. Der
verbleibende Abstand ist mindestens 0.000169134398.

**Zusatz: constant-term-excluded.** Bei Rate eins liegt die
dynamische Antwort mindestens 0.000047807122 ueber der Kontrolle
mit $b_*$. Bei Rate zwei liegt dieselbe Kontrolle mindestens
0.000011914045 ueber der dynamischen Antwort. Das uebersteigt
die jeweiligen Preise fuer das endliche Fenster. Kein festes
$b\ge0$ in der oben begrenzten Ein-Feld-Klasse erklaert beide
Antworten. Das ist keine eindeutige Identifikation des Speichers
unter allen moeglichen Alternativen.

[Archivpruefung](../../../../tests/test_local_transfer_archive.py):
Intervallentscheidungen und Hochfrequenzzuschlag aus dem Bericht,
ohne Neuberechnung der Zielsummen.

**Lernpunkt:** Die lineare Feldreferenz unterscheidet lokal eine
dynamische Rueckwirkung vom Abspielen und von einem festen
Rueckstellterm; fuer eine Herleitung aus FIFO zuerst die
[unabhaengige Erneuerung raeumlicher Moden](../../../reference/fifo_harmonic_renewal_2026-12-26.md)
pruefen. Kugelgebiete sind hier Messvolumen, keine Teilchen.
