# Drei Ortsmessungen statt einer Annahme ueber den Strom

Stand 2026-12-31. **Analytischer Vergleich.** Die
[Impulsgrenze](fifo_collective_momentum_gap_2026-12-31.md)
hat den korrigierten Kopfstrom mit dem ganzen Strom identifiziert.
Hier faellt diese Annahme weg. Wir benoetigen nur eine Dichte,
die sich ueber die vorhandenen FIFO-Marken verteilt.

**Ergebnis.** Im langsam bewegten kritischen Kollektiv mit fester
Speicherlaenge und festem Doppelkern kann auch eine beliebige
zeitabhaengige, positive Umverteilung der Masse jedes Kopfes
ueber seine Marken die folgende freie Wellenentwicklung im Grenzwert nicht
wiedergeben. Die Grenze gilt fuer drei feste, getrennte Zeiten,
nicht nur fuer die Ableitung zum Start. Sie ist gleichmaessig
in der Kopfzahl. Ein zusaetzlicher Strom, der die Dichte
unveraendert laesst, kann den Test nicht beeinflussen.

## 1. Was ein Altersstrom aendern kann

Fuer eine Ebene mit Normalkoordinate $s$ sei
$h(s)=|s|/2$ und $D(t)=\int h(s)\rho_t(dx)$ bei Gesamtmasse eins.
Die zeitliche Aenderung von $D$ haengt bei gueltiger Kontinuitaet
nur vom Strom gepaart mit $\nabla h$ ab. Fuer integrierbare
Stroeme und endliche erste Momente folgt dies durch Glaettung
und Abschneiden von $h$. Zwei verschiedene solche Stroeme mit
derselben Dichtegeschichte koennen hier keinen Unterschied
machen. Insbesondere genuegt die
[Nichteindeutigkeit des FIFO-Stroms](memory_current_invariants_2026-11-04.md)
nicht. Wir verwenden unten sogar nur die Dichtewerte.

