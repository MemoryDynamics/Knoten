# Gate ARCH-RECEIVER-PROFILE-01: Eine gemeinsame stabile Referenz?

Praeregistrierung vom 2026-12-15. Vor dem
[Seitenband-Streutest](shared_memory_receiver_sidebands_2026-12-15.md)
muss am **selben** Kern geprueft werden, ob die Rotationsloesung
fuer die vorhandene Memory-Referenz und ihre profilabgeglichene
Sofortkontrolle im energiebasierten Stabilitaetsbereich liegt.
Kein Paar-, Streu- oder Zeitentwicklungs-Lauf, keine neue
Mikrodynamik und kein Parameterscan.

## Vorgegebener Profilpunkt

Die [bestehende Feldreferenz](../../../reference/shared_memory_rotating_carrier_2026-12-06.md)
hat $a=5/2,\Omega^2=g=h=c=1,b=7,k=8$. Schreibe
$F(f)=(1+f^2)f$, $z=\omega^2$, $R_M(z)=1/(1-z)$ und fuer die
profilabgeglichene Kontrolle $R_I(z)=1+\alpha z$ mit
$\alpha=1/(1-z_0)$. Nur bei der festen Zentralfrequenz $z_0$
haben beide dieselbe Profilgleichung, nicht dieselbe
Frequenzableitung. Mit $A_z=5/2-z-R$, $D_z=4R-7$ und $C_z=8-3R$
wird diese Gleichung mit $f=\sqrt{D_z/C_z}\,v$, $s=D_z r/\sqrt{C_z}$ zu

$$
-\Delta_s v+\nu v-v^3+v^5=0,\qquad \nu=A_z C_z/D_z^2.
$$

Wir fixieren $\nu_M(z_0)=7/40$ mit der vorab gewaehlten
Wurzelklammer $z_0\in[0.488,0.490]$. Die Wahl dient als
Punkt nahe der Flat-Top-Seite $\nu=3/16$, an der die Ladung
des Memory-Zweigs divergiert; sie setzt das gesuchte
Vorzeichen am neuen Punkt nicht voraus. Das positive Profil
und die Aussage ueber den Index seines elliptischen Operators
entstammen [Killip, Oh, Pocovnicu und Visan, Abschnitt 2](https://arxiv.org/abs/1409.6734).
Deren NLS-Dynamik wird nicht als Stabilitaetsbeweis fuer das
hiesige Feldmodell importiert.

## Zwei Ableitungswege

Aus der Profilvariation folgt fuer $f_z$ bei festgehaltener
physikalischer Koordinate $r$ die Gleichung
$S_+ f_z=f+R' F F'$. Mit Ortsintegralen ueber das radiale Profil
gilt fuer die interne Noether-Ladung und ihre Ableitung

$$
Q=\omega\int(f^2+R'F^2),\qquad
Q'=\int[f^2+(R'+2zR'')F^2]+4z\int(f+R'FF')f_z .
$$

Die Ableitungen von $R$ sind nach $z$, diejenige von $Q$ nach
$\omega$. In der Sofortkontrolle bleibt $\alpha$ auch in den
beiden Stencil-Punkten fest. Fuer die volle Referenz gilt das
[Festladungs-Kriterium](../../../reference/shared_memory_rotating_carrier_stability_2026-12-06.md).
Fuer die Kontrolle ist die Rotations-Traegheit
$\mathcal I=\int(f^2+\alpha F^2)$; das Minimum der kinetischen
Energie bei festem $Q$ ist $Q^2/(2\mathcal I)$. Der
Amplituden-Hessian erhaelt gegenueber $S_+$ den positiven
Rang-eins-Term $4z/\mathcal I$ aus dem Tensorprodukt von
$f+\alpha FF'$ mit sich. Bei genau einer negativen radialen
Richtung entfernt ein negatives $Q'$ diese nach demselben
Rang-eins-Kriterium. Das ist Koerzivitaet modulo Symmetrien
am exakten Profil, kein globaler Stabilitaetssatz.

## Feste numerische Kontrollen

[Runner](../../../../experiments/current/reference/shared_memory_receiver_profile.py):
radiale Kollokation fuer $s v$ und $s f_z$ (der Faktor entfernt
die Ursprungssingularitaet), links Null, rechts lineare
Yukawa-Randbedingung. Bei der Sensitivitaet wird auch die rechte
Randbedingung differenziert. Feste Flat-Top-Startfunktion:
inneres Maximum aus der normierten Kraft, logistisches
Wandprofil mit Exponent $\sqrt3/2$ und Radius $2\sigma/\Delta W$
mit $\sigma=9/(64\sqrt3)$ und dem Potentialunterschied am
inneren Minimum. Kein Nachstellen der Startfunktion.

- Zwei Aufloesungen mit Randabstand 30 bzw. 44 von diesem
  Schaetzradius, Startmesh 701 bzw. 1101, Toleranz $2\cdot10^{-7}$
  bzw. $2\cdot10^{-9}$, maximal 30000 Knoten pro Rechnung.
  Separate Quadraturstuetzstellen 5001 bzw. 10001.
- Positives nichttriviales, weitgehend monoton fallendes Profil
  (normiertes Zentrum zwischen 0.7 und 1, Ableitung hoechstens
  $10^{-7}$), Randwert unter $10^{-5}$, normiertes viriales
  Residuum unter $10^{-6}$ und transformiertes ODE-Residuum
  unter $10^{-5}$. Schlechtere Kontrollen bedeuten technischen
  Stopp, nicht physikalische Instabilitaet.
- Je Modell zentraler Stencil $z_0\pm10^{-6}$ als unabhaengiger
  Ableitungsweg ohne Sensitivitaetsgleichung. Vergleich relative
  Aenderung von $Q$ und $Q'$ ueber beide Stufen bis $2\cdot10^{-4}$,
  zwischen Stencil und Sensitivitaet bis $10^{-3}$. Bei gueltigem
  Vergleich `both-negative-slope` wenn in beiden $Q'/Q<-10$;
  andernfalls `slope-margin-not-met`. Wenn Ableitungswege nicht
  uebereinstimmen, `profile-comparison-inconclusive`.

Ein Aufruf, ein CPU-Thread, maximal 90 Sekunden, sechs radiale
Profil- und vier lineare Sensitivitaetsloesungen. Keine
automatische Wiederholung und keine Frequenzsuche. Die
[Vorabtests](../../../../tests/test_shared_memory_receiver_profile.py)
pruefen die Algebra ohne den Ziellauf. Ein Pass nominiert
den numerischen Einzelkern fuer einen Streuvergleich; er ist
kein rigoroses Intervallzertifikat des unendlichen Raums.
