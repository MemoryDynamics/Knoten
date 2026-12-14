# Gate FIFO-PAIR-H3-01: der offene Drei-Platz-Viererwechsel

Praeregistrierung vom 2026-12-14. Der [Flip-Test fuer vier oder mehr Slots](fifo_alternating_pair_flip_obstruction_2026-12-14.md#ergebnis-des-freigegebenen-aufrufs)
liess den degenerierten Drei-Platz-Fall offen. Hier wird der
kollineare astnahe Viererwechsel fuer den reinen attraktiven
Einheitsgauss analytisch klassifiziert und an genau einem daraus
festgelegten nativen Punkt geprueft. Kein Parameterscan, kein
Rausch- oder Formationslauf. In der Pruefung bleibt die native
Schreibregel unveraendert; der Ast hat nur einen Konstruktionsparameter.

## Die vierte Periode spaltet nur einen Ort

Setze $H=3$, $f(d)=d\,e^{-d^2/2}$, $A=\eta w_1$, $B=\eta w_2=qA$.
Fuer die kollinearen Inkremente gilt exakt

$$
d_{n+1}=-A f(d_n)-B f(d_n+d_{n-1}).
$$

Bei einem absoluten Vierzyklus in der Naehe des Zweierwechsels
schreiben sich die Inkremente als $(r+u,-r+v,r-u,-r-v)$,
weil ihre Summe null ist. Die vier Terme $f(d_n+d_{n-1})$
heben sich in der Summe paarweise auf. Notwendig ist folglich

$$
f(r+u)+f(r-u)=f(r+v)+f(r-v).
$$

Nahe $r=\sqrt2$ ist $f''(r)<0$ und hat in einer ganzen Umgebung
dasselbe Vorzeichen. Fuer festes $r$ ist die rechte bzw. linke
Summe daher streng monoton in $|v|$ bzw. $|u|$. Es folgt $|u|=|v|$.
Jede nichttriviale Loesung hat damit, bis auf Wahl der Phase,
Translation und Spiegelung, die vier Positionen **$(0,a,0,b)$**
mit $a,b>0$ und $a\ne b$. Einer der beiden alternierenden
Besuchsbereiche bleibt ein Punkt. Dieses Argument noetigt noch
keine Stabilitaet und verlangt nicht, dass die vier Einzelwrites
einzeln affin von $u$ oder $v$ abhaengen. Es gilt allgemeiner,
solange das ungerade Kraftprofil $f$ die lokale strikte Konkavitaet
oder Konvexitaet in der genannten Summe besitzt.

## Exakter Ast und Querinstabilitaet

Die drei unabhaengigen Kopfgleichungen sind $a=A f(b)$,
$b=A f(a)$ und $a-b=B f(a-b)$. Schreibe $m=(a+b)/2$,
$s=(a-b)/(a+b)>0$. Dann erhaelt man ohne Parametersuche

$$
m^2=2\frac{\operatorname{atanh}(s)}s,\qquad
a=m(1+s),\quad b=m(1-s),\quad
A=e^{(a^2+b^2)/4},\quad B=e^{(a-b)^2/2}.
$$

Die drei Kopfgleichungen sind damit auch hinreichend. Auf dem
Ast ist $\log q=(3s^2-1)\operatorname{atanh}(s)/s$. Fuer
$0<s<1/\sqrt3$ gilt
$\operatorname{atanh}(s)/s=\int_0^1(1-s^2 t^2)^{-1}dt <1/(1-s^2)$
und damit $-1<\log q<0$. **Bei festgehaltenem Resonanzwert
$q=e^{-1}$ gibt es also keinen nichttrivialen solchen Ast.**
Wenn $q$ nach der Astgleichung mitgeht, existiert der einseitig
aufgespaltene Vierzyklus. Sein verbleibender transversaler
Multiplikator nach Translation und Rotation ist ueber vier Writes

$$
\mu_\perp=[B\,B e^{-(a-b)^2/2}]^2=B^2=e^{(a-b)^2}>1.
$$

Hier sind die Alters-2-Abstaende abwechselnd null und $|a-b|$.
Der Multiplikator folgt aus der Determinante des transversalen
Historienblocks. Die zwei neutralen Richtungen bestehen, weil
beide Punkte nicht zusammenfallen und die Regel translations-
und rotationsaequivariant ist. Kein Schluss auf nichtkollineare
Vierzyklen oder auf einen Kernel mit anderem Vorzeichenverlauf.

## Native Gegenrechnung

Ein im Voraus festgelegter Punkt $s=1/16$, $d=2$, Speichermasse 1,
Delta-Ablage, attraktive Breite und Amplitude 1 und keine Repulsion.
$q$ und $\eta=A/w_1$ folgen aus der obigen Astgleichung, keine
zusaetzliche Abstimmung. Eingefrorenes natives `src` am Stand
`9ce9dbf6f387a34b7251ebe984fcaa89bf33b3ef`.

Der [Runner](../../../../experiments/current/reference/fifo_pair_three_slot_branch.py)
prueft die vier Kopf- und Schreibgleichungen direkt, dann die
vier Ableitungen mit zentrierten Differenzen (Schritt $10^{-6}$).
Maximal 52 native Ein-Schritt-Auswertungen, ein Aufruf, ein
CPU-Thread, hoechstens 30 Sekunden, keine fortgeschriebene Bahn.
Die [Vorabtests](../../../../tests/test_fifo_pair_three_slot_branch.py)
pruefen die drei Gleichungen an anderen rein algebraischen Punkten.

Gueltigkeit: Write-Fehler unter $10^{-12}$, Quer-/Laengsmischung
und zwei Querneutralen bis $10^{-8}$. Bei gueltiger Kontrolle
`one-sided-branch-pass`, falls der native vier-Schritt-Querfaktor
bis $10^{-8}$ mit $e^{(a-b)^2}$ uebereinstimmt und mindestens
$1.025$ betraegt; andernfalls `inconclusive`. Ein Pass stuetzt
den instabilen einseitigen Ast und schliesst keine anderen
Paararchitekturen aus. Er ist kein Paar- oder Stabilitaetspass.

## Ergebnis des freigegebenen Aufrufs

**`one-sided-branch-pass`.** Der native Viererwechsel schreibt
$(0,1.50358215,0,1.32669013)$ bei $q=0.37173609$ und
$\eta=11.69992651$. Der groesste Write-Fehler liegt unter
$2.23\times10^{-16}$, die Abweichung der zwei neutralen
Quermultiplikatoren von eins unter $2.57\times10^{-10}$. Der
nichtneutrale Querfaktor betraegt **1.03178548851** im nativen
Vier-Schreibschritt, gegen $1.03178548877$ aus dem Produkt.

Der [Maschinenbericht](fifo_alternating_pair_three_slot_branch_2026-12-14.json)
ist archiviert. Eine getrennte Rechnung mit 60 Dezimalstellen
rekonstruierte die vier exakten Writes und den Produktfaktor
aus dem radialen Kraftprofil. Der Abstand zum nativen Faktor
ist kleiner als $2.67\times10^{-10}$. Kein weiterer nativer Aufruf.

**Gelernt:** Bei der lokalen kollinearen Verdopplung am Drei-Platz-
Gauss-Referenzfall erhaelt man keinen stabilen, beidseitig
ausgedehnten Traeger. Dies schliesst zusammen mit dem Flip-Gate
den untersuchten kurzen lokalen Zugang, nicht das gesamte
Ein-Schreiber-Modell und nicht beliebige Paarbildung.
