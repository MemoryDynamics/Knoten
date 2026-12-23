# Gate ARCH-RECEIVER-CORE-WRITE-01: Eine feste Aussenpraeparation am rotierenden Kern

Vorbereitet am 2026-12-15, praeregistriert am 2026-12-23. Uebertragung der
[Vakuum-Positivkontrolle](shared_memory_receiver_exterior_write_2026-12-15.md#ergebnis-des-registrierten-laufs)
auf das archivierte rotierende Einzelprofil im **linearisierten
Vollmodell**. Kein neuer Frequenzpunkt, kein zweiter Traeger,
keine nichtlineare Zeitentwicklung und keine native FIFO-Regel.

## Terminalvorlage und neutrale Projektionen

Bei festem $z_B=\omega_B^2$ aus dem Profilarchiv seien $q=r(a+ib)$
die radialen mitrotierenden Stoerungen der beiden Felder und
$v=q_t$. Die linearisierte Gleichung ist
$q_{tt}+2i\omega_B q_t+Lq=0$, wobei $L(a+ib)=L_+a+iL_-b$.
Jeweils nur der Feldblock traegt $-\partial_r^2$.
Fuer $f,p$ des gemeinsamen Profils sind die Feld-Diagonalen
$5/2+21f^2+40f^4-6fp-z_B$ und $5/2+7f^2+8f^4-2fp-z_B$.
Die Nebendiagonalen sind $-(1+3f^2)$ bzw. $-(1+f^2)$, die
Speicher-Diagonale ist $1-z_B$. Der Speicher wird nicht durch
den statischen Profilwert ersetzt.

Die feste Terminalvorlage ist nur ein paralleler Speicherausschlag.
Im radialen $r$-gewichteten Feld waehle das Fenster
$w(r)=\sin^8(\pi(r-12)/36)$ fuer $12<r<48$, sonst null.
Die Form $w\cos(r-30)-\gamma w$ hat festen Traeger und Wellenzahl
eins, wie der Mittelpunkt des Vakuum-Zweigpakets.
$\gamma$ ist einzig durch Orthogonalitaet zu $r p$ bestimmt;
die verbleibende Form wird auf radiale $L^2$-Norm eins normiert.
Damit verschwinden an der Terminalvorlage sowohl die lineare
[Ladungs- als auch die Phasenprojektion](../../../reference/shared_memory_receiver_phase_record_2026-12-06.md#was-im-linearen-zeitmittel-bleibt),
und die Translation ist radial ausgeschlossen. Das garantiert nicht
die Abwesenheit anderer innerer Moden (vgl.
[Vibrational modes of Q-balls](https://arxiv.org/abs/1805.03518)).

## Laufvertrag

- Unveraenderte Profil- und Tangentendaten werden per SHA-256
  geprueft. Kubische Interpolation auf dem radialen Raster;
  ausserhalb des Archivs der zum Robin-Rand passende exponentielle
  Nachlauf $f(r)=f(R)R\exp[-\kappa(r-R)]/r$ mit
  $\kappa=\sqrt{5/2-z_B-1/(1-z_B)}$, einschliesslich seiner
  Frequenzableitung. Dort ist das Profil bereits im linearen Tail.
- Gebiet $[0,2304]$, feste Abstaende $h=1/2,1/4$ bei $dt=h/8$,
  Dirichlet fuer $q$ und ungerade Spiegelung am Rand. Vierte
  Raumdifferenzordnung; symmetrischer Halb-Kick, exakte
  freie Gyro-/Driftbewegung, Halb-Kick. Der
  [Runner](../../../../experiments/current/reference/shared_memory_receiver_core_write.py)
  wird einmal auf einem Thread bis hoechstens 120 Sekunden
  ausgefuehrt. Keine Auswahl anderer Terminalvorlagen, keine
  laengere Rueckwaertslaufzeit und kein automatisches Wiederholen.
  [Vorabtests](../../../../tests/test_shared_memory_receiver_core_write.py)
  pruefen Raumstencil, urspruengliche Kraftableitung, Zeitfehler/
  Reversibilitaet und Terminalorthogonalitaet getrennt.
- Rueckwaerts bis $t=-1024$ wie im Vakuumtest. Maskiert wird
  erst danach: Start exakt ohne Stoerung in $r\le120$ und
  $r\ge1152$, glatte Uebergaenge $[120,136]$, $[1088,1152]$.
  Die aussen liegende Profilamplitude bei $r=120$ ist etwa
  $3.50\cdot10^{-7}$. Der Kausalbereich der kompakten Vorlage
  reicht rueckwaerts hoechstens bis $r=1072$; der Aussenrand
  kann den endlichen Vorwaertslauf nicht beeinflussen. Die
  positive Vergleichsnorm ist $\|q\|^2+\|v\|^2+\|\partial_r q_u\|^2$
  unter der Quadratwurzel, normiert durch die Terminalnorm eins.
- Kontrollen vor jeder Entscheidung: normierte neutrale Projektionen
  an der Vorlage bis $10^{-12}$, rueckwaerts bis $10^{-4}$;
  relativer Defekt der erhaltenen quadratischen mitrotierenden
  Energie bis $0.01$; $L^2$-Norm aus $q,v$ bei $r\ge1088$ bis
  $10^{-5}$. Die abgeschlossene Maske muss innen genau null sein.
  Die abgeschnittene Norm muss zwischen den Rastern bis $0.02$
  uebereinstimmen. Ein Versagen der Kontrollen ist `inconclusive`.
- Liegt die harte $L^2$-Untergrenze aus $q,v$ in $r\le120$ in
  **beiden** Rastern bei mindestens $0.05$, ist die gewaehlte
  Konstruktion `fixed-exterior-cut-rejected`: Jede reine
  Aussenpraeparation muss diese konkrete Rueckwaertsspur um
  mindestens den errechneten Innenanteil aendern. Das ist
  keine Schranke fuer andere Terminalformen, Zeiten oder einen
  optimierten Steuerungsversuch.
- Nur bei Norm des abgeschnittenen Anteils bis $0.01$ und
  neutraler Projektion nach Schnitt bis $10^{-4}$ in beiden
  Rastern wird dieselbe zugeschnittene Aussenpraeparation vorwaerts
  bis $t=0$ und $0.5$ entwickelt. `fixed-exterior-core-write-pass`
  nur bei Terminalfehler bis $0.025$, global sichtbarer
  $H^1\times L^2$-Norm der Labordaten bei $t=0$ bis $0.02$,
  neutraler Projektion bis $10^{-4}$, lokaler Speichernorm
  bei $t=0$ mindestens $0.9$ und lokaler sichtbarer Norm bei
  $t=0.5$ mindestens $0.08$ (beide in $r\le48$). Der letzte
  Wert muss zwischen den Rastern bis $0.005$ uebereinstimmen.
  Sonst `inconclusive`. Keine direkte Initialisierung des
  Speichers im Empfaenger im Vorwaertslauf.
