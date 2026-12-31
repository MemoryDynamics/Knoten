# Reicht verborgene Bewegung fuer den Quantenimpuls?

Stand 2026-12-31. **Analytischer Ausschluss fuer eine definierte
Auslese**, kein neuer Ziellauf. [REF-ASSIGN-01](../project/meta/preregistration/fifo_hidden_assignment_2026-12-31.md)
und [REF-SHIFT-01](../project/meta/preregistration/fifo_critical_initial_shift_2026-12-31.md)
zeigen, warum die Verteilung der Geschwindigkeiten und ihre
Zuordnung zum Ort wichtig sind. Koennte die richtige Verteilung
allein bereits die benoetigte Quantenwirkung tragen?

**Nein fuer den folgenden Vergleich.** Im langsam bewegten
kritischen Mehrschreibermodell mit fester Gesamtlesestaerke und
Doppelkern kann kein Mischen klassischer Kopfgeschwindigkeiten
die Impulsbilanz aller glatten Schroedinger-Poisson-Daten liefern.
Wir geben eine positive Dichte ohne Knotenstellen an, bei der
auch maximale Anziehung des vorhandenen Kerns zu schwach ist.
Es geht um eine gemittelte, messbare Aenderung des Stroms, nicht
um die Eindeutigkeit eines lokalen Spannungstensors.

## 1. Was miteinander verglichen wird

Im dreidimensionalen **Referenzraum** schreibe $x=(s,z)$ mit
$z\in\mathbb R^2$. Dichte $\rho$ mit Integral eins, Strom $j$,
positive Laenge $L$. Messe den gewichteten Normalimpuls je
Masseneinheit

$$
I=\int \Theta(s/L)j_s(x)\,dx,\qquad
\Theta(u)=\int_{-\infty}^u w(v)\,dv,\qquad
w(v)=\frac{15}{4}(1-16v^2)_+^2 .
$$

$\Theta$ steigt von null auf eins. Sie ersetzt einen scharfen
Schnitt in eine linke und rechte Haelfte. Im Teilchenvergleich
ist $I$ die entsprechend gewichtete, massengemittelte
Geschwindigkeit. **Vorausgesetzt** ist, dass eben diese Dichte
und dieser Strom die zu vergleichenden Grossen sind. Weder
dreidimensionaler Raum noch ein Messgesetz werden hier hergeleitet.

Waehle zwei breite Maxima entlang $s$, quer dazu ein einziges
Gaussprofil der Breite $R$:

$$
\rho_{L,R}(s,z)=\frac{g(s/L)}{L}
 \frac{e^{-|z|^2/(2R^2)}}{2\pi R^2},\qquad
g(u)=\frac{e^{-(u-2)^2/2}+e^{-(u+2)^2/2}}{2\sqrt{2\pi}} .
$$

Der Anfangsstrom ist null. Wir vergroessern **nur** $R$,
bei festem $L$, Gesamtmasse, Kopplung und festen Einheiten.

## 2. Die benoetigte Antwort

Als [Gleichungsbenchmark](fls_schrodinger_poisson_bridge_2026-12-12.md)
nehmen wir mit festem $\nu>0$ (im quantenmechanischen Vergleich
$\hbar/m$) und $G\ge0$

$$
i\nu\partial_t\psi=-\tfrac12\nu^2\Delta\psi+\Phi\psi,\qquad
\Delta\Phi=4\pi G|\psi|^2,\quad \Phi(\infty)=0,\qquad
\psi_0=\sqrt{\rho_{L,R}},\quad j=\nu\,\mathrm{Im}(\psi^*\nabla\psi).
$$

Dies ist ein nichtrelativistischer, selbstkonsistenter Vergleich,
kein Postulat einer universellen Einteilchengravitation.
Direktes Differenzieren von $j$ bei reeller Anfangswelle und
partielle Integration liefern

$$
\dot I(0)=\int \frac{w(s/L)}{L}
 \nu^2\left[(\partial_s\sqrt\rho)^2-\tfrac14\partial_s^2\rho\right]dx
 -\int\Theta(s/L)\rho\,\partial_s\Phi\,dx .
$$

