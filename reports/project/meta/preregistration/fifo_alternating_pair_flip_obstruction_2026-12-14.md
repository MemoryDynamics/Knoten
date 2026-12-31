# Gate FIFO-PAIR-FLIP-01: stabiler Viererwechsel aus einem Zweierwechsel?

Praeregistrierung vom 2026-12-14. Der [bekannte Zweipunktwechsel](../../../reference/fifo_finite_alternating_pair_2026-12-03.md)
hat zwei Besuchsorte, aber keine lokale Form. Der [exakte Viererwechsel](../../../reference/fifo_alternating_dimers_2026-12-06.md)
hat zwei ausgedehnte Besuchsbereiche, ist an seiner konstruierten
Stelle aber instabil. Hier wird die naechstliegende Bruecke geprueft:
Kann ein **stabiler** absoluter Vierzyklus lokal durch Verdopplung eines
exakten Zweierwechsels entstehen? Die Regel und die Zahl der Schreiber
bleiben gleich. Untersucht wird nur die lineare Zugangsstelle, keine
neue Zielbahn und kein Stabilitaetsscan.

## Notwendige Resonanz

Rauschfreie skalare Delta-Ablage in mindestens zwei Dimensionen.
Der feste endliche Horizont ist $H$, $w_j=Cq^j$, $C>0$, $0<q<1$,
und $\nabla K(d)=\phi(\|d\|)d$ sei glatt genug fuer eine stetige
Linearisierung. Beim Wechsel zweier verschiedener Punkte im Abstand
$r$ gilt $\eta\phi(r)\sum_{j\,\mathrm{ungerade}}w_j=1$. Der native
Jacobi-Operator ist an beiden Phasen gleich: Die Kraftableitung ist
gerade in der Ortsdifferenz. Bezeichne den gemeinsamen Schreib-Jacobi
mit $M$; der Zweischritt hat die Ableitung $M^2$.

