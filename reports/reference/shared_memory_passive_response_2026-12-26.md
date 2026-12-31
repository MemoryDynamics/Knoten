# Zwei passive Spektren und eine aktive Vorhersage

Entwurfspruefung vom 2026-12-26, kein Lauf. Was vom
[nativen Projektionsvergleich](../project/meta/preregistration/fifo_hidden_feedback_2026-12-26.md#ergebnis-des-registrierten-aufrufs)
uebertragbar ist, ist die **Gegenprobe**, nicht die Dynamik.
Betrachtet wird nur das lineare Vakuum der
[bestehenden Feldreferenz](../project/meta/preregistration/shared_memory_receiver_calibration_2026-12-14.md).
Hier ist eine einzelne Wellenzahl kein hinreichender Fingerabdruck
des verborgenen Kanals, selbst bei beliebig langen passiven Daten.

## Ein Spektrum ist mehrdeutig

Fuer eine Polarisation und $q=|k|^2$ gilt mit der gesetzten
Quellennormierung und Einheitsmassen

$$
\ddot X+K(q)X=eJ,\quad X=(u,m)^\mathsf{T},\quad e=(1,0)^\mathsf{T},
\qquad
K(q)=\begin{pmatrix}a+c^2q&-g\\-g&\Omega^2\end{pmatrix}.
$$

Nur $u$ ist sichtbar. Vorausgesetzt sind $K>0$, $g\ne0$, $c>0$.
Die beiden Linien einer freien Bewegung bestimmen die Eigenwerte
$\lambda_\pm=\omega_\pm^2$, falls beide angeregt und aufgeloest sind.
Ihre Amplituden muessen nicht thermisch verteilt sein.

Bei $q=0$ haben $(a,\Omega^2,g)=(2,2,1)$ und
$(3/2,5/2,\sqrt3/2)$ beide die Eigenwerte 1 und 3.
Jede sichtbare freie Ueberlagerung derselben zwei Frequenzen
ist in beiden Modellen durch geeignete Anfangsdaten moeglich:
Beide Eigenvektoren haben nichtverschwindende sichtbare Projektion.
Trotz identischem $u(t)$ hat die statische Antwort
$e^\mathsf{T}K^{-1}e$ die Werte $2/3$ und $5/6$.
Die unbekannten Anfangsdaten sind wesentlich fuer diese Mehrdeutigkeit.

## Zwei Spektren legen die Antwort innerhalb der Klasse fest

Setze $P_i(z)=\prod_{\pm}(\lambda_\pm(q_i)-z)=z^2-S_i z+D_i$
fuer $q_1>q_0$, mit $z$ als quadrierter Testfrequenz.
Nur das sichtbare Diagonalelement von $K$ haengt von $q$ ab.
Daher gelten

$$
S_1-S_0=c^2(q_1-q_0),\qquad
P_1(z)-P_0(z)=(S_1-S_0)(\Omega^2-z).
$$

Durch Spur und Determinante sind $\Omega^2=(D_1-D_0)/(S_1-S_0)$,
$a=S_0-\Omega^2-c^2q_0$ und $g^2=(a+c^2q_0)\Omega^2-D_0$
bestimmt. Das Vorzeichen von $g$ bleibt bei $m\mapsto-m$
konventionell. Fuer eine vorher zurueckgehaltene Wellenzahl folgt
ohne deren passive Daten

$$
P_q=P_0+\frac{q-q_0}{q_1-q_0}(P_1-P_0),\qquad
\chi(q,z)=e^\mathsf{T}(K(q)-zI)^{-1}e
=\frac{P_1(z)-P_0(z)}{(S_1-S_0)P_q(z)} .
$$

Das ist eine endliche Rang-eins-Identitaet, kein Neuheitsclaim;
zum allgemeinen Zusammenhang von Spektren und Resolvente siehe
[Dobosevych und Hryniv, Abschnitt 2, Gl. (3)](https://arxiv.org/pdf/2007.08841#page=3).
An den Polen ist die Quotientenform keine endliche Messgroesse.
Fuer einen Einheitsimpuls in $J$ ist die kausale Zeitantwort bei $t>0$

$$
R(q,t)=w_-\frac{\sin(\omega_- t)}{\omega_-}
      +w_+\frac{\sin(\omega_+ t)}{\omega_+},\qquad
w_-=\frac{\Omega^2-\lambda_-}{\lambda_+-\lambda_-},\quad w_+=1-w_-.
$$

Die Gewichte sind positive Quadrate der sichtbaren Eigenvektoranteile.
Bei freien Modenenergien $E_\pm$ ist die ueber lange Zeiten
gemittelte Autokorrelation $\sum_\pm w_\pm E_\pm
\cos(\omega_\pm\tau)/\lambda_\pm$. Damit sind dieselben Gewichte
fuer Antwort und Fluktuation relevant. Ohne Kenntnis der Energien
sagt das weder die Amplituden vorher noch gilt allgemein ein
einziger Temperaturfaktor zwischen Korrelation und Antwort.

## Was ein Eingriff entscheidet

Eine Aufzeichnung spielt $m(t)$ aus dem ungestoerten Verlauf vor,
waehrend $u$ weiterhin dynamisch auf $J$ und die Aufzeichnung
reagiert. Sie reproduziert alle passiven Spektren und Bahnen, liegt
aber ausserhalb der angenommenen autonomen Klasse. Nach Abzug
des ungestoerten Arms ist die Antwort auf denselben Impuls nun
$R_{\rm replay}=\sin(\sqrt{A}t)/\sqrt{A}$, $A=a+c^2q$.
Aus $e^\mathsf{T}K^2 e=A^2+g^2$ folgt

$$
R(q,t)-R_{\rm replay}(q,t)=g^2t^5/120+O(t^7).
$$

Die lineare und kubische Antwort sind gleich. Das illustriert,
weshalb ein fruehes direktes Signal allein den Speicher nicht
nachweist. Die externe Aufzeichnung ist keine geschlossene
Energiebilanz und nicht die profilabgeglichene Soforttheorie.

**Offen vor einem Versuch:** Koennen aus endlichen sichtbaren
Zeitfenstern beide Linien ohne Aliasing mit unabhaengig begrenztem
Fehler bestimmt werden? Die Schranke muss bis zur vorhergesagten
Antwort an der dritten Wellenzahl fortgepflanzt werden. Fehlt
eine Linie, ist die Quelle anders normiert oder ist der Abstand
zur Abspielkontrolle zu klein, bleibt der Test unentschieden.
Kein Fit an der dritten Wellenzahl und kein Zugriff auf $m$ fuer
die Vorhersage. Eine globale Fouriermode ist kein lokaler zweiter
Traeger. Weder der Ursprung der Anregungen noch Quantisierung,
Gravitation oder ein Feld aus FIFO folgen aus dieser Identitaet.
