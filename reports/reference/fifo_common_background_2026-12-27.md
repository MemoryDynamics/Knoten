# Kann ein verborgener Hintergrund die Paarform wiederherstellen?

Stand 2026-12-27. Analytischer Anschluss an
[FIFO-ORDER-01](../project/meta/preregistration/fifo_three_input_readout_2026-12-27.md#ergebnis-des-registrierten-aufrufs).
Anders als dort sind jetzt beliebige Hintergrundverteilungen
zugelassen. Kein weiterer Lauf, kein Nachweis einer Rauschquelle.

**Kurzantwort.** Nicht als exakte Identitaet fuer alle
Praeparationen dieses Inkrementquadrats. Ein gemeinsamer
Hintergrund darf dabei auch eine deterministische Umgebung mit
unbekannter Phase sein und auf die Bewegung des Kopfes reagieren.
Die Aussage betrifft nicht ein Feld, das die alten Adressen
selbst unterscheidet. Sie garantiert keinen messbaren Mindestwert.

## Was ist gemeinsam?

In beliebiger endlicher Dimension $d\ge1$ sei
$f(x)=x\exp(-\|x\|^2/2)$, reine Gaussrepulsion, $H=4$,
$\eta>0$ und $w_1,w_2,w_3>0$. Aktueller Ort null, aeltere Orte
$A_a,B_b,C_c$ mit binaeren Einstellungen $a,b,c$. Der erste
Ort und das zweite Inkrement seien

$$
X=Z+\eta[w_1 f(-A_a)+w_2 f(-B_b)+w_3 f(-C_c)],
$$

$$
U=R+\eta[w_2 f(X-A_a)+w_3 f(X-B_b)].
$$

Das Gesetz des additiven ersten Beitrags $Z$ ist unabhaengig
von den Einstellungen. $R$ enthaelt $\eta w_1 f(X)$ und darf
weitere Beitraege enthalten. Fuer gleichen ersten Ort und
gleiches $c$ ist die gemeinsame Hintergrundreaktion dieselbe
bei allen $a,b$: etwa $R=R(X,Z,\lambda,c)$ mit von der Wahl
unabhaengigem $(Z,\lambda)$. Es genuegt endliches zweites Moment
von $R$ fuer die betrachteten Praeparationen. Zeitliche Korrelation,
farbiges Rauschen und eine verborgene Anfangsphase sind erlaubt.
Kein direkter zusaetzlicher Zugriff von $R$ auf $a,b$.

## Gleiche Anfangskraft, andere Antwort

Sei $e$ eine feste Einheitsrichtung. Waehle $0<u<1<v$ mit
$u e^{-u^2/2}=v e^{-v^2/2}$. Das geht wegen des Maximums bei
eins. Setze $A_0=ue,A_1=ve,B_0=-ue,B_1=-ve$.
Die zwei A-Orte haben dieselbe Anfangskraft, ebenso die zwei
B-Orte. Bei gleichem $c$ ist also $X=Z+t_c$ fuer alle $a,b$
derselbe, mit $t_c$ der deterministischen Verschiebung.
Im Quadrat faellt die gesamte gemeinsame Reaktion heraus:

$$
\Delta_a\Delta_b\,E\|U\|^2
=2\eta^2w_2w_3 M(t_c),\qquad M(t)=E[L(Z+t)],
$$

$$
L(x)=[f(x-ve)-f(x-ue)]\cdot[f(x+ve)-f(x+ue)].
$$

Das folgt durch Ausmultiplizieren bei festem Hintergrund, nicht
durch Annahme statistischer Unabhaengigkeit der beiden Schritte.
Die dritte Differenz ist somit proportional zu $M(t_1)-M(t_0)$.

## Warum Mittelung die Differenz nicht allgemein loescht

1. $L$ ist eine endliche Summe aus Polynomen mal verschobenen
   Gaussfunktionen. Also ist $L$ integrierbar und beschraenkt,
   und $M(t)$ geht fuer $\|t\|\to\infty$ gegen null (dominierte
   Konvergenz). $M$ ist reell analytisch: Die komplexe Fortsetzung
   der Polynome und Exponentialfunktionen ist auf kompakten
   Mengen der Verschiebung gleichmaessig in reellem $Z$
   beschraenkt. Die Mittelung erhaelt daher die Analytizitaet.
2. Durch Fubini und Translation ist $\int M(t)\,dt=\int L(x)\,dx$.
   Schreibe $K(s)=\int f(x)\cdot f(x+se)\,dx$. Dann ist
   $\int L=K(2u)-2K(u+v)+K(2v)$. Durch quadratische Ergaenzung
   gilt $K(s)=\pi^{d/2}(d/2-s^2/4)e^{-s^2/4}$. Fuer $u\downarrow0$
   geht $v$ gegen unendlich und das Integral gegen $K(0)>0$.
   Bereits bei geeignetem endlichem $u,v$ ist es also nicht null,
   fuer **jedes** Wahrscheinlichkeitsmass von $Z$.
3. Die dritte Adresse kann in einer offenen Kugel abseits von
   A und B und der Einheitssphaere gewaehlt werden. Die Ableitung
   von $f$ ist dort invertierbar, daher enthalten die erreichbaren
   Verschiebungen $t_c$ eine offene Menge. Waere die dritte
   Differenz fuer alle dortigen Wahlpaare null, waere $M$ dort
   konstant, wegen Analytizitaet ueberall konstant und wegen des
   Abfalls ueberall null. Das widerspricht dem Integral.

Damit gibt es fuer jede solche Umgebung eine Praeparation mit
nichtverschwindender dritter Differenz. Nicht dieselben zwei
C-Orte muessen fuer alle Umgebungen funktionieren. Eine sehr
breite Gleichverteilung auf einem Wuerfel vom Volumen $V$ liefert
sogar $\sup|M|\le\int |L|/V$. Exakte Struktur und endliche
Messbarkeit sind verschiedene Fragen.

## Bedeutung fuer die Feldidee

Das [native Ergebnis ohne Rauschen](../project/meta/preregistration/fifo_three_input_readout_2026-12-27.md#ergebnis-des-registrierten-aufrufs)
prueft andere Speicherorte. Es bestaetigt diesen Satz nicht
numerisch fuer verborgene Umgebungen. Der Satz verwirft lediglich
die **exakte** Deutung dieses Quadrats als paarweise Auslese bei
beliebigen unabhaengigen Eingaben. Weder die Quantenmechanik
selbst noch jedes Modell mit Feldern verlangt genau diese Auslese.

**Abgleich bei begrenztem Hintergrund:**
[FIFO-BACKGROUND-01](../project/meta/preregistration/fifo_matched_drive_2026-12-27.md#ergebnis-des-registrierten-aufrufs)
testet die Produktformel bei gleicher Anfangskraft mit sechs
vorgegebenen Phasen und der Nullkontrolle. Im deklarierten
Intervall laesst sich fuer alle symmetrischen Verteilungen des
ersten Beitrags sogar ein Abstand von null beweisen. Die sechs
Phasen pruefen eine dieser Verteilungen, nicht den allgemeinen
Satz. Der Verlauf ist ein Testinput, keine hergeleitete Feldquelle.