Bei $H=3$ sieht man auch direkt die Grenze regulaerer
Geschwindigkeitsauslesen. Seien die skalierten Schritte
$u_n=(x_{n+1}-x_n)/\delta$ gleichmaessig beschraenkt.
Eine pro Kopf ausgelesene Geschwindigkeit $J_n$ sei eine
**gleichmaessig** Lipschitz-stetige Funktion der beiden letzten
skalierten Schritte (eventuell mit weiteren festen Parametern)
mit $J(u,u)=u$. Aus der
[geometrischen Rekursion](../project/meta/preregistration/fifo_hidden_assignment_2026-12-31.md#einordnung-nach-dem-lauf-was-ist-verborgen)
folgt $\|u_{n-1}-u_{n-2}\|\le C(\delta+q^n)$, $q=B-1<1$.
Die projizierte Geschwindigkeit $U_n$ liegt zwischen beiden.
Also $\|J_n-U_n\|\le C'(\delta+q^n)$. Fuer beliebige
normierte Linearkombinationen mit beschraenkter Summe der
Absolutgewichte gilt dies sogar bei variablen Gewichten.
Die Summe ueber ein festes langsames Intervall mit Faktor
$\delta$ ist $O(\delta)$, obwohl am ersten Schritt eine
endliche Abweichung moeglich ist. **Beschraenktheit allein**
ohne Regularitaet genuegt fuer eine beliebige nichtlineare
Stromformel nicht. Die nachfolgende Dichtegrenze braucht kein
solches Stromgesetz.

## 2. Schranke fuer drei Zeitpunkte

Es gilt die [kritische Mehrschreiberregel](fifo_critical_collective_limit_2026-12-30.md)
ohne frische Innovationen, mit $P\ge2$ Schreibern, endlich vielen
Typen, festem $H=m+1\ge2$, nichtnegativen Gewichten und
$\mu_{1i}>0$. Kreuzstaerke $\chi\delta^2/(P-1)$, $\chi>0$.
Setze $M_i=B_iW_i$, $p_i=M_i/\sum_jM_j$. Fuer jeden Kopf
unterdruecken wir zunaechst den Index $i$. Mit den
[Alterskoeffizienten](fifo_critical_head_inertia_2026-12-30.md#1-antwort-auf-einen-einzelnen-kraftimpuls)
gilt

$$
q_j=\sum_{\ell=j}^m w_\ell/\mu_1,\quad
b_j=\sum_{k=j}^m q_k,\quad B=\sum_{j=1}^m b_j,\quad
Y_n=\frac1B\sum_{j=1}^m b_j x_{n-j+1},\quad
U_n=\frac1B\sum_{j=1}^m b_j u_{n-j}.
$$

Damit ist $Y_{n+1}-Y_n=\delta U_{n+1}$ **exakt**, nicht
erst im Grenzwert. Fuer $H=3$ ist das die
[Startortkorrektur](../project/meta/preregistration/fifo_critical_initial_shift_2026-12-31.md).
Schreibe $S_{i,n}=Y_{i,n,s}$ und $D_n=\sum_i p_i h(S_{i,n})$.
Mit $\theta_i=\mathrm{sign}(S_{i,n})/2$ (null bei null) liefert
die Stuetzgerade der konvexen Funktion $h$ an jedem mittleren Ort

$$
\frac{D_{n+1}-2D_n+D_{n-1}}{\delta^2}
\ge \sum_i p_i\theta_i
\frac{U_{i,n+1,s}-U_{i,n,s}}{\delta}\ge -A_n-\delta C(V).
$$

Hier genuegt $|u|\le V$ fuer die jeweils alten Schritte. In
der [endlichen Impulsgrenze](fifo_collective_momentum_gap_2026-12-31.md#3-was-das-endliche-fifo-liefern-kann)
wurden nur Monotonie und Schwankungsbreite eins der Gewichte
sowie ein beschraenkter Betrag gebraucht. Fuer die zentrierte
Wahl genuegt sogar der halbe Rest. Explizit, mit $z_i$ dem
Queranteil von $Y_{i,n}$, $\overline M=P^{-1}\sum_i M_i$,

$$
A_n=\frac{\chi\overline M}{2 B_{\min}^2}\frac{P}{P-1}
 \frac{7}{6\sqrt e}\sum_{i,j}p_ip_j e^{-|z_i-z_j|^2/18}.
$$

Fuer allgemeines festes $H$ ist die gleiche
Restkonstante $C(V)$ wie dort zulaessig, wenn man
$\lambda_i$ durch $\sum_j(j-1)b_{ij}/B_i$ ersetzt:
$\|Y_i-x_i\|\le\delta V\lambda_i$. Der Selbstrest bleibt
durch das dritte Altersmoment beschraenkt. Es werden
weder eine exakte mechanische Gegenkraft noch eine exakte
Energieerhaltung bei endlicher Schrittweite angenommen.

Fuer $\tau=k\delta>0$ setze
$\mathcal D_k F=(F_{2k}-2F_k+F_0)/\tau^2$.
Die Summe der lokalen zweiten Differenzen mit Gewichten
$(k-|n-k|)/k^2$ fuer $1\le n<2k$ ist genau $\mathcal D_k$,
wenn lokal durch $\delta^2$ geteilt wird. Die Gewichte sind
positiv und summieren zu eins. Folglich

$$
\mathcal D_k D\ge-\max_{1\le n<2k} A_n-\delta C(V).
$$

**Ohne Festlegung der Auslese.** Sei $\widehat D_n$ der Wert
fuer eine andere Dichte mit $|\widehat D_n-D_n|\le e_n$.
Dann verliert die Schranke nur
$(e_0+2e_k+e_{2k})/\tau^2$. Liegt pro Kopf die gesamte Masse
$p_i$ auf seinen $H$ Marken, auch bei beliebig zustands- und
zeitabhaengiger Wahl positiver Gewichte, genuegt
$e_n\le m\delta V/2$, weil $Y$ eine konvexe Kombination ist.
Fuer vorzeichenbehaftete, pro Kopf massentreue Gewichte ist
noch mit ihrer maximalen Totalvariation relativ zu $p_i$ zu
multiplizieren. Allgemeiner genuegt verschwindender mittlerer
Transportabstand zur empirischen $Y$-Dichte. Ein Umverteilen
zwischen weit entfernten Schreibern ist dadurch nicht gedeckt.

Fuer konkrete Bahnen ist die folgende **exakte** untere Grenze
fuer alle positiven Slot-Auslesen schaerfer. Mit $D_n^-$ bzw.
$D_n^+$ als massengewichtetem Mittel der je Kopf kleinsten bzw.
groessten Werte von $h$ unter allen Marken gilt

$$
\inf\mathcal D_k\widehat D=
\frac{D^-_{2k}-2D^+_k+D^-_0}{\tau^2}.
$$

Die drei unabhaengigen Extremwahlen sind zulaessig. Beschraenkt
man die Auslesen weiter durch ein zeitliches Gesetz, bleibt die
untere Schranke gueltig, aber nicht unbedingt erreichbar.

## 3. Eine freie Referenz mit exakter Antwort

In festen Einheiten $\nu=\hbar/m_{\rm Teilchen}=1$ gilt
$i\partial_t\psi=-\Delta\psi/2$. Waehle ein Produkt aus einem
reellen normierten Gaussfaktor in den beiden Querkoordinaten
(Ortsvarianz $R^2$ je Querachse) und der reellen Laengswelle

$$
f_0(s)=C_0(1+s^2)e^{-s^2/4},\qquad C_0^{-2}=6\sqrt{2\pi}.
$$

Zwei Maxima, kein Nulldurchgang, Startstrom null. Die freie
Entwicklung bleibt ein Produkt. Mit $a=1+it/2$ gilt durch
Einsetzen in die eindimensionale Gleichung

$$
f_t(s)=\frac{C_0}{\sqrt a}
  \left(1+\frac{it}{a}+\frac{s^2}{a^2}\right)e^{-s^2/(4a)}.
$$

Der Querfaktor bleibt normiert. Mit $s=|a|u$ und
$\int_0^\infty u^{2j+1}e^{-u^2/2}du=2^j j!$ folgt

$$
D_Q(t)=\int_0^\infty s|f_t(s)|^2 ds
 =\frac{13+5t^2/4}{6\sqrt{2\pi}\sqrt{1+t^2/4}},
\qquad D_Q''(0)=-\frac1{8\sqrt{2\pi}}.
$$

Insbesondere ist bei $\tau=1/4$ die **endliche** zweite Differenz
$(D_Q(2\tau)-2D_Q(\tau)+D_Q(0))/\tau^2=-0.04175189437\ldots$,
unabhaengig von $R$. Die beiden Seiten bewegen sich im Mittel
zunaechst zur Mittelebene, obwohl das globale zweite Ortsmoment
wachsen kann. Keine Behauptung eines gerichteten Nettostroms
durch die Ebene: Dieser ist aus Symmetrie null.

Das ist eine gewichtete Ortsmomentrechnung, vgl. die allgemeine
lokale Virialmethode in [Zheng, Abschnitt 4.2](https://arxiv.org/pdf/1808.02236#page=12).
Die Formel hier folgt allein aus der freien Loesung. Fuer den
attraktiven Poisson-Vergleich kommt bei $t=0$ zur zweiten Ableitung
der nichtpositive Paarterm der [Impulsrechnung](fifo_collective_momentum_gap_2026-12-31.md#2-die-benoetigte-antwort)
mit Gewicht $\mathrm{sign}(s)/2$ hinzu (Grenzwert glatter monotoner
Gewichte, lokal integrierbarer Kraftkern). Die endliche freie
Formel wird **nicht** auf das gekoppelte Problem uebertragen.

## 4. Auch bei immer mehr verschiedenen Schreibern

Nehme eine Folge $P\to\infty$, $\delta\to0$, $k\delta\to\tau>0$.
Das anfaengliche massengewichtete Ortsmass der korrigierten Koepfe
konvergiere schwach gegen die obige Produktdichte. Wie in der
[Impulsrechnung](fifo_collective_momentum_gap_2026-12-31.md#4-die-luecke)
konvergiert dann der transversale Doppelsummenfaktor $\Gamma_0$
in $A_0$ gegen $9/(9+2R^2)$. Es wird keine statistische
Unabhaengigkeit benoetigt.

Sei $V_i$ die groesste Norm der anfaenglichen skalierten Schritte
von Kopf $i$. Fuer $n\delta\le T$ ist jeder weitere Schritt bis
Zeit $n$ durch $V_i+LT$ beschraenkt: Der kritische Eigenanteil
hat Norm hoechstens das bisherige Maximum, da
$|e^{-r^2/2}-(7/18)e^{-r^2/18}|\le\kappa=11/18$ und die
linearen Altersgewichte zu eins summieren. Der Fremdanteil
pro Schritt ist hoechstens $\delta L$ mit
$L=\chi\max_i W_i\,13/(6\sqrt e)$. Die Gaussfunktion in
$\Gamma$ ist $1/(3\sqrt e)$-Lipschitz. Daher aendert sich
$\Gamma$ bis $2\tau$ nur um $O(\tau)$ bei beschraenktem
gewichteten Mittel der $V_i$.

Sind die $V_i$ gleichmaessig beschraenkt, liefern Abschnitt 2
und die verschwindende Ausleseabweichung fuer jedes feste
hinreichend kleine $\tau$ mit $M_*=\max_i M_i$ ueber den Typenvorrat

$$
\liminf\mathcal D_k\widehat D \ge -A_R-O(\tau),\qquad
 A_R=\frac{\chi M_*}{2 B_{\min}^2}\frac7{6\sqrt e}\frac9{9+2R^2}.
$$

**Seltene schnelle Koepfe.** Es genuegt sogar
$\sum_i p_i V_i^2\le C_*$ gleichmaessig. Behalte in der
Beschleunigungsrechnung nur die feste Gruppe $V_i\le K$,
ohne Neunormierung. Die uebrigen haben Masse $\le C_*/K^2$
und gewichtete Anfangsgeschwindigkeit im Betrag summiert
$\le C_*/K$. Ihre Wirkung als Fremdquellen ist gleichmaessig
$O(K^{-2})$ wegen beschraenktem Gradienten und vergleichbaren
Gewichten $p_i\asymp 1/P$. Innerhalb der behaltenen Gruppe
gilt die Paarabschaetzung mit der vollen, groesseren Doppelsumme
und Rest $\delta C(K+LT)$. Die ausgelassenen Koepfe selbst
tragen wegen der Wegschranke und der Lipschitz-Konstante von
$h$ zum Zaehler der drei Zeiten hoechstens $O(\tau/K)$ im
Betrag bei. Der gesamte Auslesefehler je Messzeit ist weiterhin
$O(\delta)$ nach gewichteter Mittelung. Erst bei festem $\tau,K$
den Modellgrenzwert nehmen, dann $K\to\infty$, erst zuletzt
$\tau$ klein waehlen.

Fuer jede feste Kopplung waehle ein **festes** $R$ mit
$A_R<1/(8\sqrt{2\pi})$. Dann sind bei allen hinreichend kleinen
festen $\tau$ die drei Ortsmomente der freien Referenz nicht
gemeinsam erreichbar. Insbesondere keine Konvergenz aller drei
Dichten im ersten Wasserstein-Abstand. Auch die glatte attraktive
Schroedinger-Poisson-Entwicklung scheitert an der Anfangskruemmung.
Der Widerspruch braucht weder eine Stromidentifikation noch
den Austausch von Modellgrenzwert und Zeitableitung.

Ist die Luecke der zweiten Differenzen $g>0$, muss mindestens
eine der drei Abweichungen in $D$ mindestens $g\tau^2/4$
betragen. Weil $h$ die Lipschitz-Konstante $1/2$ hat, ist
dann der Transportabstand $W_1$ mindestens $g\tau^2/2$. Das
ist eine Entfernung pro Gesamtmasse, kein Anteil der Teilchen.

## 5. Endliches Beispiel: Reicht beliebig haeufiges Kopieren?

Eine schaerfere Antwort fuer **einen** Kaltstart ohne Grenzuebergang:
Typ A mit $H=3$, $W=7/8$, $B=5/4$, $\chi=1$, $\delta=1/128$.
Auf einem Produktgitter mit acht Laengsorten und je fuenf
Querorten (Mittelpunktsquantile der Normalverteilung mit
$R=16$) starte jeden der 200 Orte mit derselben Anzahl $b\ge1$
identischer ruhender Koepfe. Die Laengsorte duerfen hier sogar
beliebig sein. Die Kopplung pro Fremdgeschichte hat weiter
den Nenner $P-1=200b-1$. Wir brauchen **keine** Annahme,
dass die weiteren Bahnen bei anderem $b$ dieselben waeren.

1. Bis $T=1/2$ ist die Verschiebung jeder Marke vom Startort
   hoechstens $WT(T+\delta)13/(12\sqrt e)<0.146$ durch
   Summieren der Geschwindigkeitsschranke ab Ruhe. Der kleinste
   Abstand benachbarter Querquantile ist groesser als $8.38$.
2. Unter den 25 Querspalten ist eine die eigene, hoechstens
   vier sind direkt benachbart (jetziger Mindestabstand
   $8.38-0.292>8.08$), die anderen haben Mindestabstand
   $8.38\sqrt2-0.292>11.55$. Das gilt auch zwischen Leser und
   alter Marke. Der Gradientenbetrag ist global kleiner als
   $1.315$ und ab den beiden Abstaenden kleiner als $0.084$
   bzw. $0.0028$, denn $r(e^{-r^2/2}+(7/18)e^{-r^2/18})$
   faellt fuer $r>3$.
3. Jede Spalte enthaelt gleich viele Koepfe. Das Weglassen
   des Lesers aus der eigenen Spalte verringert den Mittelwert
   dieser Obergrenzen. Daher ist jeder skalierte Schritt bis
   $t=n\delta$ hoechstens
   $Wt(1.315+4\cdot0.084+20\cdot0.0028)/25<0.060t$
   fuer $t>0$. Also $V=0.030$ und die Verschiebung bis $T$
   hoechstens $V(T+\delta)/2$.
4. Die Doppelsumme am Start ist das Quadrat des Mittels von
   $\exp(-(z-z')^2/18)$ ueber die 25 geordneten Paare einer
   Querachse, also $\Gamma_0<0.041311$. Der Zuwachs ist
   hoechstens $V(T+\delta)/(3\sqrt e)$. Mit $P/(P-1)\le200/199$
   folgt $\max A_n<0.011050$, $\delta C(V)<0.000222$.
   Fuer $k=32$ gilt $e_0=0$, $e_k\le\delta V/2$,
   $e_{2k}\le\delta V$. Der Verlust ist hoechstens $0.0075$.

Somit gilt fuer **jede** positive massentreue Altersauslese
und **jede** ganze Kopienzahl $b\ge1$

$$
\mathcal D_{32}\widehat D \ge -0.018772 > -0.04175189437.
$$

Das ist kein universeller Mindestwert fuer die Zahl der Knoten.
Es ist ein Gegenbeispiel zur Idee, eine groessere Zahl an
Kopien genuege bei unveraenderter Gesamtlesestaerke. Ein
Punktraster ist keine glatte Welle. Abschnitt 4 trennt davon
den Fall zunehmend fein verteilter Orte.

Die Schranke gilt nicht automatisch fuer wachsende physische
Speicherdauer, andere Skalierungen, frische Innovationen,
Massentransfer zwischen entfernten Koepfen oder neue dynamische
Feldvariablen. Sie leitet weder Raum noch eine Quantisierung her.
Der Mehrschreiberaufbau ist ein Referenzmodell; seine Schreiber
sind keine nachgewiesenen Elementarteilchen.

[Rechenkontrollen](../../tests/test_fifo_three_time_density.py)
pruefen die freie Loesung, die Summenidentitaet und die
numerischen Obergrenzen.
Der [registrierte Abgleich](../project/meta/preregistration/fifo_three_time_density_gate_2026-12-31.md#ergebnis-des-registrierten-aufrufs)
fuer $b=1$ ergibt im guenstigsten Fall $-0.004465055$.
Die Schranke fuer andere Kopienzahlen bleibt analytisch.