Die erste eckige Klammer ist
$-\rho\,\partial_s^2\log\rho/4$. Sie kann negativ sein, obwohl
eine gewoehnliche Geschwindigkeitsvarianz nie negativ ist.
Vgl. [Feyereisen (2015)](https://doi.org/10.1007/s10701-015-9885-6)
zur schwachen Impulsvarianz an nichtverschwindenden Minima.
Hier verwenden wir keine negative Wahrscheinlichkeit.

Auf dem Traeger von $w$ gilt
$(\log g)''=4\,\mathrm{sech}^2(2u)-1\ge4\,\mathrm{sech}^2(1/2)-1>0$
und $g(u)\ge g(0)$. Der Potentialanteil ist durch paarweises
Vertauschen von $x$ und $x'$ gleich

$$
-\frac G2\iint\rho(x)\rho(x')
\frac{(\Theta(s/L)-\Theta(s'/L))(s-s')}{|x-x'|^3}\,dx\,dx'\le0 .
$$

Wegen $\int w=1$ folgt fuer **jede** Querbreite

$$
\dot I_{\rm SP}(0)\le-Q,\qquad
Q=\frac{\nu^2}{4L^3}\frac{e^{-2}}{\sqrt{2\pi}}
 [4\,\mathrm{sech}^2(1/2)-1]>0 .
$$

Der Konflikt besteht schon fuer $G=0$. Gemeinsame, exakt gleiche
aeussere Potentialkraefte auf beiden Seiten wuerden aus der
Differenz herausfallen.

## 3. Was das endliche FIFO liefern kann

Nutze die [kritische Mehrschreiberregel](fifo_critical_collective_limit_2026-12-30.md)
fuer $P\ge2$ Koepfe mit $H=3$, ohne frische Innovationen, festem
$\chi>0$ und $K(r)=e^{-r^2/2}-(7/2)e^{-r^2/18}$. Setze die freie
gemeinsame Normierung auf eins: $M_i=B_i W_i$, $p_i=M_i/\sum_j M_j$,
$\bar M=P^{-1}\sum_i M_i$. Die endlich vielen zugelassenen Typen
haben positive Gewichte und $B_i\ge B_{\min}>0$. Benutze
[die korrigierten Koordinaten](../project/meta/preregistration/fifo_critical_initial_shift_2026-12-31.md#feste-langsame-zeit)
$Y_i,U_i$ und schreibe $S_i=Y_{i,s}$, $\theta_i=\Theta(S_i/L)$.
Messwert $I_n=\sum_i p_i\theta_i U_{i,s}$ zur Zeit $n\delta$.

Der erste Schritt der Bilanz ist exakt. Mit Plus fuer den neuen
Zustand und $S_i^+-S_i=\delta U_{i,s}^+$ gilt

$$
\frac{I_{n+1}-I_n}{\delta}=
\underbrace{\sum_i p_i
\frac{(\theta_i^+-\theta_i)(S_i^+-S_i)}{\delta^2}}_{\ge0}
+\sum_i p_i\theta_i\frac{U_{i,s}^+-U_{i,s}}{\delta}.
$$

Das Vorzeichen haengt weder von Unabhaengigkeit noch von einer
kalten, einwertigen Geschwindigkeit ab. Auch korrelierte Gegenstroeme
koennen diesen ersten Beitrag nicht negativ machen.

Fuer alle alten Schritte von Norm hoechstens $\delta V$ gilt
mit $\lambda_i=1-1/B_i$, $\lambda_*=\max_i\lambda_i$,

$$
\frac{U_i^+-U_i}{\delta}
=-\frac{\chi}{B_i(P-1)}\sum_{j\ne i}W_j\nabla K(Y_i-Y_j)
+e_i,\qquad \|e_i\|\le\delta C(V).
$$

Eine explizite, nicht optimierte Konstante ist

$$
C(V)=\max_i\frac{(1/2+7/324)\mu_{3i} V^3}
 {\kappa\mu_{1i} B_i}
+\frac{\chi(1+7/18)V}{B_{\min}}
 \max_j(2\lambda_*W_j+\mu_{1j}) .
$$

Tatsaechlich ist $|\kappa-c(r)|\le(1/2+7/324)r^2$.
Die Projektion dividiert den Selbstrest durch $B_i\delta^2$.
Jeder Kreuzabstand weicht von $Y_i-Y_j$ um hoechstens
$(2\lambda_*+\ell)\delta V$ im Alter $\ell$ ab und der Gradient
ist global $(1+7/18)$-Lipschitz. Das gibt die beiden Terme.

In der verbleibenden Paarwirkung sind $p_i W_j/B_i$ und
$p_j W_i/B_j$ gleich. Durch Vertauschen der beiden Koepfe
tritt deshalb der Faktor $(\theta_i-\theta_j)(S_i-S_j)$ auf.
Der repulsive Anteil ist nichtnegativ. Fuer den attraktiven
Anteil verwenden wir $|\theta_i-\theta_j|\le1$ und
$|s|e^{-s^2/18}\le3/\sqrt e$. Mit $z_i=Y_{i,\perp}$ als
Querort und

$$
D_P=\sum_{i,j}p_i p_j\exp(-|z_i-z_j|^2/18)
$$

erhalten wir die **endliche untere Schranke**

$$
\frac{I_{n+1}-I_n}{\delta}\ge
-\frac{\chi\bar M}{2 B_{\min}^2}\frac{P}{P-1}
 \frac{7}{6\sqrt e}D_P-\delta C(V).
$$

Die Diagonale in $D_P$ macht die Schranke nur grober. Bis hier
ist keine Dichteannahme noetig, nicht einmal ein Grenzwert.
Anders als beim Grenzsystem bleiben die Altersfehler explizit.

## 4. Die Luecke

Wenn die empirischen massengewichteten Ortsmasse gegen
$\rho_{L,R}$ konvergieren, konvergiert $D_P$ gegen
$9/(9+2R^2)$: Der Integrand ist beschraenkt und stetig und die
Differenz zweier Punkte unter dem Produktmass hat quer Varianz
$2R^2$ je Richtung. Das Produktmass ist hier eine algebraische
Doppelsumme, **keine** Annahme statistisch unabhaengiger Quellen.

Bei beschraenktem $V$, $P\to\infty$ und $\delta\to0$ ist daher
mit $M_*=\max_i M_i$ die untere Grenze mindestens $-A_R$, wobei

$$
A_R=\frac{\chi M_*}{2 B_{\min}^2}\frac{7}{6\sqrt e}
 \frac9{9+2R^2}\ \longrightarrow\ 0 .
$$

Fuer $A_R<Q$ sind die Antworten getrennt. Beispiel in festen
Modell-Einheiten: $\chi=\nu=L=1$, nur Typ A mit $W=7/8$,
$B=5/4$, $R=16$. Dann $A_R<0.004279$, $Q>0.028963$.
Es gibt keine Anpassung der Geschwindigkeit, die die Luecke von
mehr als $0.02468$ schliessen kann. Bei anderen festen positiven
Einheiten kann die benoetigte Querbreite anders sein.

**Nicht nur ein Austausch von Ableitungen und Grenzwerten.**
Bei gleichmaessig beschraenkten Startgeschwindigkeiten bleiben
die skalierten Schritte auf einem festen kurzen Zeitintervall
gleichmaessig beschraenkt (siehe die Mehrquellenrechnung).
$D_P$ aendert sich wegen der Lipschitz-Schranke seiner
Gaussfunktion und der beschraenkten Geschwindigkeiten um
hoechstens $O(t)$. Summiert man die endliche Schranke bis
$\lfloor t/\delta\rfloor$, so ist der untere Grenzwert der
Impulsaenderung mindestens $-A_R t-O(t^2)$. Die glatte
Referenz verlangt hoechstens $-Qt+o(t)$. Bei strikt positiver
Luecke kann also schon auf einem kurzen festen Zeitintervall
nicht derselbe Stromverlauf entstehen.

## Was ausgeschlossen ist und was nicht

- Kein universeller Abschluss dieses **fest skalierten** Modells
  als Schroedinger-Poisson-Dynamik bei positiver fester
  Wirkungsskala, wenn korrigierte Kopfmasse und Kopfstrom die
  ganze Dichte und den ganzen Strom tragen. Das Beispiel verlangt
  nur eine glatte Anfangswelle ohne Nullstellen und die richtige
  Antwort fuer alle Querbreiten.
- Keine Aussage gegen spezielle gebundene Zustaende, andere
  Observablen, einen zusaetzlichen Spannungstraeger im Gedaechtnis,
  andere Skalen oder dynamische Felder. Wer eine weitere Spannung
  postuliert, muss fuer dieses Beispiel mindestens die fehlende
  **negative** Rate $Q-A_R$ im Betrag liefern und ihre Bilanz
  herleiten. Ein weiteres positives Geschwindigkeitsmoment allein
  reicht nicht.
- Keine Widerlegung semiklassischer Naeherungen:
  [Mocz et al.](https://arxiv.org/abs/1801.03507) untersuchen die
  Korrespondenz im Limes kleiner Wirkung; hier bleibt $\nu$ fest.
  Auch ein Treffen dieser einen Antwort waere weder eine Herleitung
  von Quantisierung noch von relativistischer Gravitation.

[Algebraische Tests](../../tests/test_fifo_collective_momentum_gap.py)
kontrollieren den Impulsfluss, das Profil und die Konstanten.
Der nachfolgende [3D-Abgleich](../project/meta/preregistration/fifo_transverse_momentum_2026-12-31.md#ergebnis-des-registrierten-aufrufs)
prueft den endlichen Ausdruck an 1850 Koepfen mit und ohne
Gegenstroeme. Er bestaetigt die Richtung des Transportbeitrags
am festgelegten Raster. Die Aussage fuer beliebige beschraenkte
Geschwindigkeiten und die Grenzaussage bleiben analytisch.
