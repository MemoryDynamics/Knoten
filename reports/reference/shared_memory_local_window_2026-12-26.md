# Vom globalen Spektrum zum lokalen Empfaenger

Analytische Folgepruefung vom 2026-12-26, kein neuer Lauf.
Der [Fenstertest](../project/meta/preregistration/shared_memory_response_window_2026-12-26.md#ergebnis-des-registrierten-aufrufs)
verwendet raeumlich ausgedehnte Fouriermoden. Hier wird erstmals
fuer **diesen Abspielvergleich** eine getrennte Quelle und Auslese
mit endlicher Energie und Messzeit festgelegt. Beide liegen im
linearen Vakuum, nicht in zwei Teilchenkernen.

**Vorhersage:** In den folgenden Modelleinheiten ist das lokale
Signal bei dynamischem Speicher groesser als $0.00072$, beim
Abspielen kleiner als $0.00064$. Die Differenz bleibt bei einem
zusaetzlichen absoluten Messfehler unter $0.00004$ pro Arm
aufloesbar. Dies sind Schranken, keine gemessenen Werte.

## Was aus den Spektren stammt und was gesetzt bleibt

Aus den aeusseren Grenzen des Maschinenberichts folgen mit
$S_i=\lambda_-(i)+\lambda_+(i)$, $c^2=(S_2-S_0)/2$ und
$a=S_0-\Omega^2$ die bewusst vergroesserten Intervalle

$$
0.999\le c^2,\Omega^2\le1.001,\qquad
2.499\le a\le2.501,\qquad 0.997\le g^2\le1.003.
$$

Auch $\lambda_-(0)>0.49$ ist gesichert. **Zusaetzliche Reichweite
der Annahme:** Die bekannte homogene 3D-Kontinuumsgleichung
$u_{tt}-c^2\Delta u+a u=g m$, $m_{tt}+\Omega^2 m=g u$
gelte auf dem ganzen Raum fuer alle Wellenzahlen. Drei gepruefte
Wellenzahlen beweisen das nicht. Die Bandgrenze $\omega<3$
der vorherigen Abtastung gilt hier gerade **nicht** global.
Der kleinste Eigenwert ist aber fuer alle $q\ge0$ mindestens
$\lambda_-(0)$, da nur ein nichtnegativer Diagonalterm hinzukommt.

## Endlicher Quellenimpuls, sichtbares Empfangssignal

Zwei Kugeln A und B haben Radius $R=1/2$, Mittenabstand
$d=2$ und Volumen $V=\pi/6$. Setze $f_i=\mathbf1_i/\sqrt V$.
Die Antwort ist die Differenz zur jeweiligen ungestoerten
Bahn. Nur die Anfangsgeschwindigkeit des sichtbaren Feldes wird
in A um $f_A$ erhoeht; alle anderen Anfangsdifferenzen sind null.
Die Energie dieser Stoerung ist $1/2$. Bei der Abspielkontrolle
bleibt die Speicherabweichung null, die direkte Wellendynamik
ist unveraendert. Das ist eine externe Kontrolle, kein Anspruch
auf Energieerhaltung des abgespielten Gesamtsystems.

Wir messen ausschliesslich

$$
Y_T=\int_0^T e^{-t}\langle f_B,u(t)\rangle\,dt,\qquad T=12.
$$

Fuer $t<(d-2R)/c=1/c$ ist der Integrand in beiden Armen null:
Nur die Welle propagiert, der Oszillator wirkt ortslokal.
Zum Kegelargument siehe den [retardierten Vergleich](shared_memory_retarded_receiver_2026-12-06.md).
Dort waren Speicherimpuls und Speicherauslese zugelassen, hier
ist keines von beiden erforderlich. Wegen der unteren Spektralgrenze
und der normierten Profile gilt in beiden Armen

$$
|\langle f_B,u(t)\rangle|\le\|u(t)\|_2\le1/0.7,
\qquad |Y_{12}-Y_\infty|\le e^{-12}/0.7<0.000009 .
$$

Die Normgrenze folgt aus der Energie der Stoerung, im
Abspielvergleich aus der freien sichtbaren Differenzgleichung.

## Berechnung ohne Zeitlauf

Laplace-Transformation bei Parameter eins eliminiert den Speicher.
Das transformierte sichtbare Feld erfuellt
$c^2(-\Delta+\mu^2)\widehat u=f_A$ mit

$$
\mu_{\rm dyn}^2=(1+a-g^2/(1+\Omega^2))/c^2,\qquad
\mu_{\rm play}^2=(1+a)/c^2 .
$$

Der raeumliche Kern ist $e^{-\mu r}/(4\pi c^2 r)$.
Winkelmittelung ueber eine Schale vom Radius $\rho<r$
multipliziert den Wert am Zentrum mit
$\sinh(\mu\rho)/(\mu\rho)$. Radiale Integration mit
Gewicht $3\rho^2/R^3$ ergibt den Kugelfaktor
$F(x)=3(x\cosh x-\sinh x)/x^3$ bei $x=\mu R$;
vgl. [Formfaktor, S. 2](https://arxiv.org/pdf/2603.21275#page=2).
Da die Kugeln disjunkt sind, gilt die Mittelung zweimal:

$$
Y_\infty=\frac{V}{4\pi c^2d}e^{-\mu d}F(\mu R)^2
        =\frac{e^{-2\mu}}{48c^2}F(\mu/2)^2.
$$

Die Intervalle oben ergeben $1.72<\mu_{\rm dyn}<1.74$ und
$1.86<\mu_{\rm play}<1.88$. Fuer $0\le x\le1$ liefert die
positive Reihe $1+x^2/10\le F(x)\le F(1)=3/e<1.11$.
Mit $e^{-3.48}>0.0307$ und $e^{-3.72}<0.0243$ folgt

$$
Y_{12}^{\rm dyn}>
\frac{0.0307(1+0.86^2/10)^2}{48(1.001)}-0.000009>0.00072,
\qquad
Y_{12}^{\rm play}<
\frac{0.0243(1.11)^2}{48(0.999)}+0.000009<0.00064.
$$

[Archiv- und Schrankenpruefung](../../tests/test_shared_memory_window_archive.py)
kontrolliert die Zahlen rational, nicht die zeitabhaengige PDE.
Die Yukawa-Form kommt von der zeitlichen Gewichtung, nicht von
einer nachgewiesenen statischen Kraft oder einer Gravitationstheorie.

## Unabhaengige Gegenrechnung vorsehen

Als naechstes die endliche Zeitantwort direkt aus den propagierenden
Moden berechnen, nicht aus diesem Laplace-Wert. Bei radialer
Fourierinversion ist das Gewicht
$V k^2 F_{\rm osc}(kR)^2\sin(kd)/(2\pi^2 kd)$ mit
$F_{\rm osc}(x)=3(\sin x-x\cos x)/x^3$. Die raeumliche
Abschneidung und die Integrationsfehler muessen vor dem Vergleich
begrenzt sein. Nur die bereits untersuchten drei Wellenzahlen zu
verwenden waere keine lokale Quelle. Noch keine Simulation,
keine Aussage ueber den Ursprung des Feldes oder lokale Knoten.