Wenn ein Zyklus des Zweischritts auf den Zweierwechsel zulaufen soll,
muss $M^2$ einen Multiplikator $-1$ haben. Das folgt auch ohne
Generizitaet: Die Differenz der zwei nahen Punkte wird vom Zweischritt
negiert; nach Normierung und Grenzuebergang ergibt sie einen
$-1$-Eigenvektor. Der Einzelschritt braucht also $\lambda=\pm i$.
Die [Flip-Normalform bei Kuznetsov](https://link.springer.com/book/10.1007/978-1-4757-3978-7)
liefert den allgemeinen Bifurkationskontext, nicht die folgende
FIFO-spezifische Stabilitaetsschranke.

Schreibe $a=\eta\phi(0)$ und $b_\parallel=\eta[\phi(r)+r\phi'(r)]$.
Quer lautet der ungerade Kraftfaktor $b_\perp=1/O$, wobei
$O=O_1+O_3$ mit $O_k=\sum_{j\equiv k\bmod 4}w_j$ fuer $k=1,3$.
Setze $E_2=\sum_{j\equiv2\bmod4}w_j$. Die charakteristische Gleichung
eines Blocks ist bei $\lambda\ne0$

$$
F(\lambda)=\lambda-1+a\sum_{j\,\mathrm{gerade}}w_j(1-\lambda^{-j})
 + b\sum_{j\,\mathrm{ungerade}}w_j(1-\lambda^{-j})=0.
$$

Aus Real- und Imaginaerteil bei $i$ folgt notwendig

$$
b=-1/(O_1-O_3),\qquad a=O_1/[E_2(O_1-O_3)].
$$

Fuer jedes geometrische Altersprofil gilt $O_1-O_3>0$. Weil
$b_\perp>0$, kann die Resonanz nur laengs auftreten. Bei $H=2$ gibt es
keine gerade aktive Altersstufe und keinen solchen Flip.

## Warum die Querinstabilitaet vorher da ist

Quer ist $F_\perp(-1)=0$ die neutrale Drehung. Sei
$E^{(1)}=\sum_{j\,\mathrm{gerade}}jw_j$ und
$O^{(1)}=\sum_{j\,\mathrm{ungerade}}jw_j$. Am moeglichen Flip gilt

$$
F'_\perp(-1)=1-aE^{(1)}+O^{(1)}/O.
$$

Setze $p=q^2$, $N=\lfloor H/2\rfloor$, $L=\lfloor(H-1)/2\rfloor$,
$S_N=\sum_{k=0}^{N-1}p^k$, $T_N=\sum_{k=0}^{N-1}(-p)^k$,
$U_N=\sum_{0\le k<N,\,k\,\mathrm{gerade}}p^k$ und
$K_N=\sum_{k=0}^{N-1}(k+1)p^k$; gleichartige Summen mit Index $L$.
Die gesuchte strikte Negativitaet ist aequivalent zu

$$
\frac{U_N K_L}{U_L T_N}>\frac{K_N}{S_N}.
$$

Bei ungeradem $H\ge5$ ist $L=N$ und $S_N>T_N$. Bei geradem
$H=2N\ge4$ ist $U_N/U_L\ge1$. Es genuegt dann
$K_L S_N-K_N T_N=2K_L V_N-Np^{N-1}T_N>0$,
mit $V_N=\sum_{0\le k<N,\,k\,\mathrm{ungerade}}p^k$.
Fuer gerades $N$ gilt $2V_N\ge Np^{N-1}$, $K_L\ge1>T_N$.
Fuer ungerades $N\ge3$ gilt $2V_N\ge (N-1)p^{N-2}$ und
$(N-1)K_L\ge(N-1)(1+2p)>Np\ge NpT_N$.

Damit ist fuer **jedes $H\ge4$** am longitudinalen Flip
$F'_\perp(-1)<0$. Direkt links von $-1$ ist dann $F_\perp>0$, bei
$\lambda\to-\infty$ ist $F_\perp\to-\infty$. Es existiert ein
weiterer Quer-Multiplikator $\lambda<-1$. Sein Vier-Schreibschritt
hat Betrag groesser als eins und bleibt bei hinreichend nahen
Vierzyklen ausserhalb des Einheitskreises. Bei $H=3$ liefert dieselbe
Rechnung nur Gleichheit: zusaetzlicher transversaler Einheitsbetrag,
kein strikt instabiler Querzeuge. Der Satz schliesst dort keine
nichtlineare Ausnahme aus. Auch fuer $H\ge4$ ist er kein Ausschluss
weit entfernter Vierzyklen, relativer Zyklen oder anderer Besuchsplaene.

## Feste native Gegenrechnung

Aktenstand `9ce9dbf6f387a34b7251ebe984fcaa89bf33b3ef`, $d=2$, $H=4$,
$K(d)=-\exp(-\|d\|^2/2)$, Speichermasse 1. Kein Mischkernel-Fit.
Der einzige Referenzpunkt folgt analytisch durch Einsetzen in
die beiden Resonanzbedingungen:

$$
e^{-1/(1-q^2)}=q(1-q^2)/(1+q^2),\quad
r=\sqrt{2/(1-q^2)},\qquad
\eta=1/[q(w_1-w_3)].
$$

Der [Runner](../../../../experiments/current/reference/fifo_pair_flip_obstruction.py)
loest nur diese eine Gleichung durch 60 Bisektionsschritte auf
$[1/4,1/2]$. Das ist die Konstruktion der Referenz, kein Bahnsuchlauf.
Er berechnet beide nativen Einzelschreibschnitte und ihre zentrierten
Differenzen mit Schrittweite $10^{-6}$ im vollen Historienraum.
Positivkontrolle: exakter Wechsel und Wurzelresiduum bis $10^{-12}$,
Jacobi-Abgleich bis $10^{-8}$ mit dem abgeleiteten Block. Bei
gueltiger Kontrolle: `flip-obstruction-pass` falls der longitudinale
Zweischritt innerhalb $10^{-8}$ an $-1$ liegt und der transversale
Vier-Schreibschritt Spektralradius mindestens 1.30 hat, bei negativer
charakteristischer Ableitung. Andernfalls `inconclusive`. Ein Aufruf,
ein CPU-Thread, hoechstens 30 Sekunden, maximal 34 eigenstaendige
Ein-Schritt-Auswertungen; keine simulierte Zeitreihe.

## Ergebnis des freigegebenen Aufrufs

**`flip-obstruction-pass`.** Der festgelegte native Referenzpunkt
liegt bei $q=0.42525849855$, $r=1.56254271739$ und
$\eta=11.74506004295$. Der exakte Ortswechsel stimmt bis
$4.45\times10^{-16}$, die zentrierte native Schreibableitung stimmt
mit dem analytischen Block bis $1.96\times10^{-10}$ ueberein. Im
Zweischritt liegt der longitudinale Flip-Multiplikator innerhalb
$2.07\times10^{-10}$ von $-1$. Quer ergibt der **Vier-Schreibschritt**
Spektralradius **1.35449767558**, nicht eine weitere neutrale Drehung.
Der [Maschinenbericht](fifo_alternating_pair_flip_obstruction_2026-12-14.json)
ist archiviert.

Eine getrennte Dezimalrechnung mit 60 Stellen benutzte beim festen
$H=4$ den expliziten Querfaktor
$\lambda^2+[1/(1-q^2)]\lambda+q^2/(1+q^2)$ neben den neutralen
Wurzeln $\pm1$. Sie liefert $\lambda=-1.07880901270215$ und
$\lambda^4=1.35449767562588$. Die Differenz zur nativen Ableitung
betraegt unter $4.28\times10^{-11}$. Dieser eine Abgleich prueft
nicht alle Horizonte; deren Ausschluss oben ist analytisch.

**Gelernt:** Ein stabiler absoluter Vierzyklus kann bei $H\ge4$
nicht durch die lokale Verdopplung eines exakten Zweipunktwechsels
in dieser skalaren Regel gewonnen werden. Keine Suche nach solchen
lokalen Vierzyklen durch groessere Horizonte oder Gain-Scans.

### Gezielte offene Grenze bei drei Plaetzen

Hier wird kein weiterer Lauf geoeffnet. Am reinen attraktiven
Einheitsgauss liegt die formale Resonanz fuer $H=3$ bei
$q=e^{-1}$, $r=\sqrt2$, $\eta=1/w_2$. Fuer einen existierenden
kollinearen Vierzyklus mit zwei internen Abstaenden $r_A,r_B$ gilt
eine einfache notwendige Stabilitaetsbedingung. Die transversale
Dreiplatz-Update-Matrix hat Determinante
$c_2(n)=\eta w_2\phi(|x_n-x_{n-2}|)$. Ueber vier Writes ist der
Determinantenfaktor $[\eta^2w_2^2\phi(r_A)\phi(r_B)]^2$.
Translation und starre Drehung liefern zwei unabhaengige
Vier-Schritt-Eigenvektoren mit Faktor eins (konstante und
kollineare periodische Folge). Der Determinantenfaktor ist daher
der verbleibende transversale Multiplikator. Ein lokal anziehender
Kandidat muss hier strikt unter eins liegen und zusaetzlich die
longitudinale Stabilitaet und die Form-/Praeparationskriterien
bestehen. Das ist eine Pruefbedingung, kein Existenzbeweis.
