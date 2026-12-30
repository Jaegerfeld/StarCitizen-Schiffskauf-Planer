# =============================================================================
# Autor:          Robert Seebauer
# Repository:     https://github.com/Jaegerfeld/StarCitizen-Schiffskauf-Planer
# KI-Unterstützung: Erstellt mit Unterstützung von Claude (Anthropic)
# Erstellt:       16.11.2026
# Geändert:       30.12.2026
# Lizenz:         BSD-3-Clause (siehe LICENSE)
#
# Fachliche Funktion:
#   Oberfläche des Reiters „Komponenten“ (HTML, CSS, JS) für die gebaute Seite:
#   eigene Draufsicht des Schiffs in der Mitte, Komponenten-Karten rundum mit
#   Linien zum Einbauort, Auswahl nur passender Teile (standardmäßig nur
#   ingame kaufbare), Unterkarten für Turmwaffen und Raketen, Einkaufsliste mit
#   günstigstem Händler und allen Händlern zum Aufklappen. Alles ist mit kp-
#   bzw. #kpPanel abgegrenzt, damit es die übrige Seite nicht berührt; das
#   Skript läuft in einer eigenen Funktion und reagiert auf die Sprache der
#   Seite. Die Auswahl-Leiste schiebt die Seite ab 1280 px zur Seite statt sie zu
#   verdecken und schließt per ×, Esc, erneutem Kartenklick oder Klick daneben.
#   Der Reiter steht neben „Nach Schiff“ und „Nach Standort“ und blendet
#   Filter, Liste und Merkliste aus. Oben stehen nur die Schiffe der eigenen
#   Flotte aus dem Dialog „Meine Schiffe“; ein Modell darf mehrfach vorkommen
#   (z. B. zwei Hornets), jedes Schiff hat einen Namen und seine eigene
#   Bestückung. Die Flotte ist die gemeinsame der SC-Tools (flotte.py, auch im
#   Fracht-Logbuch des Handels-Planers); die Bestückungen speichert dieser
#   Reiter unter scsk_kp. Ältere Stände dieses Reiters werden übernommen. Die
#   Bestückung steckt zusätzlich im Link (#kp=<schiff>&<platz>=<teil>); ein
#   Link hat Vorrang, gespeichert wird erst, wenn der Spieler etwas ändert.
#   Oben stehen die technischen Daten des Schiffs (Beschreibung als Hovertext
#   über dem Namen), unter der Draufsicht eine Leiste für Blades ohne Linie.
# =============================================================================
"""HTML, CSS and JS fragments of the "Komponenten" tab, inserted by the page builder."""

#: Panel markup; sits in the main panel right below the view tabs.
KP_HTML = r"""
<section id="kpPanel" aria-labelledby="kp-h">
  <div class="kp-head">
    <div>
      <h2 id="kp-h"><span class="de">Schiffskomponenten</span><span class="en">Ship components</span>
        <span class="kp-beta"><span class="de">Vorschau</span><span class="en">Preview</span></span></h2>
      <p class="kp-lede"><span class="de">Karte anklicken, Alternative wählen: Es erscheinen nur Teile, die in diesen Steckplatz passen. Die Einkaufsliste zeigt, wo du sie ingame bekommst.</span><span class="en">Click a card, pick an alternative: only parts that fit this slot are shown. The shopping list shows where to get them in game.</span></p>
    </div>
    <div class="kp-shipbar"><div class="kp-ships" id="kp-ships" role="group" aria-label="Meine Schiffe / My ships"></div>
      <button type="button" class="btn kp-minebtn" id="kp-minebtn" aria-haspopup="dialog">⚙ <span class="de">Schiffe …</span><span class="en">Ships …</span></button></div>
  </div>
  <div class="kp-none" id="kp-none" hidden>
    <p><b><span class="de">Wähle ein Schiff.</span><span class="en">Choose a ship.</span></b><br>
    <span class="de">Sieh es dir an und bestücke es zur Probe, oder füg es deiner Flotte hinzu. Deine Schiffe erscheinen oben als Knöpfe zum Umschalten; Auswahl und Bestückung merkt sich dein Browser.</span><span class="en">Look at it and try a loadout, or add it to your fleet. Your ships appear at the top as buttons to switch between them; your browser remembers the choice and the loadouts.</span></p>
    <button type="button" class="btn primary" id="kp-nonebtn"><span class="de">Schiffe wählen</span><span class="en">Choose ships</span></button>
  </div>
  <dialog class="kp-mine" id="kp-mine" aria-labelledby="kp-mineh">
    <div class="kp-mh"><h3 id="kp-mineh"><span class="de">Schiffe</span><span class="en">Ships</span></h3>
      <button type="button" class="kp-x" id="kp-minex" aria-label="Schließen / Close">×</button></div>
    <div class="kp-mscroll">
      <p class="kp-mp"><span class="de"><b>Ansehen</b> öffnet ein Schiff zur Probe, ohne es in die Flotte zu nehmen; übernehmen kannst du es danach jederzeit samt Bestückung. <b>+ Flotte</b> fügt es gleich hinzu. Ein Modell darfst du mehrmals in der Flotte haben, zum Beispiel zwei Hornets; jedes Schiff hat seine eigene Bestückung und einen Namen, den du ändern kannst.</span><span class="en"><b>View</b> opens a ship for a try without adding it to your fleet; you can add it any time later, loadout included. <b>+ Fleet</b> adds it right away. You may have a model more than once in your fleet, for example two Hornets; every ship has its own loadout and a name you can change.</span></p>
      <h4 class="kp-mh4"><span class="de">Deine Flotte</span><span class="en">Your fleet</span></h4>
      <div class="kp-fleet" id="kp-fleet"></div>
      <h4 class="kp-mh4"><span class="de">Alle Schiffe</span><span class="en">All ships</span></h4>
      <div class="kp-mfilt">
        <label class="kp-mq"><span class="de">Suchen</span><span class="en">Search</span> <input type="search" id="kp-mineq" autocomplete="off"></label>
        <label><span class="de">Hersteller</span><span class="en">Manufacturer</span> <select id="kp-minemk"></select></label>
        <label><span class="de">Einsatz</span><span class="en">Use</span> <select id="kp-minecr"></select></label>
        <label><span class="de">Sortieren</span><span class="en">Sort by</span> <select id="kp-mineso"></select></label>
      </div>
      <div class="kp-mlist" id="kp-minelist"></div>
    </div>
    <div class="kp-mf"><span id="kp-minecount" role="status"></span>
      <button type="button" class="btn primary" id="kp-mineok"><span class="de">Fertig</span><span class="en">Done</span></button></div>
  </dialog>
  <div id="kp-body">
    <div class="kp-top" id="kp-top">
      <section class="kp-spec" id="kp-spec" aria-label="Technische Daten / Specifications"></section>
      <figure class="kp-photo" id="kp-photo"><img id="kp-photoimg" alt="" width="600" height="300"><figcaption id="kp-photocap"></figcaption></figure>
      <div class="kp-sum" id="kp-sum"></div>
    </div>
    <div class="kp-stage" id="kp-stage">
      <div class="kp-centerrow kp-toprow" id="kp-colT"></div>
      <div class="kp-col L" id="kp-colL"></div>
      <div class="kp-ship" id="kp-ship"></div>
      <div class="kp-col R" id="kp-colR"></div>
      <div class="kp-centerrow" id="kp-colC"></div>
      <svg id="kp-wires" aria-hidden="true"></svg>
    </div>
    <section class="kp-blades" id="kp-blades" aria-labelledby="kp-bladesh">
      <h3 id="kp-bladesh"><span class="de">Lackierung und Blades</span><span class="en">Livery and blades</span></h3>
      <p class="kp-bladesp"><span class="de">Ohne festen Platz am Rumpf. Das Flight Blade bestimmt Tempo und Wendigkeit; ein anderes Blade ändert die Werte oben.</span><span class="en">Without a fixed place on the hull. The flight blade sets speed and agility; another blade changes the values above.</span></p>
      <div class="kp-bladerow" id="kp-colB"></div>
    </section>
    <section class="kp-shop" aria-live="polite">
      <h3><span class="de">Einkaufsliste</span><span class="en">Shopping list</span></h3>
      <div class="kp-mode" id="kp-mode" role="group" aria-labelledby="kp-modelab">
        <span id="kp-modelab"><span class="de">Einkaufen nach:</span><span class="en">Shop by:</span></span>
        <button type="button" class="btn" data-mode="price"><span class="de">Günstigster Preis</span><span class="en">Lowest price</span></button>
        <button type="button" class="btn" data-mode="place"><span class="de">Wenige Orte</span><span class="en">Fewest places</span></button>
      </div>
      <div id="kp-shoplist"></div>
      <div class="kp-acts">
        <button type="button" class="btn" id="kp-copylink"><span class="de">Link zu dieser Bestückung kopieren</span><span class="en">Copy link to this loadout</span></button>
        <button type="button" class="btn" id="kp-resetall"><span class="de">Alles auf Standard</span><span class="en">Reset all to stock</span></button>
      </div>
      <div class="kp-merk" id="kp-merk" hidden></div>
    </section>
    <p class="kp-foot"><span class="de">Spieldaten: Star Citizen Wiki API, Kaufpreise: UEX. Draufsicht: eigene, stilisierte Zeichnung nach eigenem Screenshot, nicht maßstäblich. Technische Daten: Star Citizen Wiki API; Höchsttempo NAV mit Nachbrenner führen die Spieldaten nicht. Wirkung der Qualität: Spieldaten; heben zwei Materialplätze denselben Wert, werden ihre Änderungen addiert (an einem Schild im Spiel nachgeprüft). * Energiebilanz vereinfacht: alle Verbraucher außer dem Quantum-Antrieb gleichzeitig an, ohne Waffen-Energiepool.</span><span class="en">Game data: Star Citizen Wiki API, prices: UEX. Top view: own stylised drawing from an own screenshot, not to scale. Specifications: Star Citizen Wiki API; the game data carry no NAV top speed with afterburner. Effect of quality: game data; where two material slots raise the same value, their changes are added (verified in the game with a shield). * Simplified power balance: all consumers except the quantum drive on at once, without the weapon power pool.</span> <span id="kp-stand"></span></p>
  </div>
  <aside class="kp-drawer" id="kp-drawer" aria-hidden="true" aria-labelledby="kp-dtitle">
    <div class="kp-dh">
      <button type="button" class="kp-x" id="kp-dx" aria-label="Schließen / Close" title="Schließen / Close (Esc)">×</button>
      <h3 id="kp-dtitle">–</h3>
      <p id="kp-dsub"></p>
      <div class="kp-dsplit" id="kp-dsplit" hidden></div>
      <label><input type="checkbox" id="kp-onlybuy" checked> <span class="de">Nur ingame kaufbare zeigen</span><span class="en">Only show parts buyable in game</span></label>
      <div class="kp-sort"><label for="kp-sortk"><span class="de">Sortieren nach</span><span class="en">Sort by</span></label><select id="kp-sortk"></select>
        <button type="button" class="btn" id="kp-sortr" aria-pressed="false"></button></div>
      <div class="kp-qual" id="kp-qual" role="group" aria-labelledby="kp-quall" hidden>
        <span id="kp-quall"><span class="de">Rechnen mit Qualität</span><span class="en">Calculate with quality</span></span>
        <div class="kp-qb" id="kp-qb"></div>
        <p id="kp-qnote" role="status"></p>
      </div>
      <div class="kp-dbtn">
        <button type="button" class="btn" id="kp-dreset"><span class="de">Standard wiederherstellen</span><span class="en">Restore stock part</span></button>
        <button type="button" class="btn" id="kp-dclose"><span class="de">Schließen</span><span class="en">Close</span></button>
      </div>
    </div>
    <div class="kp-list" id="kp-dlist"></div>
  </aside>
</section>
"""

#: Panel styles, all scoped to #kpPanel so the ship and wishlist views stay untouched.
#: ``body.kp-on`` (set by the page's render()) hides filters, list and wishlist.
KP_CSS = r"""
  #kpPanel{display:none;min-width:0}
  body.kp-on #kpPanel{display:block}
  body.kp-on #mainPanel>:not(.tabs):not(#kpPanel),body.kp-on #wishPanel,body.kp-on #ptabs{display:none!important}
  body.kp-on .layout{grid-template-columns:minmax(0,1fr)}
  #kpPanel .kp-head{display:flex;flex-wrap:wrap;gap:10px 20px;align-items:flex-end;justify-content:space-between;margin:14px 0 4px}
  #kpPanel h2{font-family:var(--disp);font-size:24px;margin:0;display:flex;gap:10px;align-items:center}
  #kpPanel .kp-beta{font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--accent2);border:1px dashed var(--accent2);border-radius:6px;padding:1px 8px}
  #kpPanel .kp-lede{color:var(--muted);margin:4px 0 0;max-width:72ch;font-size:14px}
  #kpPanel .kp-shipbar{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
  #kpPanel .kp-ships{display:flex;flex-wrap:wrap;gap:8px}
  #kpPanel .kp-ships button.link{border-style:dashed}
  #kpPanel .kp-minebtn{min-height:40px}
  #kpPanel .kp-none{background:var(--panel);border:1px dashed var(--line);border-radius:12px;padding:22px;margin:16px 0;text-align:center}
  #kpPanel .kp-none p{margin:0 0 12px;color:var(--muted)} #kpPanel .kp-none b{color:var(--ink);font-size:17px}
  #kpPanel .kp-none .btn,#kpPanel .kp-mf .btn{min-height:44px}
  #kpPanel .btn.primary{background:var(--accent);color:var(--onaccent);border-color:var(--accent);font-weight:700}
  #kpPanel .kp-linkadd{min-height:40px}
  .kp-mine{width:min(520px,94vw);max-height:86vh;padding:0;border:1px solid var(--line);border-radius:14px;background:var(--panel);color:var(--ink);box-shadow:var(--shadow)}
  .kp-mine[open]{display:flex;flex-direction:column}
  .kp-mine::backdrop{background:rgba(0,0,0,.55)}
  .kp-mh{position:relative;padding:16px 64px 4px 18px} .kp-mh h3{font-family:var(--disp);font-size:22px;margin:0}
  .kp-mscroll{overflow:auto;min-height:0;flex:1 1 auto}
  .kp-mp{margin:0 18px 10px;color:var(--muted);font-size:13.5px}
  .kp-mh4{font-family:var(--disp);font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:var(--accent);margin:14px 18px 6px}
  .kp-fleet{padding:0 18px;display:flex;flex-direction:column;gap:6px}
  .kp-frow{display:grid;grid-template-columns:1fr auto;gap:2px 8px;align-items:center;background:var(--panel2);border:1px solid var(--line);border-radius:10px;padding:6px 8px 6px 10px}
  .kp-frow input{min-height:38px;padding:0 8px;border:1px solid var(--line);border-radius:8px;background:var(--panel);color:var(--ink);font:600 15px var(--body);min-width:0}
  .kp-frow small{grid-column:1;color:var(--muted);font-size:12.5px;padding-left:2px}
  .kp-frow .kp-del{grid-column:2;grid-row:1/3;min-height:40px}
  .kp-fleet .kp-empty{padding:6px 2px}
  .kp-mrow{display:flex;justify-content:space-between;align-items:center;gap:10px;min-height:44px;padding:0 4px 0 8px;border-radius:8px}
  .kp-mrow:hover{background:var(--panel2)} .kp-mrow small{color:var(--muted)}
  .kp-mrow .btn{min-height:40px;white-space:nowrap}
  .kp-mq{display:flex;gap:8px;align-items:center;margin:0 18px 8px;font-size:14px}
  .kp-mq input{flex:1;min-height:40px;padding:0 10px;border:1px solid var(--line);border-radius:8px;background:var(--panel2);color:var(--ink);font:inherit}
  .kp-mlist{padding:0 18px 8px}
  .kp-mfilt{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin:0 18px 8px}
  .kp-mfilt .kp-mq{grid-column:1/-1;margin:0}
  .kp-mfilt label{display:flex;flex-direction:column;gap:3px;font-size:12.5px;color:var(--muted);min-width:0}
  .kp-mfilt .kp-mq{flex-direction:row;align-items:center;font-size:14px;color:var(--ink)}
  .kp-mfilt select{min-height:40px;padding:0 8px;border:1px solid var(--line);border-radius:8px;background:var(--panel2);color:var(--ink);font:inherit;font-size:14px;min-width:0}
  @media (max-width:480px){.kp-mfilt{grid-template-columns:1fr 1fr}.kp-mfilt label:last-child{grid-column:1/-1}}
  .kp-mrow .kp-mb{display:flex;gap:6px;flex:none}
  .kp-mrow .kp-mn{min-width:0} .kp-mrow .kp-mn small{display:block}
  #kpPanel .kp-ships button.link .kp-pv{font-weight:500;color:var(--muted);margin-left:6px}
  #kpPanel .kp-linkdrop{min-height:40px}
  .kp-mlist h4{font-family:var(--disp);font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin:12px 0 4px}
  .kp-mlist label{display:flex;gap:10px;align-items:center;min-height:44px;padding:0 8px;border-radius:8px;cursor:pointer}
  .kp-mlist label:hover{background:var(--panel2)}
  .kp-mlist input{width:20px;height:20px;accent-color:var(--accent);flex:none}
  .kp-mlist small{color:var(--muted)}
  .kp-mf{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:12px 18px;border-top:1px solid var(--line);color:var(--muted);font-size:14px}
  #kpPanel .kp-ships button{min-height:40px;padding:0 14px;border:1px solid var(--line);border-radius:8px;background:var(--panel);color:var(--ink);font:600 14px var(--body);cursor:pointer}
  #kpPanel .kp-ships button[aria-pressed="true"]{border-color:var(--accent);color:var(--accent)}
  /* Picture of the shown ship (own side screenshot) at the top left, the totals next to it. */
  #kpPanel .kp-top{display:grid;grid-template-columns:240px minmax(0,1fr);gap:14px;align-items:start;margin:12px 0 18px}
  #kpPanel .kp-top.nophoto{grid-template-columns:minmax(0,1fr)} #kpPanel .kp-top.nophoto .kp-photo{display:none}
  #kpPanel .kp-photo{margin:0;border:1px solid var(--line);border-radius:12px;overflow:hidden;background:var(--panel)}
  #kpPanel .kp-photo img{display:block;width:100%;height:auto;aspect-ratio:2/1;object-fit:cover}
  #kpPanel .kp-photono{display:none} #kpPanel .kp-photo.empty img{display:none}
  #kpPanel .kp-photo.empty .kp-photono{display:grid;place-items:center;aspect-ratio:2/1;font-size:34px;background:var(--panel2)}
  .kp-fpic{grid-row:1/3;width:72px;height:48px;padding:0;border:1px solid var(--line);border-radius:8px;background:var(--panel);color:var(--muted);overflow:hidden;cursor:pointer}
  .kp-fpic:hover{border-color:var(--accent)} .kp-fpic:focus-visible{outline:3px solid var(--accent);outline-offset:2px} .kp-fpic img{display:block;width:100%;height:100%;object-fit:cover}
  .kp-frow.pic{grid-template-columns:auto minmax(0,1fr) auto} .kp-frow.pic small{grid-column:2} .kp-frow.pic .kp-del{grid-column:3}
  #kpPanel .kp-photo figcaption{padding:5px 10px 6px;font-size:12px;color:var(--muted);line-height:1.35}
  #kpPanel .kp-photo figcaption b{color:var(--ink);font-weight:700}
  @media (max-width:640px){#kpPanel .kp-top{grid-template-columns:minmax(0,1fr)} #kpPanel .kp-photo{max-width:360px}}
  /* Specifications of the shown ship as text above picture and totals; the name carries the description. */
  #kpPanel .kp-spec{grid-column:1/-1;background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:10px 14px}
  #kpPanel .kp-spec h3{font-family:var(--disp);font-size:20px;margin:0 0 4px;display:flex;gap:8px;align-items:center;flex-wrap:wrap}
  #kpPanel .kp-spec h3 .kp-sn{cursor:help;text-decoration:underline dotted var(--muted);text-underline-offset:4px}
  #kpPanel .kp-info{min-width:32px;min-height:32px;border:1px solid var(--line);border-radius:50%;background:var(--panel2);color:var(--accent);font:700 15px var(--body);cursor:pointer}
  #kpPanel .kp-info[aria-expanded="true"]{border-color:var(--accent)}
  #kpPanel .kp-desc{margin:2px 0 8px;color:var(--muted);font-size:14px;max-width:90ch;white-space:pre-line}
  #kpPanel .kp-spec dl{display:grid;grid-template-columns:max-content minmax(0,1fr);gap:3px 14px;margin:0;font-size:14px}
  #kpPanel .kp-spec dt{font-family:var(--disp);font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);padding-top:2px}
  #kpPanel .kp-spec dd{margin:0} #kpPanel .kp-spec dd b{font-weight:700}
  #kpPanel .kp-spec .kp-src{color:var(--muted);font-size:12px}
  @media (max-width:480px){#kpPanel .kp-spec dl{grid-template-columns:minmax(0,1fr)} #kpPanel .kp-spec dt{padding-top:6px}}
  /* Blades: cards without a line to the hull, in their own bar below the top view. */
  #kpPanel .kp-blades{margin:22px 0 0;border-top:1px dashed var(--line);padding-top:12px}
  #kpPanel .kp-blades h3{font-family:var(--disp);font-size:18px;margin:0}
  #kpPanel .kp-bladesp{color:var(--muted);font-size:13.5px;margin:2px 0 10px;max-width:80ch}
  #kpPanel .kp-bladerow{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,300px));gap:12px}
  #kpPanel .kp-sum{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:1px;background:var(--line);border:1px solid var(--line);border-radius:12px;overflow:hidden;margin:0}
  #kpPanel .kp-sum>div{background:var(--panel);padding:10px 14px}
  #kpPanel .kp-sum .k{font-family:var(--disp);font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
  #kpPanel .kp-sum .v{font-family:var(--disp);font-size:24px;font-weight:700}
  #kpPanel .kp-d{font-size:13px;font-weight:700;margin-left:6px}
  #kpPanel .kp-d.up{color:var(--ok)} #kpPanel .kp-d.down{color:var(--bad)}
  #kpPanel .kp-stage{position:relative;display:grid;grid-template-columns:minmax(230px,1fr) minmax(320px,430px) minmax(230px,1fr);gap:26px;align-items:center}
  /* Wide ships (e.g. Clipper) get a wider centre column so the top view stays readable. */
  #kpPanel .kp-stage.wide{grid-template-columns:minmax(230px,1fr) minmax(420px,640px) minmax(230px,1fr)}
  #kpPanel .kp-col{display:flex;flex-direction:column;gap:12px}
  #kpPanel .kp-ship svg{width:100%;height:auto;display:block}
  #kpPanel .kp-toprow{margin:0 0 -6px}
  #kpPanel .kp-centerrow{grid-column:1/-1;display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,300px));justify-content:center;gap:12px;margin-top:4px}
  #kp-wires{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;overflow:visible}
  #kp-wires path{fill:none;stroke:var(--accent);stroke-width:1.4;opacity:.55}
  #kp-wires path.on{opacity:1;stroke-width:2.2}
  #kp-wires circle{fill:var(--accent)}
  #kp-wires path.low{stroke-dasharray:6 4}
  #kp-wires circle.low{fill:var(--bg);stroke:var(--accent);stroke-width:1.6}
  #kpPanel .kp-card{position:relative;text-align:left;width:100%;min-height:72px;background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:10px 12px 10px 14px;color:var(--ink);font:inherit;cursor:pointer;box-shadow:var(--shadow)}
  #kpPanel .kp-card:hover,#kpPanel .kp-card:focus-visible,#kpPanel .kp-card.sel{border-color:var(--accent)}
  #kpPanel .kp-card .t{font-family:var(--disp);font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);display:flex;gap:8px;align-items:center;flex-wrap:wrap}
  #kpPanel .kp-card .n{font-family:var(--disp);font-size:19px;font-weight:700;line-height:1.15;margin:2px 0}
  #kpPanel .kp-card .m{font-size:13px;color:var(--muted)}
  #kpPanel .kp-sz{font-family:var(--disp);font-weight:700;font-size:12px;border:1px solid var(--line);border-radius:5px;padding:0 6px;color:var(--ink)}
  #kpPanel .kp-ps{font-size:11.5px;letter-spacing:.06em;color:var(--muted);border:1px solid var(--line);border-radius:5px;padding:0 6px}
  #kpPanel .kp-ps.low{border-style:dashed}
  #kpPanel .kp-sd{display:none;font-size:11.5px;letter-spacing:.06em;color:var(--muted)}
  #kpPanel .kp-chg{display:none;font-family:var(--disp);font-size:11.5px;font-weight:700;letter-spacing:.06em;color:var(--onaccent);background:var(--accent2);border-radius:5px;padding:1px 7px;margin-left:auto}
  #kpPanel .kp-card.changed .kp-chg{display:inline-block}
  /* Parts from the inventory (cargo ledger): always with words, never by colour alone. */
  #kpPanel .kp-inv{display:block;font-size:13px;margin-top:3px;color:var(--muted)} #kpPanel .kp-inv.yes{color:var(--ok);font-weight:700}
  .kp-dh label[hidden]{display:none}
  .kp-opt.have{border-left:4px solid var(--ok)} .kp-tag.inv{color:var(--ok);border-color:var(--ok)}
  .kp-opt .os.inv{grid-column:1/-1;color:var(--ok)}
  #kpPanel .kp-owned .kp-ob{display:flex;gap:6px;flex-wrap:wrap}
  #kpPanel .kp-card.changed{border-left:4px solid var(--accent2)}
  #kpPanel .kp-card.sub{min-height:56px;width:calc(100% - 22px);margin-left:22px;background:var(--panel2);box-shadow:none;padding-top:7px;padding-bottom:7px}
  #kpPanel .kp-card.sub::before{content:"";position:absolute;left:-14px;top:-13px;bottom:50%;width:12px;border-left:1.5px solid var(--line);border-bottom:1.5px solid var(--line);border-bottom-left-radius:6px}
  #kpPanel .kp-card.sub .n{font-size:16px}
  #kpPanel .kp-col.R .kp-card.sub{margin-left:0;margin-right:22px}
  #kpPanel .kp-col.R .kp-card.sub::before{left:auto;right:-14px;border-left:none;border-right:1.5px solid var(--line);border-bottom-left-radius:0;border-bottom-right-radius:6px}
  #kpPanel .kp-shop{margin:24px 0 10px;background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:14px 16px}
  #kpPanel .kp-shop h3{font-family:var(--disp);font-size:22px;margin:0 0 6px}
  #kpPanel .kp-shop td.p{text-align:right;font-family:var(--disp);font-weight:700;font-size:16px;white-space:nowrap}
  #kpPanel .kp-shop .tot td{border-bottom:0;font-weight:700}
  #kpPanel .kp-shop .note{color:var(--muted);font-size:12px}
  #kpPanel .kp-acts{display:flex;gap:8px;margin-top:10px;flex-wrap:wrap}
  #kpPanel .kp-acts .btn{min-height:44px}
  #kpPanel .kp-mode{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:0 0 10px;font-size:14px;color:var(--muted)}
  #kpPanel .kp-mode .btn{min-height:36px}
  #kpPanel .kp-mode .btn[aria-pressed="true"]{border-color:var(--accent);color:var(--accent);font-weight:700}
  #kpPanel .kp-mode .btn[aria-pressed="true"]::before{content:"✓ "}
  #kpPanel .kp-shop tr.kp-grp td{background:var(--panel2);font-weight:700}
  #kpPanel .kp-shopsum{margin:8px 0 0;font-size:14px}
  #kpPanel .kp-shop td.kp-own{text-align:right;white-space:nowrap}
  #kpPanel .kp-shop td.kp-own .btn,#kpPanel .kp-owned .btn{min-height:36px;padding:4px 10px;font-size:13px}
  #kpPanel .kp-owned{margin-top:14px;padding-top:12px;border-top:1px solid var(--line)}
  #kpPanel .kp-owned h4{margin:0 0 6px;font-size:14.5px}
  #kpPanel .kp-owned ul{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:6px}
  #kpPanel .kp-owned li{display:flex;flex-wrap:wrap;gap:6px 12px;align-items:center;justify-content:space-between;color:var(--muted)}
  #kpPanel .kp-owned li b{color:var(--ink)}
  #kpPanel .kp-forced{color:var(--muted);padding:10px 6px 4px;margin:0}
  #kpPanel .kp-merk{margin-top:12px;padding-top:12px;border-top:1px solid var(--line);display:flex;flex-wrap:wrap;gap:8px 12px;align-items:center}
  #kpPanel .kp-merk p{margin:0} #kpPanel .kp-merk .btn{min-height:44px}
  #kpPanel .kp-sys{font-size:11.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);border:1px solid var(--line);border-radius:5px;padding:0 5px;margin-left:4px;white-space:nowrap}
  #kpPanel details.kp-more{margin-top:4px;font-size:13px}
  #kpPanel details.kp-more>summary{cursor:pointer;color:var(--accent);min-height:28px;display:inline-flex;align-items:center;list-style:none}
  #kpPanel details.kp-more>summary::-webkit-details-marker{display:none}
  #kpPanel details.kp-more>summary::before{content:"▸";margin-right:6px}
  #kpPanel details.kp-more[open]>summary::before{content:"▾"}
  #kpPanel details.kp-more ol{margin:4px 0 2px;padding-left:20px}
  #kpPanel details.kp-more li{margin:3px 0}
  #kpPanel .kp-dt{color:var(--muted);font-size:12px;white-space:nowrap}
  #kpPanel .kp-foot{color:var(--muted);font-size:12.5px;margin:10px 0 0}
  #kpPanel .kp-empty{color:var(--muted);padding:18px 6px}
  .kp-drawer{visibility:hidden;position:fixed;top:0;right:0;height:100%;width:min(420px,100%);background:var(--panel);border-left:1px solid var(--line);box-shadow:var(--shadow);transform:translateX(105%);transition:transform .18s;z-index:40;display:flex;flex-direction:column}
  .kp-drawer.open{transform:none;visibility:visible}
  .kp-dh{position:relative;padding:16px 64px 10px 18px;border-bottom:1px solid var(--line)}
  .kp-x{position:absolute;top:10px;right:10px;width:44px;height:44px;border:1px solid var(--line);border-radius:10px;background:var(--panel2);color:var(--ink);font:400 28px/1 var(--body);cursor:pointer}
  .kp-x:hover,.kp-x:focus-visible{border-color:var(--accent);color:var(--accent)}
  /* Wide screens: the open drawer makes room instead of covering the right card column. */
  @media (min-width:1280px){body.kp-on.kp-open{padding-right:420px} body.kp-on.kp-open .kp-drawer{box-shadow:none}}
  .kp-dh h3{font-family:var(--disp);font-size:22px;margin:0}
  .kp-dh p{margin:2px 0 8px;color:var(--muted);font-size:13.5px}
  .kp-dh label{display:flex;gap:8px;align-items:center;font-size:14px;min-height:32px;cursor:pointer}
  .kp-dh input{width:20px;height:20px;accent-color:var(--accent)}
  .kp-dbtn{display:flex;gap:8px;margin-top:6px;flex-wrap:wrap}
  .kp-sort{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-top:4px}
  .kp-sort label{font-size:14px;min-height:0}
  .kp-sort select{min-height:40px;flex:1 1 150px;min-width:0;background:var(--panel2);color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:0 8px;font:inherit;font-size:14px}
  .kp-sort .btn{min-height:40px;white-space:nowrap}
  /* Quality of crafted parts: switch above the list, ladder below each part. */
  .kp-qual{margin-top:8px;font-size:14px} .kp-qual[hidden]{display:none}
  .kp-qb{display:flex;flex-wrap:wrap;gap:6px;margin-top:4px}
  .kp-qb .btn{min-height:40px;min-width:48px;padding:0 10px}
  .kp-qb .btn[aria-pressed="true"]{border-color:var(--accent);color:var(--accent);font-weight:700} .kp-qb .btn[aria-pressed="true"]::before{content:"✓ "}
  .kp-dh .kp-qb label{font-size:13px;gap:6px;min-height:40px}
  .kp-dh .kp-qb input{width:84px;height:40px;padding:0 8px;border:1px solid var(--line);border-radius:8px;background:var(--panel2);color:var(--ink);font:inherit}
  .kp-dh .kp-qb input.on{border-color:var(--accent);font-weight:700}
  .kp-dh .kp-qual p{margin:4px 0 0;font-size:12.5px}
  .kp-lad{flex:none;margin:-4px 0 4px;padding:0 12px;font-size:13px;color:var(--muted)}
  .kp-lad>summary{cursor:pointer;min-height:28px;display:inline-flex;align-items:center;color:var(--accent);list-style:none}
  .kp-lad>summary::-webkit-details-marker{display:none} .kp-lad>summary::before{content:"▸";margin-right:6px} .kp-lad[open]>summary::before{content:"▾"}
  .kp-lad .kp-lt{overflow-x:auto} .kp-lad table{border-collapse:collapse;font-size:12.5px;width:100%}
  .kp-lad th,.kp-lad td{padding:3px 8px 3px 0;text-align:right;border-bottom:1px solid var(--line);white-space:nowrap} .kp-lad th{font-weight:600;white-space:normal;vertical-align:bottom}
  .kp-lad th:first-child,.kp-lad td:first-child{text-align:left} .kp-lad tr.nrm td{color:var(--ink);font-weight:700}
  .kp-lad p{margin:6px 0} .kp-lad ul{margin:6px 0;padding-left:18px} .kp-lad b{color:var(--ink)}
  #kpPanel .kp-q{font-family:var(--disp);font-size:12px;font-weight:700;letter-spacing:.04em;color:var(--accent);border:1px solid var(--accent);border-radius:5px;padding:0 6px}
  .kp-grp{margin:10px 2px 0;font-family:var(--disp);font-size:14px;letter-spacing:.04em;text-transform:uppercase;color:var(--muted)}
  .kp-grp:first-child{margin-top:2px}
  .kp-opt .st b{color:var(--ink)}
  .kp-dbtn .btn{min-height:40px}
  .kp-dsplit{margin:6px 0} .kp-dsplit .btn{min-height:40px}
  .kp-list{overflow:auto;padding:8px 12px 24px;display:flex;flex-direction:column;gap:6px}
  .kp-opt{flex:none;display:grid;grid-template-columns:1fr auto;gap:2px 12px;text-align:left;min-height:56px;width:100%;background:var(--panel2);border:1px solid var(--line);border-radius:10px;padding:9px 12px;color:var(--ink);font:inherit;cursor:pointer}
  .kp-opt:hover,.kp-opt:focus-visible{border-color:var(--accent)}
  .kp-opt.cur{border:2px solid var(--accent)}
  .kp-opt .on{font-family:var(--disp);font-weight:700;font-size:16.5px}
  .kp-opt .os{font-size:13px;color:var(--muted);grid-column:1}
  .kp-opt .os.st{grid-column:1/-1}
  .kp-opt .op{grid-column:2;grid-row:1/3;text-align:right;font-size:13px;color:var(--muted);align-self:center;max-width:170px}
  .kp-opt .op b{display:block;color:var(--ink);font-family:var(--disp);font-size:16px}
  .kp-opt .kp-d{font-size:13px;font-weight:700;margin-left:4px}
  .kp-opt .kp-d.up{color:var(--ok)} .kp-opt .kp-d.down{color:var(--bad)}
  .kp-tag{font-family:var(--disp);font-size:11px;font-weight:700;letter-spacing:.05em;border-radius:5px;padding:0 6px;border:1px solid var(--line);margin-left:6px;color:var(--muted)}
  .kp-tag.on{color:var(--accent);border-color:var(--accent)}
  .kp-list .kp-empty{color:var(--muted);padding:18px 6px}
  /* Phone: head and list scroll together, else the head leaves too little room; the close button stays in view. */
  @media (max-width:640px){.kp-drawer{overflow:auto} .kp-list{overflow:visible;flex:none} .kp-drawer .kp-x{position:fixed;z-index:1}}
  @media (max-width:919px){
    #kpPanel .kp-stage{grid-template-columns:minmax(0,1fr)}
    #kpPanel .kp-ship{order:-1;max-width:420px;width:100%;margin:0 auto}
    #kp-wires{display:none}
    #kpPanel .kp-sd{display:inline}
  }
"""

#: Panel behaviour. Runs at the end of the page script; a #kp= link opens the tab.
KP_JS = r"""
/* ---------- components tab ---------- */
(function(){
const KP=/*__KP__*/null;
const box=document.getElementById('kpPanel'); if(!box) return;
const $k=id=>document.getElementById('kp-'+id);
const L=()=>(document.documentElement.getAttribute('lang')||'de').slice(0,2);
const T=(de,en)=>L()==='en'?en:de;
if(!KP){$k('body').innerHTML=`<p class="kp-empty">${T('Die Komponentendaten waren beim letzten Bau nicht erreichbar. Der nächste Bau holt sie neu.','The component data was unavailable at the last build. The next build fetches it again.')}</p>`; return;}

const CLS={Military:['Militär','Military'],Civilian:['Zivil','Civilian'],Industrial:['Industrie','Industrial'],Competition:['Wettkampf','Competition'],Stealth:['Stealth','Stealth']};
const STAT={cool:['Kühlung','Cooling',''],power:['Energie','Power',''],hp:['Schild-HP','Shield HP',''],regen:['Regeneration','Regen','/s'],
  qspeed:['Quantum','Quantum',' Mm/s'],spool:['Anlauf','Spool',' s'],dps:['Schaden','Damage','/s'],alpha:['Alpha','Alpha',''],range:['Reichweite','Range',' m'],missiles:['Raketen','Missiles',''],
  pwr:['Strombedarf','Power draw',''],mdmg:['Schaden je Rakete','Damage per missile',''],seek:['Zielsuche','Seeker',''],mspeed:['Tempo','Speed',' m/s'],
  guns:['Waffenplätze','Weapon mounts',''],ir:['IR-Signatur','IR signature',''],em:['EM-Signatur','EM signature',''],dur:['Haltbarkeit','Durability',' HP'],
  mpow:['Laserleistung','Laser power',''],resist:['Widerstand','Resistance',' %'],inst:['Instabilität','Instability',' %'],win:['Optimales Fenster','Optimal window',' %'],
  mpm:['Laserleistung','Laser power',' %'],muses:['Ladungen','Charges',''],mdur:['Dauer','Duration',' s'],tforce:['Zugkraft','Pull force',' N'],tfull:['Volle Kraft bis','Full force up to',' m'],
  sspd:['Tempo','Speed',' %'],srad:['Radius','Radius',' %'],seff:['Ausbeute','Yield',' %'],
  scm:['SCM','SCM',' m/s'],boost:['SCM mit Nachbrenner','SCM with afterburner',' m/s'],nav:['NAV','NAV',' m/s'],
  pitch:['Nicken','Pitch',' °/s'],yaw:['Gieren','Yaw',' °/s'],roll:['Rollen','Roll',' °/s'],
  pitchb:['Nicken mit Nachbrenner','Pitch with afterburner',' °/s'],yawb:['Gieren mit Nachbrenner','Yaw with afterburner',' °/s'],rollb:['Rollen mit Nachbrenner','Roll with afterburner',' °/s']};
// For these values less is better (difference shown green when smaller).
const LOWER=new Set(['pwr','ir','em','spool','resist','inst']);
const MAIN={Cooler:'cool',PowerPlant:'power',Shield:'hp',QuantumDrive:'qspeed',WeaponGun:'dps',MissileLauncher:'missiles',Radar:'pwr',Turret:'guns',Mount:'guns',Missile:'mdmg',
  WeaponMining:'mpow',SalvageHead:'range',TractorBeam:'tforce',MiningModifier:'mpm',SalvageModifier:'sspd',FlightController:'scm'};
// Signed values (changes in percent) are shown with + or -.
const SIGNED=new Set(['resist','inst','win','mpm']);
const POS={oben:['oben','top'],unten:['unten','bottom'],nase:['Nase','nose']};
const byKey={}; for(const k in KP.catalog) for(const it of KP.catalog[k]) byKey[it.uuid]=it;
/* ---------- quality of crafted parts ---------- */
// KP.q (qualitaet_spiel.json, from the game data): muster = patterns, each a list of material slots
// [name, [[property, "x" factor | "+" points, [[from, to, at from, at to], ...]], ...]]; teile = uuid -> [pattern, [material per slot]].
// A fitted part is stored as "uuid" (normal quality, as bought), "uuid.873" (crafted, every material slot at 873) or
// "uuid.664.616.616" (quality per slot, in the order of the pattern). What follows the uuid is called spec here.
const Q0=500, QSTEPS=[500,700,800,900,1000], QROWS=[1,400,500,600,700,800,900,950,1000];
const baseOf=v=>String(v||'').split('.')[0], specOf=v=>String(v||'').split('.').slice(1).join('.');
const hasQ=it=>!!(it&&KP.q&&KP.q.teile[it.uuid]);
// Quality per slot of a spec ("873" or 873 = every slot); null when it does not fit the part.
function qList(it,q){if(!hasQ(it)||q===''||q==null) return null; const n=KP.q.muster[KP.q.teile[it.uuid][0]].length, a=String(q).split('.').map(x=>Math.min(1000,Math.max(1,Math.round(+x)||Q0)));
  return a.length===1?Array(n).fill(a[0]):a.length===n?a:null;}
// Value to store, always written the same way: equal slots as one number, normal quality as the bare uuid.
function withQ(it,q){const a=qList(it,q); if(!a||a.every(x=>x===Q0)) return it.uuid; return `${it.uuid}.${a.every(x=>x===a[0])?a[0]:a.join('.')}`;}
// Stored or linked value in clean form: known part, whole qualities from 1 to 1000; null for an unknown part.
const cleanV=v=>{const it=byKey[baseOf(v)]; return it?withQ(it,specOf(v)):null;};
// Property of the game data -> key values of the planner, per part type ("range" means something else for a gun than for a tractor beam).
const QKEY={Cooler:{gpp_itemresource_coolantgeneration:['cool']},PowerPlant:{gpp_itemresource_powergeneration:['power'],gpp_health_maxhealth:['dur']},
  Shield:{gpp_shield_maxhealth:['hp']},QuantumDrive:{gpp_quantum_speed:['qspeed']},WeaponGun:{gpp_weapon_damage:['dps','alpha']},WeaponMining:{gpp_weapon_damage:['mpow']},
  TractorBeam:{gpp_weapon_tractor_force:['tforce'],gpp_weapon_tractor_maxdist:['range'],gpp_weapon_tractor_fullstrengthdist:['tfull']},
  SalvageModifier:{gpp_weapon_hullscraping_speed:['sspd'],gpp_weapon_hullscraping_radius:['srad'],gpp_weapon_hullscraping_efficiency:['seff']}};
// Properties without a key value here: shown as a change in percent.
const QNAME={gpp_health_maxhealth:['Haltbarkeit','Durability'],gpp_quantum_fuelrequirement:['Treibstoffbedarf','Fuel need'],gpp_radar_minaimassistdistance:['Zielhilfe, kleinste Entfernung','Aim assist, min. distance'],
  gpp_radar_maxaimassistdistance:['Zielhilfe, größte Entfernung','Aim assist, max. distance'],gpp_weapon_tractor_maxvolume:['Volumen','Volume']};
const QDEC=new Set(['cool','qspeed','alpha']);
const TYPE={}; for(const k in KP.catalog) for(const it of KP.catalog[k]) TYPE[it.uuid]??=k.split('_')[0];
// Effect at quality q (one number for every slot, or a list per slot): property -> [factor, points]. The changes of two slots on one value add up, as in the
// game (Fabricator, 4.10.3: WEB shield, 2160 HP, slots at 665 and 567 -> 2259.56).
function qEff(uuid,qs){const o={}; KP.q.muster[KP.q.teile[uuid][0]].forEach(([,eff],i)=>{const q=Array.isArray(qs)?qs[i]:qs; for(const [p,kind,rs] of eff){
    const [a,b,x,y]=rs.find(r=>r[0]<=q&&q<=r[1])||rs[rs.length-1], v=b>a?x+(y-x)*(q-a)/(b-a):x, e=o[p]||(o[p]=[1,0]); if(kind==='+') e[1]+=v; else e[0]+=v-1;}});
  return o;}
const qVal=(k,v,[f,add])=>{const x=v*f+add; return QDEC.has(k)?Math.round(x*10)/10:Math.round(x);};
const QMEMO={};
// A part with the values of quality q; parts without an effect (and quality 500) come back unchanged.
function atQ(it,q){if(!it) return it; const id=withQ(it,q); if(id===it.uuid) return it; if(QMEMO[id]) return QMEMO[id];
  const stats={...it.stats}, eff=qEff(it.uuid,qList(it,q)), m=QKEY[TYPE[it.uuid]]||{};
  for(const p in eff) for(const k of m[p]||[]) if(typeof stats[k]==='number') stats[k]=qVal(k,stats[k],eff[p]);
  return QMEMO[id]={...it,q:specOf(id),v:id,base:it,stats};}
const qTxt=spec=>'Q '+String(spec).replaceAll('.','/');
const nameQ=it=>it?it.name+(it.q?` · ${qTxt(it.q)}`:''):'';
// Slot names with their quality, for a title.
const qWords=it=>KP.q.muster[KP.q.teile[it.uuid][0]].map(([n],i)=>`${n} ${qList(it,it.q)[i]}`).join(' · ');
const esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const fmt=n=>n==null?'–':(typeof n==='number'?n.toLocaleString(L()==='en'?'en-US':'de-DE'):esc(n));
// Value with its sign for changes in percent (e.g. +25 %), plain otherwise.
const fmtK=(k,v)=>SIGNED.has(k)&&typeof v==='number'&&v>0?'+'+fmt(v):fmt(v);
const STATE={};
let ship=KP.ships[0], state={}, BASE=[], SL=[], ANC={}, open=null;

/* ---------- my fleet (shared, flotte.py) and saved loadouts (browser only) ---------- */
// The fleet is the shared one of the SC tools (SCFleet: id, UEX model id, own name). This tab keeps
// {v:3, fit:{shipId:{slotId:uuid}}, last:shipId}. Blocked storage simply means nothing is kept.
const KEY='scsk_kp', LINK='__link';
const model=slug=>KP.ships.find(x=>x.slug===slug);
const byUex={}; for(const x of KP.ships) if(x.uex!=null) byUex[x.uex]=x;
// probe: {slug, fit} of a ship looked at without being in the fleet (one at a time).
// merk: {shipId:true} for ships whose shopping list is kept as reminders (cockpit only).
// shop: 'price' (cheapest offer per part) or 'place' (as few places as possible) for the shopping list.
// buy: same shape – parts to buy although the inventory holds one ("buy after all").
// sit: {shipId:{slotId:[class, quality, slot DE, slot EN]}} – crafted parts and where they are fitted, for the inventory to show.
// have: {shipId:{slotId:uuid}} – swapped parts the player already owns; they stay fitted but leave the shopping list.
const DB=(()=>{const d=load(KEY)||{}, db={v:3,fit:d.fit||{},last:d.last||null,probe:d.probe||null,merk:d.merk||{},shop:d.shop==='place'?'place':'price',have:d.have||{},sort:d.sort&&typeof d.sort==='object'?d.sort:{},buy:d.buy&&typeof d.buy==='object'?d.buy:{},sit:d.sit&&typeof d.sit==='object'?d.sit:{}};
  // Earlier stands of this tab kept their own ship list (v1: one tick per model, v2: fleet); move it into the shared fleet once.
  const old=Array.isArray(d.fleet)?d.fleet:(d.mine||[]).map(s=>({id:s,slug:s,name:''}));
  const add=old.map(f=>({f,m:model(f.slug)})).filter(x=>x.m&&x.m.uex!=null).map(({f,m})=>({id:f.id,uex:m.uex,model:m.model,name:f.name||''}));
  if(add.length) SCFleet.upsertMany(add);
  if(old.length) save(KEY,db);
  return db;})();
let inst=null, linkSlug=null;   // shown fleet entry (or LINK) and the model of the ship in preview (opened by a link or "View")
// Display name "[Hersteller] [Schiffsname]" (UEX full name).
const nm=x=>x?(x.model||x.short||x.name):'';
function persist(){const was=JSON.stringify(DB.sit||{}); DB.sit=sits(); save(KEY,DB);
  if(JSON.stringify(DB.sit)!==was) window.dispatchEvent(new CustomEvent('sc:einbau'));}
const fleetAll=()=>SCFleet.read().ships;
const slugOf=f=>f&&byUex[f.uex]?byUex[f.uex].slug:null;
// Ships this tab can plan (model with a top view); the others are listed in the dialog only.
const fleet=()=>fleetAll().filter(slugOf);
const fleetEntry=id=>fleetAll().find(f=>f.id===id);
// Label: own name, else the model's name, numbered when the model occurs more than once in the fleet.
function label(f,noName){if(f.name&&!noName) return f.name; const m=nm(byUex[f.uex])||f.model, same=fleetAll().filter(x=>x.uex===f.uex);
  return same.length>1?`${m} #${same.findIndex(x=>x.id===f.id)+1}`:m;}
// New id for one more ship of a model: the slug for the first, then slug~2 …; ids of removed ships are not reused.
function newId(slug){const o=SCFleet.read(); let i=1,id=slug; while(o.ships.some(f=>f.id===id)||o.del.includes(id)) id=`${slug}~${++i}`; return id;}
// Keep the loadout of the shown ship (only changed slots); the ship in preview keeps it as DB.probe.
function keepFit(){if(!inst) return; const f={}; for(const k in state) if(state[k]) f[k]=state[k];
  if(inst===LINK){DB.probe={slug:linkSlug,fit:f}; DB.last=LINK; persist(); return;}
  if(Object.keys(f).length) DB.fit[inst]=f; else delete DB.fit[inst]; DB.last=inst; persist();}
function loadFit(id){return STATE[id]||(STATE[id]={...(DB.fit[id]||{})});}

/* ---------- inventory (cargo ledger of the Handels-Planer, key sc_inventar_v1) ---------- */
// What lies in the storages: class name (or English name, for items typed in by hand) -> {n, at:[[place, n]]}.
// A crafted part counts by its stored value instead ('q:uuid.664.616.616'): pieces of equal quality are interchangeable.
// out: how many of them are not in the storage (fitted or carried); they still are the player's.
let INV=new Map(), INVSIG='';
const byCls={}; for(const u in byKey) if(byKey[u].k) byCls[byKey[u].k.toLowerCase()]??=byKey[u];
// Returns false when the items are the same as before (the ledger publishes after every save).
function invRead(){let o=null; try{o=JSON.parse(localStorage.getItem('sc_inventar_v1')||'null');}catch(e){}
  const sig=JSON.stringify([o&&o.items||[],o&&o.aus||[]]); if(sig===INVSIG) return false; INVSIG=sig; INV=new Map();
  for(const [y,out] of [...(o&&Array.isArray(o.items)?o.items:[]).map(y=>[y,0]),...(o&&Array.isArray(o.aus)?o.aus:[]).map(y=>[y,1])]){const n=Math.floor(+y.c||0); if(n<1) continue;
    const pt=y.q&&byCls[String(y.k||'').toLowerCase()], v=pt?withQ(pt,String(y.q).replaceAll('/','.')):'';
    if(out&&!specOf(v)) continue;
    const k=specOf(v)?'q:'+v:y.k?'k:'+String(y.k).toLowerCase():'n:'+String(y.en||'').trim().toLowerCase(), e=INV.get(k)||{n:0,at:[]};
    e.n+=n; if(out){e.out=(e.out||0)+n; INV.set(k,e); continue;} const p=e.at.find(a=>a[0]===(y.ln||'')); if(p) p[1]+=n; else e.at.push([y.ln||'',n]); INV.set(k,e);}
  return true;}
function inv(it){if(!it||!INV.size) return null; if(it.q) return INV.get('q:'+it.v)||null; const a=it.k?INV.get('k:'+it.k.toLowerCase()):null, b=INV.get('n:'+String(it.name).trim().toLowerCase());
  return a&&b?{n:a.n+b.n,at:[...a.at,...b.at]}:a||b||null;}
const invAt=e=>[...e.at.map(([p,n])=>`${n} × ${p||T('ohne Ort','no place')}`),...(e.out?[`${e.out} × ${T('eingebaut oder dabei','fitted or carried')}`]:[])].join(', ');
/* ---------- crafted pieces of the player: which ship holds them ---------- */
// Pieces of a fitted choice: a group of n equal mounts holds n of them.
function fitN(m,fits,id){const [b,g]=id.split('|'); if(!g||g.includes('#')) return 1; const s=m?.slots.find(x=>x.id===b);
  return item(fits[b]||s?.default)?.sub?.find(x=>x.k===g)?.n||1;}
// Slot in words in language i (0 German, 1 English): part type, size, side, mount.
function fitTxt(m,id,it,i){const [b,g]=id.split('|'), s=m?.slots.find(x=>x.id===b), no=(/#(\d+)$/.exec(id)||[])[1], pos=m?.panch[s?.port]?.pos;
  const w=[s?.side==='L'?['links','left']:s?.side==='R'?['rechts','right']:['Mitte','centre'],pos&&POS[pos],no&&[`Platz ${no}`,`mount ${no}`]].filter(Boolean).map(x=>x[i]).join(' ');
  return `${KP.types[g?TYPE[it.uuid]:s?.type||TYPE[it.uuid]]?.[i]||''} S${it.size||s?.size||''} (${w})`.trim();}
const fitsOf=id=>id===inst?state:STATE[id]||DB.fit[id]||{};
function sits(){const o={}; for(const f of fleet()){const m=model(slugOf(f)), fits=fitsOf(f.id); for(const k in fits){const it=specOf(fits[k])&&item(fits[k]); if(!it||!it.q||!it.k) continue;
    (o[f.id]=o[f.id]||{})[k]=[it.k,it.q.replaceAll('.','/'),fitTxt(m,k,it,0),fitTxt(m,k,it,1)];}}
  return o;}
// Mounts of the fleet that hold this crafted part, without the given one.
function holders(v,skip){const o=[]; for(const f of fleet()){const m=model(slugOf(f)), fits=fitsOf(f.id); for(const k in fits) if(fits[k]===v&&!(f.id===inst&&k===skip)) o.push({ship:f.id,slot:k,n:fitN(m,fits,k),txt:`${label(f)} · ${fitTxt(m,k,item(v),L()==='en'?1:0)}`});}
  return o;}
// The player's crafted pieces that fit a slot, best first.
function pieces(s){if(s.fixed||!KP.q) return []; const ok=new Set(fitting(s).map(x=>x.uuid));
  return [...INV.keys()].filter(k=>k.startsWith('q:')&&ok.has(baseOf(k.slice(2)))).map(k=>item(k.slice(2))).sort((a,b)=>mainCmp(s,a,b));}
// Put one's own piece into the open slot. When every piece of it sits in another mount, it moves here after asking.
function assign(v){let s=open; const e=INV.get('q:'+v); if(!e||inst===LINK){choose(v); return;}
  const split=s.sub&&(s.n||1)>e.n, n=split?1:s.n||1, hs=holders(v,s.id), move=[]; let free=e.n-hs.reduce((a,h)=>a+h.n,0);
  for(const h of hs){if(free>=n) break; move.push(h); free+=h.n;}
  if(move.length&&!confirm(T(`„${nameQ(item(v))}“ ist schon eingesetzt: ${move.map(h=>h.txt).join(', ')}.\n\nHierher umziehen? Dort kommt wieder das Standardteil hinein.`,`“${nameQ(item(v))}” is already fitted: ${move.map(h=>h.txt).join(', ')}.\n\nMove it here? The stock part goes back in there.`))) return;
  for(const h of move){for(const o of [h.ship===inst?state:STATE[h.ship],DB.fit[h.ship],DB.have[h.ship],DB.buy[h.ship]]) if(o) delete o[h.slot];
    for(const o of [DB.fit,DB.have,DB.buy]) if(o[h.ship]&&!Object.keys(o[h.ship]).length) delete o[h.ship];}
  if(split){splitGroup(s); s=open;}
  (DB.have[inst]=DB.have[inst]||{})[s.id]=v; if(DB.buy[inst]) delete DB.buy[inst][s.id]; choose(v);}
invRead();
// Own change events: inside the cockpit and on the same page; "storage" tells about other browser tabs.
function invChanged(){if(!invRead()||!inst) return; syncMerk(); render(); if(open) fillList();}
window.addEventListener('sc:inventar',invChanged);
window.addEventListener('storage',e=>{if(e.key==='sc_inventar_v1'||e.key===null) invChanged();});

/* ---------- slots ---------- */
function stock(s){return s.default;}
function cur(s){return state[s.id]||stock(s);}
function item(v){return atQ(byKey[baseOf(v)],specOf(v));}
// Parts that fit a slot. Some mounts take several sizes (the Hornet's nose turret: S2 and S3); cats then lists one catalog per size, largest first.
const fitting=s=>(s.cats||[s.cat||`${s.type}_${s.size}`]).flatMap(k=>KP.catalog[k]||[]);
const minSize=s=>s.cats?+s.cats[s.cats.length-1].split('_').pop():s.size;
const sizeTxt=s=>minSize(s)<s.size?`S${minSize(s)}–${s.size}`:`S${s.size}`;
// Size of the part itself where the mount takes several, else the size of the mount.
const partSize=(s,it)=>'S'+(s.cats&&it?.size||s.size);
function cls(it){return it?.cls?T(...(CLS[it.cls]||[it.cls,it.cls])):'';}
// Place every slot of the ship: exact port position, else generic per type and side; row = card column.
function setup(){
  BASE=ship.slots.map(s=>({...s})); ANC={}; const idx={};
  for(const s of BASE){const pa=ship.panch[s.port]; let a=pa?pa.xy:ship.anch[s.type]?.[s.side];
    if(pa){s.low=!!pa.low; s.pos=pa.pos||'';}
    else if(s.side==='C'||!a){const arr=ship.anch[s.type]?.C||[[200,300]]; const i=idx[s.type]=(idx[s.type]??-1)+1; a=arr[Math.min(i,arr.length-1)];}
    ANC[s.id]=a; s.row=s.blade?'B':pa?.col||(s.side==='C'?(a[1]<250?'T':'C'):s.side);}
}
// Sub-mounts of a slot for the part fitted (or the stock part): weapons in turrets, missiles in racks.
// A group of n equal mounts is one card, or n cards (id "group#1" … with no/of/gid) once it is split.
function subsFor(s,u){const it=item(u); return (it?.sub||[]).flatMap(g=>{const v={id:s.id+'|'+g.k,parent:s,sub:true,type:g.type,size:g.size,n:g.n,cat:g.cat,cats:g.cats,
  side:s.side,pos:s.pos,low:s.low,row:s.row,default:(baseOf(u)===stock(s)?(s.subdef||{})[g.k]:null)??g.def??null};
  return g.n>1&&isSplit(v)?Array.from({length:g.n},(_,i)=>({...v,id:`${v.id}#${i+1}`,gid:v.id,no:i+1,of:g.n,n:1})):[v];});}
// Mounts usually filled with different parts are always shown one by one; the others when the player asks for it
// (SPLIT, for this visit) or when single mounts already hold a choice.
const ALONE=new Set(['MiningModifier']), SPLIT=new Set();
const splitKey=gid=>inst+' '+gid;
const isSplit=v=>ALONE.has(v.type)||SPLIT.has(splitKey(v.id))||Object.keys(state).some(k=>k.startsWith(v.id+'#'));
// Hand the choice of a group (part, "I have it", "buy after all") down to its n mounts.
function spread(gid,n){for(const o of [state,DB.have[inst],DB.buy[inst]]) if(o&&o[gid]){for(let i=1;i<=n;i++) o[`${gid}#${i}`]??=o[gid]; delete o[gid];}}
function splitGroup(v){SPLIT.add(splitKey(v.id)); spread(v.id,v.n); changed(); openDrawer(v.id+'#1');}
// Put the part of one mount into all mounts of its group; a group that need not stay split becomes one card again.
function sameForAll(v){const u=cur(v), ids=Array.from({length:v.of},(_,i)=>`${v.gid}#${i+1}`), one=!ALONE.has(v.type);
  for(const o of [DB.have[inst],DB.buy[inst]]) if(o){const all=u&&ids.every(k=>o[k]===u); for(const k of ids) if(one||o[k]!==u) delete o[k]; if(one&&all) o[v.gid]=u;}
  for(const k of ids) delete state[k];
  if(u&&u!==stock(v)) for(const k of one?[v.gid]:ids) state[k]=u;
  SPLIT.delete(splitKey(v.gid)); changed(); openDrawer(one?v.gid:v.id);}
function buildSlots(){SL=[]; let old=false;
  for(const s of BASE){
    // A stored or linked rack that does not fit (until 1.30.0 racks bound to other ships were offered): back to stock.
    if(s.type==='MissileLauncher'&&state[s.id]&&!fitting(s).some(x=>x.uuid===baseOf(state[s.id]))){delete state[s.id]; dropSubs(s.id); old=true;}
    // Loadouts saved before 1.27.0 hold one choice for all mining modules of a laser.
    for(const g of item(cur(s))?.sub||[]){const gid=s.id+'|'+g.k; if(g.n>1&&ALONE.has(g.type)&&state[gid]){spread(gid,g.n); old=true;}}
    SL.push(s); SL.push(...subsFor(s,cur(s)));}
  if(old) keepFit();}
// Place words: side plus top/bottom/nose where known.
function sideTxt(s){return [s.side==='L'?T('links','left'):s.side==='R'?T('rechts','right'):T('Mitte','centre'),s.pos?T(...POS[s.pos]):'',s.no?T(`Platz ${s.no}`,`mount ${s.no}`):''].filter(Boolean).join(' ');}

/* ---------- link ---------- */
function readHash(){try{const p=new URLSearchParams(location.hash.slice(1)); const slug=p.get('kp'); if(!slug) return false;
  ship=KP.ships.find(x=>x.slug===slug)||KP.ships[0]; state=STATE[LINK]={};
  for(const [k,u] of p){const v=k!=='kp'&&cleanV(u); if(v) state[k]=v;} return true;}catch(e){return false;}}
// Address of the shown loadout; only built for "copy link", the page itself keeps no hash.
function linkUrl(){const p=new URLSearchParams({kp:ship.slug}); for(const s of SL) if(state[s.id]&&state[s.id]!==stock(s)) p.set(s.id,state[s.id]);
  return location.href.split('#')[0]+'#'+p;}

/* ---------- drawing ---------- */
// Own stylised top view of the ship from the path data.
function drawShip(){const g=ship.sil; const [x,y,w,h]=g.viewBox.split(' ');
  // Own side screenshot of the ship (or of the variant with the same hull), when there is one.
  // In the cockpit the player can assign an own picture (SCBilder); then the figure is a button and always shown.
  const B=window.SCBilder, f=fleetEntry(inst), ref=B&&{kind:'Schiff',id:f?f.id:'',model:nm(ship),name:f&&f.name||''}, own=B?B.url(ref):null;
  $k('top').classList.toggle('nophoto',!ship.img&&!B);
  $k('photo').classList.toggle('empty',!own&&!ship.img);
  if(B){let b=$k('photobtn'); if(!b){b=document.createElement('button'); b.type='button'; b.id='kp-photobtn'; b.className='scp-btn'; b.innerHTML='<span class="kp-photono" aria-hidden="true">🚀</span><span class="scp-tag"></span>'; $k('photoimg').before(b); b.prepend($k('photoimg'));}
    const a=document.createElement('template'); a.innerHTML=`<i ${B.attr(ref)}></i>`; b.dataset.scp=a.content.firstChild.dataset.scp;
    b.querySelector('.scp-tag').textContent='🖼 '+(own?T('Bild ändern','Change picture'):T('Eigenes Bild','Own picture'));}
  if(own||!ship.img){if(own) $k('photoimg').src=own; else $k('photoimg').removeAttribute('src'); $k('photoimg').alt=own?nm(ship):'';
    $k('photocap').innerHTML=`<b>${esc(nm(ship))}</b><br>${own?T('Dein Bild','Your picture'):T('Noch kein Bild','No picture yet')}`;}
  else{$k('photoimg').src=ship.img; $k('photoimg').alt=`${T('Seitenansicht','Side view')} ${nm(ship)}`;
    $k('photocap').innerHTML=`<b>${esc(nm(ship))}</b><br>${ship.imgOf?T(`Bild: ${esc(ship.imgOf)} (gleicher Rumpf)`,`Picture: ${esc(ship.imgOf)} (same hull)`):B?T('Mitgeliefertes Bild','Built-in picture'):T('Eigener Screenshot','Own screenshot')}`;}
  $k('stage').classList.toggle('wide',+w>1.2*+h);
  $k('ship').innerHTML=`<svg id="kp-svg" viewBox="${g.viewBox}" role="img" aria-label="${esc(T('Draufsicht','Top view'))} ${esc(nm(ship))}">
    <defs><pattern id="kp-grid" width="25" height="25" patternUnits="userSpaceOnUse"><path d="M25 0H0V25" fill="none" stroke="var(--line)" stroke-width=".7"/></pattern></defs>
    <rect x="${x}" y="${y}" width="${w}" height="${h}" fill="url(#kp-grid)" opacity=".7" rx="16"/>
    <path d="${g.outline}" fill="var(--panel2)" stroke="var(--accent)" stroke-width="2.4" stroke-linejoin="round"/>
    <g fill="none" stroke="var(--accent)" stroke-width="1.2" opacity=".6" stroke-linejoin="round">${g.details.map(d=>`<path d="${d}"/>`).join('')}${g.circles.map(c=>`<circle cx="${c[0]}" cy="${c[1]}" r="${c[2]}"/>`).join('')}</g></svg>`;}
function cardHTML(s){
  const it=item(cur(s)); const k=MAIN[s.type]; const st=STAT[k];
  // Weapons show damage/s, alpha (one shot) and range; all other types their main value.
  const keys={WeaponGun:['dps','alpha','range'],WeaponMining:['mpow','range'],TractorBeam:['tforce','range'],SalvageModifier:['sspd','srad','seff'],FlightController:['scm','nav','pitch']}[s.type]||[k];
  const val=it?keys.filter(x=>x&&it.stats[x]!=null).map(x=>{const d=it.q&&typeof it.stats[x]==='number'?Math.round((it.stats[x]-it.base.stats[x])*10)/10:0;
    return `${T(STAT[x][0],STAT[x][1])}: <b>${fmtK(x,it.stats[x])}${STAT[x][2]}</b>${d?` <span class="kp-d ${(LOWER.has(x)?d<0:d>0)?'up':'down'}" title="${esc(T('gegenüber normaler Qualität (500)','compared with normal quality (500)'))}">${d>0?'+':''}${fmt(d)}</span>`:''}`;}).join(' · '):'';
  const ch=state[s.id]&&state[s.id]!==stock(s), O=ch?OWN.get(s.id):null;
  // Fitted from own stock, or (nothing swapped yet) how many fitting parts lie in the inventory.
  const fits=ch||s.fixed?0:fitting(s).filter(x=>x.uuid!==cur(s)&&inv(x)).length+pieces(s).length;
  const iv=O&&O.n?`<span class="kp-inv yes">✓ ${O.n<(s.n||1)?T(`${O.n} von ${s.n} im Besitz`,`${O.n} of ${s.n} owned`):T('im Besitz','owned')}</span>`
    :fits?`<span class="kp-inv">📦 ${T(`${fits} ${fits===1?'passendes Teil':'passende Teile'} im Inventar`,`${fits} fitting ${fits===1?'part':'parts'} in the inventory`)}</span>`:'';
  return `<button class="kp-card${s.sub?' sub':''}${ch?' changed':''}" data-id="${esc(s.id)}" type="button">
    <div class="t">${s.n>1?s.n+' × ':''}${T(...KP.types[s.type])} ${s.no?`${s.no}/${s.of} `:''}${s.blade?'':`<span class="kp-sz">${sizeTxt(s)}</span>`}${s.pos?`<span class="kp-ps${s.low?' low':''}">${T(...POS[s.pos])}</span>`:''}<span class="kp-sd">${s.side==='L'?T('links','left'):s.side==='R'?T('rechts','right'):''}</span>${s.fixed?`<span class="kp-ps">${T('fest','built-in')}</span>`:''}${it?.q?`<span class="kp-q" title="${esc(T('Gecraftet mit dieser Qualität','Crafted with this quality')+': '+qWords(it))}">${qTxt(it.q)}</span>`:''}<span class="kp-chg">${T('geändert','changed')}</span></div>
    <div class="n">${it?esc(it.name):s.type==='Paints'?T('Werkslackierung','Factory livery'):T('leer','empty')}</div>
    <div class="m">${it?[val,it.grade?`${T('Güte','Grade')} ${esc(it.grade)}`:'',cls(it)].filter(Boolean).join(' · '):''}</div>${iv}</button>`;
}
// Cards per column, ordered by mount height so the lines do not cross; sub-cards follow their parent.
function render(){
  buildSlots(); OWN=allot();
  const cols={L:[],R:[],C:[],T:[],B:[]}; for(const s of BASE) cols[s.row].push(s);
  cols.L.sort((a,b)=>ANC[a.id][1]-ANC[b.id][1]||ANC[a.id][0]-ANC[b.id][0]); cols.R.sort((a,b)=>ANC[a.id][1]-ANC[b.id][1]||ANC[b.id][0]-ANC[a.id][0]);
  cols.T.sort((a,b)=>ANC[a.id][1]-ANC[b.id][1]); cols.C.sort((a,b)=>ANC[a.id][0]-ANC[b.id][0]||ANC[a.id][1]-ANC[b.id][1]);
  const h=a=>a.flatMap(s=>[s,...SL.filter(v=>v.parent===s)]).map(cardHTML).join('');
  for(const r of ['L','R','C','T','B']) $k('col'+r).innerHTML=h(cols[r]);
  $k('blades').hidden=!cols.B.length;
  // A second click on the selected card closes the drawer again.
  box.querySelectorAll('.kp-card').forEach(c=>c.addEventListener('click',()=>{if(open&&open.id===c.dataset.id) closeDrawer(); else openDrawer(c.dataset.id);}));
  renderShips();
  $k('stand').textContent=`· ${T('Spielstand','Game version')} ${KP.patch||'–'} · ${T('Stand','As of')} ${KP.built}`+(KP.src==='archiv'?` · ${T('Spieldaten diesmal aus dem Archiv scunpacked-data, die Wiki-API war beim Bau nicht erreichbar','game data taken from the archive scunpacked-data this time, the Wiki API was down at build time')}`:'')+(KP.prices==='wiki'?` · ${T('Kaufpreise über die Wiki-API, UEX war beim Bau nicht erreichbar','prices via the Wiki API, UEX was down at build time')}`:'');
  renderSpec(); renderSum(); renderShop(); renderMerk(); requestAnimationFrame(wires); highlight();
}

/* ---------- totals and shopping list ---------- */
// The quantum drive does not run during combat and is left out of the power draw.
function total(key,useState){let t=key==='power'&&ship.plant?ship.plant.power:0;   // built-in plant (Reclaimer) without a card
  for(const s of BASE){const u=useState?cur(s):stock(s); const list=[[s,item(u),1],...subsFor(s,u).map(v=>[v,item(useState?(state[v.id]||v.default):v.default),v.n])];
    for(const [x,it,n] of list){if(key==='pwr'&&x.type==='QuantumDrive') continue; const v=it?.stats?.[key]; if(typeof v==='number') t+=v*n;}}
  return Math.round(t);}
// Specifications of the shown ship. Speeds and turn rates come from the fitted flight blade (if the
// game data list one), with the difference to the stock blade; the rest from the ship record.
function renderSpec(){const i=ship.info||{}, bs=BASE.find(s=>s.blade&&s.type==='FlightController');
  const now=bs?item(cur(bs))?.stats||{}:{}, was=bs?item(stock(bs))?.stats||{}:{};
  const v=k=>now[k]??i[k], n1=x=>x==null?'–':fmt(Math.round(x*10)/10);
  const dv=k=>{const a=now[k], b=was[k]; const d=typeof a==='number'&&typeof b==='number'?Math.round((a-b)*10)/10:0;
    return d?`<span class="kp-d ${d>0?'up':'down'}">${d>0?'▲ +':'▼ '}${fmt(d)}</span>`:'';};
  const val=(k,u)=>`<b>${n1(v(k))}</b>${v(k)==null?'':u}${dv(k)}`;
  const desc=T(i.de||i.en||'',i.en||i.de||'');
  const rows=[
    [T('Größe','Size'),`${n1(i.len)} × ${n1(i.beam)} × ${n1(i.height)} m <span class="kp-src">${T('(Länge × Breite × Höhe)','(length × beam × height)')}</span> · ${T('Masse','Mass')} <b>${n1(i.mass)}</b> t`],
    [T('Fracht','Cargo'),`<b>${n1(i.scu)}</b> SCU · ${T('Türen und Luken','Doors and hatches')} <b>${n1(i.doors)}</b>`],
    [T('Tempo','Speed'),`SCM ${val('scm',' m/s')} · ${T('mit Nachbrenner','with afterburner')} ${val('boost',' m/s')} · NAV ${val('nav',' m/s')}`],
    [T('Beschleunigung','Acceleration'),`0→SCM <b>${n1(i.t_scm)}</b> s · 0→NAV <b>${n1(i.t_nav)}</b> s · ${T('Schub','Thrust')}: ${T('Haupt','main')} <b>${n1(i.g_main)}</b> g, ${T('Manöver','manoeuvre')} <b>${n1(i.g_man)}</b> g, Retro <b>${n1(i.g_retro)}</b> g`],
    [T('Drehen','Turning'),`${T('Nicken','Pitch')} ${val('pitch',' °/s')} · ${T('Gieren','Yaw')} ${val('yaw',' °/s')} · ${T('Rollen','Roll')} ${val('roll',' °/s')} · <span class="kp-src">${T('mit Nachbrenner','with afterburner')} ${n1(v('pitchb'))} / ${n1(v('yawb'))} / ${n1(v('rollb'))} °/s</span>`]];
  const changed=bs&&cur(bs)!==stock(bs);
  $k('spec').innerHTML=`<h3><span class="kp-sn"${desc?` title="${esc(desc)}"`:''}>${esc(nm(ship))}</span>${desc?`<button type="button" class="kp-info" id="kp-info" aria-expanded="false" aria-controls="kp-desc" title="${esc(T('Beschreibung zeigen','Show description'))}" aria-label="${esc(T('Beschreibung','Description'))}">i</button>`:''}</h3>
    ${desc?`<p class="kp-desc" id="kp-desc" hidden>${esc(desc)}</p>`:''}
    <dl>${rows.map(([a,b])=>`<dt>${a}</dt><dd>${b}</dd>`).join('')}</dl>
    ${changed?`<p class="kp-src">${T(`Tempo und Drehen mit ${esc(item(cur(bs))?.name||'')}; Pfeile: Unterschied zum Werks-Blade. Beschleunigung gilt für das Werks-Blade.`,`Speed and turning with ${esc(item(cur(bs))?.name||'')}; arrows: difference to the stock blade. Acceleration applies to the stock blade.`)}</p>`:''}`;
  const b=$k('info'); if(b) b.addEventListener('click',()=>{const d=$k('desc'), o=d.hidden; d.hidden=!o; b.setAttribute('aria-expanded',String(o));});
}
function renderSum(){
  const rows=[['hp',T('Schild-HP gesamt','Total shield HP')],['dps',T('Waffenschaden/s','Weapon damage/s')],['alpha',T('Alpha-Schaden gesamt','Total alpha damage')],['mdmg',T('Raketenschaden gesamt','Total missile damage')],['cool',T('Kühlung','Cooling')]];
  let h=rows.map(([k,lab])=>{const a=total(k,false),b=total(k,true),d=b-a;
    return `<div><div class="k">${lab}</div><div class="v">${fmt(b)}${d?`<span class="kp-d ${d>0?'up':'down'}">${d>0?'▲ +':'▼ '}${fmt(d)}</span>`:''}</div></div>`}).join('');
  const gen=total('power',true), use=total('pwr',true), ok=gen>=use;
  h+=`<div><div class="k">${T('Energie: erzeugt / Bedarf*','Power: output / draw*')}</div><div class="v">${fmt(gen)} / ${fmt(use)} <span class="kp-d ${ok?'up':'down'}">${ok?T('✓ reicht','✓ enough'):T('⚠ zu wenig','⚠ too little')}</span></div>${ship.plant?`<div class="kp-src">${T('Kraftwerk fest verbaut:','Power plant built in:')} ${esc(ship.plant.name)}</div>`:''}</div>`;
  $k('sum').innerHTML=h;
}
// Where to buy: cheapest shop with star system, all shops to expand (price per piece, date of the price report).
function shopCell(it,o){
  if(!o&&paint(it)) return T('kein Preis im Spiel bekannt (meist Echtgeld)','no in-game price known (mostly real money)');
  if(!o) return T('nicht kaufbar (Loot/Crafting)','not buyable (loot/crafting)');
  const sys=s=>s.sys?` <span class="kp-sys">${esc(s.sys)}</span>`:'';
  const more=it.shops.length>1?`<details class="kp-more"><summary>${T(`alle ${it.shops.length} Händler`,`all ${it.shops.length} shops`)}</summary><ol>${it.shops.map(s=>
    `<li><b>${fmt(s.price)} aUEC</b> ${esc(s.shop)}${sys(s)}${s.date?` <span class="kp-dt">${T('Stand','as of')} ${new Date(s.date).toLocaleDateString(L()==='en'?'en-GB':'de-DE')}</span>`:''}</li>`).join('')}</ol></details>`:'';
  return `${esc(o.shop)}${sys(o)}${more}`;
}
// Place of an offer as a key (gateways carry the same name in several systems) and as text.
const placeKey=o=>(o.place||o.shop)+'|'+(o.sys||'');
// Slots whose part differs from the stock part: what the shopping list is about.
const swapped=()=>SL.filter(s=>state[s.id]&&state[s.id]!==stock(s));
// Which offer to buy each changed part from. 'price': the cheapest offer of every part. 'place': as few
// places as possible, price second – greedily the place that covers most of the remaining parts
// (ties: lower sum, then name), at each place the cheapest shop there. Returns {pick:Map(slotId->offer|null),sum,places,missing}.
function shopPlan(ch,mode){const pick=new Map(), xs=ch.map(s=>({id:s.id,n:need(s),it:item(state[s.id])}));
  if(mode!=='place') for(const x of xs) pick.set(x.id,x.it.buy||null);
  else{let rest=xs.filter(x=>x.it.shops&&x.it.shops.length);
    while(rest.length){const by={};
      for(const x of rest){const here={}; for(const o of x.it.shops){const k=placeKey(o); if(!here[k]||o.price<here[k].price) here[k]=o;}
        for(const k in here){const g=by[k]||(by[k]={k,n:0,sum:0,offers:new Map()}); g.n++; g.sum+=here[k].price*x.n; g.offers.set(x.id,here[k]);}}
      const best=Object.values(by).sort((a,b)=>b.n-a.n||a.sum-b.sum||a.k.localeCompare(b.k))[0];
      for(const [id,o] of best.offers) pick.set(id,o); rest=rest.filter(x=>!best.offers.has(x.id));}
    for(const x of xs) if(!pick.has(x.id)) pick.set(x.id,null);}
  let sum=0,missing=0; const places=new Set();
  for(const x of xs){const o=pick.get(x.id); if(o){sum+=o.price*x.n; places.add(placeKey(o));} else missing++;}
  return {pick,sum,places:places.size,missing};}
// A swapped part the player already has (marked for exactly this part in this slot of this ship).
const mark=(o,s)=>{const h=o[inst]; return !!(h&&h[s.id]&&h[s.id]===state[s.id]);};
// Owned pieces per swapped slot: marked by hand counts in full, else the inventory is shared out piece by piece in slot
// order, so one part in storage covers one mount only. Result: slotId -> {n, man, e: inventory entry}.
let OWN=new Map();
function allot(){const m=new Map(), left={};
  for(const s of swapped()){const u=state[s.id], n=s.n||1;
    if(mark(DB.have,s)){m.set(s.id,{n,man:true,e:specOf(u)?inv(item(u)):null}); if(specOf(u)&&m.get(s.id).e){if(!(u in left)) left[u]=inv(item(u)).n; left[u]=Math.max(0,left[u]-n);} continue;} if(mark(DB.buy,s)) continue;
    const e=inv(item(u)); if(!e) continue; if(!(u in left)) left[u]=e.n; const g=Math.min(n,left[u]); left[u]-=g; if(g) m.set(s.id,{n:g,man:false,e});}
  return m;}
const need=s=>(s.n||1)-(OWN.get(s.id)?.n||0);
const paint=it=>/^paint|_paint/i.test(it?.k||'');
// What is left to buy: swapped parts without the pieces already owned.
const toBuy=()=>swapped().filter(s=>need(s)>0&&!item(state[s.id])?.q);
// Parts planned with another quality than 500: no shop sells them, they have to be crafted.
const toCraft=()=>swapped().filter(s=>need(s)>0&&item(state[s.id])?.q);
const matTxt=it=>{const [m,mats]=KP.q.teile[it.uuid], a=qList(it,it.q); return KP.q.muster[m].map(([n],i)=>`${esc(n)}: <b>${esc(mats[i])}</b> Q ${a[i]}`).join(' · ');};
function craftHtml(cr){if(!cr.length) return '';
  return `<div class="kp-owned"><h4>${T('Selbst craften','To craft yourself')} (${cr.length})</h4><ul>${cr.map(s=>{const it=item(state[s.id]), n=need(s);
    return `<li><span>${n>1?n+' × ':''}<b>${esc(nameQ(it))}</b> · ${T(...KP.types[s.type])} ${partSize(s,it)} (${sideTxt(s)})<br>${T('Material','Material')}: ${matTxt(it)}${it.buy?`<br>${T('In normaler Qualität kaufbar ab','Buyable in normal quality from')} ${fmt(it.buy.price)} aUEC`:''}</span><span class="kp-ob"><button type="button" class="btn" data-own="${esc(s.id)}" aria-label="${esc(T('Habe ich schon','I have it')+': '+nameQ(it))}">${T('Habe ich schon','I have it')}</button></span></li>`;}).join('')}</ul></div>`;}
// Other ships of the fleet that plan with the same part from the inventory.
const alsoFor=u=>fleet().filter(f=>f.id!==inst&&Object.entries(STATE[f.id]||DB.fit[f.id]||{}).some(([k,v])=>v===u&&(DB.have[f.id]||{})[k]!==u)).map(f=>label(f));
function ownedHtml(own){if(!own.length) return '';
  return `<div class="kp-owned"><h4>${T('Schon vorhanden – nicht auf der Einkaufsliste','Already owned – not on the shopping list')} (${own.length})</h4><ul>${own.map(s=>{const it=item(state[s.id]), O=OWN.get(s.id), n=O.n, al=O.man?[]:alsoFor(state[s.id]);
    const src=O.man&&it?.q?(O.e?`📦 ${T('dein Stück','your piece')}: ${esc(invAt(O.e))}`:T('dein Stück, im Inventar nicht eingetragen','your piece, not listed in the inventory')):O.man?T('von dir als vorhanden markiert','marked as owned by you'):`📦 ${T('im Inventar','in the inventory')}: ${esc(invAt(O.e))}`;
    return `<li><span>${n>1?n+' × ':''}<b>${esc(nameQ(it)||'?')}</b> · ${T(...KP.types[s.type])}${s.blade?'':` ${partSize(s,it)} (${sideTxt(s)})`}<br>${src}${al.length?` · ⚠ ${T('auch eingeplant für','also planned for')} ${esc(al.join(', '))}`:''}</span><span class="kp-ob">${!O.man&&!it?.q&&n===(s.n||1)?`<button type="button" class="btn" data-own="${esc(s.id)}" data-fit="1" aria-label="${esc(T('Ist eingebaut','Is fitted')+': '+(it?.name||''))}" title="${esc(T('Zählt weiter als vorhanden, auch wenn das Teil danach nicht mehr im Lager liegt','Keeps counting as owned, even when the part has left the storage'))}">${T('Ist eingebaut','Is fitted')}</button>`:''}<button type="button" class="btn" data-unown="${esc(s.id)}" aria-label="${esc((it?.q?T('Doch craften','Craft after all'):T('Doch kaufen','Buy after all'))+': '+nameQ(it))}">${it?.q?T('Doch craften','Craft after all'):T('Doch kaufen','Buy after all')}</button></span></li>`;}).join('')}</ul></div>`;}
function renderShop(){
  OWN=allot(); const all=swapped(), ch=toBuy(), cr=toCraft(), own=all.filter(s=>OWN.has(s.id)), out=$k('shoplist'), mode=DB.shop;
  for(const b of $k('mode').querySelectorAll('button')) b.setAttribute('aria-pressed',String(b.dataset.mode===mode));
  $k('mode').hidden=!ch.length;
  if(!all.length){out.innerHTML=`<p class="note" style="margin:4px 0">${T('Noch nichts geändert. Klick auf eine Komponente, um sie zu tauschen.','Nothing changed yet. Click a component to swap it.')}</p>`;return;}
  if(!ch.length){out.innerHTML=`<p class="note" style="margin:4px 0" role="status">${cr.length?T('Nichts zu kaufen.','Nothing to buy.'):T('Nichts zu kaufen: Alle getauschten Teile hast du schon.','Nothing to buy: you already have all swapped parts.')}</p>`+craftHtml(cr)+ownedHtml(own);return;}
  const P=shopPlan(ch,mode), other=shopPlan(ch,mode==='place'?'price':'place');
  const row=s=>{const it=item(state[s.id]), n=need(s), o=P.pick.get(s.id), part=n<(s.n||1);
    return `<tr><td>${n>1?n+' × ':''}${T(...KP.types[s.type])}${s.blade?'':' '+partSize(s,it)}${s.sub?` <span class="note">${T('in','in')} ${esc(item(cur(s.parent))?.name||'')}</span>`:''} ${s.blade?'':`<span class="note">(${sideTxt(s)})</span>`}</td><td><b>${esc(it.name)}</b>${part?`<br><span class="note">${T(`${s.n-n} von ${s.n} schon im Besitz`,`${s.n-n} of ${s.n} already owned`)}</span>`:''}</td><td>${shopCell(it,o)}</td>
      <td class="p">${o?fmt(o.price*n)+' aUEC':'–'}${o&&n>1?`<br><span class="note">${n} × ${fmt(o.price)}</span>`:''}</td>
      <td class="kp-own"><button type="button" class="btn" data-own="${esc(s.id)}" aria-label="${esc(T('Habe ich schon','I have it')+': '+it.name)}" title="${esc(T('Von der Einkaufsliste nehmen; das Teil bleibt eingebaut','Take off the shopping list; the part stays fitted'))}">${T('Habe ich schon','I have it')}</button></td></tr>`};
  let rows;
  if(mode==='place'){const grp=new Map(); for(const s of ch){const o=P.pick.get(s.id), k=o?placeKey(o):''; if(!grp.has(k)) grp.set(k,{o,list:[]}); grp.get(k).list.push(s);}
    const order=[...grp.entries()].sort((a,b)=>(a[0]==='')-(b[0]==='')||b[1].list.length-a[1].list.length||a[0].localeCompare(b[0]));
    rows=order.map(([k,g])=>{const sub=g.list.reduce((a,s)=>a+(g.o?P.pick.get(s.id).price*need(s):0),0);
      return `<tr class="kp-grp"><td colspan="3">${g.o?`${esc(g.o.place||g.o.shop)}${g.o.sys?` <span class="kp-sys">${esc(g.o.sys)}</span>`:''} <span class="note">· ${g.list.length} ${T(g.list.length===1?'Teil':'Teile',g.list.length===1?'part':'parts')}</span>`:T('Nicht kaufbar','Not buyable')}</td><td class="p">${g.o?fmt(sub)+' aUEC':'–'}</td><td></td></tr>`+g.list.map(row).join('');}).join('');}
  else rows=ch.map(row).join('');
  const pl=n=>`${n} ${T(n===1?'Ort':'Orte',n===1?'place':'places')}`, d=P.sum-other.sum;
  const cmp=mode==='place'
    ?(P.places<other.places?T(`Der günstigste Preis bräuchte ${pl(other.places)} und wäre ${fmt(Math.max(0,d))} aUEC billiger.`,`The lowest price would need ${pl(other.places)} and cost ${fmt(Math.max(0,d))} aUEC less.`)
      :T('Der günstigste Preis braucht hier nicht mehr Orte.','The lowest price needs no more places here.'))
    :(other.places<P.places?T(`„Wenige Orte“ käme mit ${other.places} ${other.places===1?'Ort':'Orten'} aus, für ${fmt(Math.max(0,-d))} aUEC mehr.`,`“Fewest places” would need ${pl(other.places)}, for ${fmt(Math.max(0,-d))} aUEC more.`)
      :T('„Wenige Orte“ findet hier keine kürzere Tour.','“Fewest places” finds no shorter tour here.'));
  out.innerHTML=`<div class="tablewrap"><table><thead><tr><th>${T('Steckplatz','Slot')}</th><th>${T('Neu','New')}</th><th>${mode==='place'?T('Händler am Ort','Shop at the place'):T('Händler (günstigster)','Shop (cheapest)')}</th><th class="num">${T('Preis','Price')}</th><th aria-label="${T('Von der Liste nehmen','Take off the list')}"></th></tr></thead><tbody>${rows}
   <tr class="tot"><td colspan="3">${T('Summe','Total')} · ${pl(P.places)}${P.missing?` (${P.missing} ${T('ohne Kaufpreis','without price')})`:''}</td><td class="p">${fmt(P.sum)} aUEC</td><td></td></tr></tbody></table></div>
   <p class="note kp-shopsum" role="status">${cmp}</p>`+craftHtml(cr)+ownedHtml(own);
}

/* ---------- reminders (only inside the cockpit, where window.SCData exists) ---------- */
// The shopping list as reminder entries: one per part, counts added up, with the cheapest shop.
function merkList(){buildSlots(); OWN=allot(); const by={}, ch=toBuy(), P=shopPlan(ch,DB.shop);
  for(const s of ch){const u=state[s.id], it=item(u); if(!it) continue; const o=P.pick.get(s.id);
    const e=by[u]||(by[u]={key:u,text:it.name,n:0,...(o?{price:o.price,shop:o.shop+(o.sys?` (${o.sys})`:'')}:{})}); e.n+=need(s);}
  for(const s of toCraft()){const u=state[s.id], e=by[u]||(by[u]={key:u,text:`${nameQ(item(u))} (${T('craften','craft')})`,n:0}); e.n+=need(s);}
  return Object.values(by);}
// Ships that keep reminders: open reminders follow the shopping list, ticked ones stay (SCData.syncAuto).
function syncMerk(){if(window.SCData&&inst&&inst!==LINK&&DB.merk[inst]) SCData.syncAuto('kp',inst,merkList());}
function renderMerk(){const box=$k('merk'); if(!box) return; if(!window.SCData){box.hidden=true; return;} box.hidden=false;
  if(!inst||inst===LINK){box.innerHTML=`<p class="note">${T('Merker gibt es für Schiffe deiner Flotte. Füg dieses Schiff dazu oben mit „+ zu meinen Schiffen“ hinzu.','Reminders are kept for ships of your fleet. Add this ship with “+ add to my ships” above first.')}</p>`; return;}
  const n=merkList().length;
  box.innerHTML=DB.merk[inst]
    ?`<p><b>✓ ${T('Die Merker folgen dieser Einkaufsliste.','The reminders follow this shopping list.')}</b> <span class="note">${T('Offene Merker passen sich an, abgehakte bleiben.','Open reminders follow, ticked ones stay.')}</span></p>
      <button type="button" class="btn" id="kp-merkoff">${T('Merker nicht mehr führen','Stop keeping reminders')}</button>`
    :`<button type="button" class="btn primary" id="kp-merkon"${n?'':' disabled'}>${T('Einkaufsliste als Merker übernehmen','Take the shopping list over as reminders')}</button>
      ${n?'':`<span class="note">${T('Tausch zuerst ein Teil, dann gibt es etwas zu merken.','Swap a part first, then there is something to remember.')}</span>`}`;}

/* ---------- lines from card to mount ---------- */
function wires(){
  const W=$k('wires'), stage=$k('stage'); const st=stage.getBoundingClientRect();
  if(!st.width||getComputedStyle(W).display==='none') return;
  W.setAttribute('viewBox',`0 0 ${st.width} ${st.height}`);
  const svg=$k('svg'); const m=svg?.getScreenCTM(); if(!m) return;
  let out='';
  for(const s of BASE){
    if(s.row==='B') continue;
    const card=box.querySelector(`.kp-card[data-id="${CSS.escape(s.id)}"]`); if(!card) continue;
    const p=svg.createSVGPoint(); p.x=ANC[s.id][0]; p.y=ANC[s.id][1]; const q=p.matrixTransform(m);
    const ax=q.x-st.left, ay=q.y-st.top, r=card.getBoundingClientRect(); let cx,cy;
    if(s.row==='L'){cx=r.right-st.left; cy=r.top+r.height/2-st.top;} else if(s.row==='R'){cx=r.left-st.left; cy=r.top+r.height/2-st.top;}
    else if(s.row==='T'){cx=r.left+r.width/2-st.left; cy=r.bottom-st.top;} else {cx=r.left+r.width/2-st.left; cy=r.top-st.top;}
    const mx=(cx+ax)/2, k=s.row==='T'?40:-40;
    const d=(s.row==='C'||s.row==='T')?`M${cx},${cy} C${cx},${cy+k} ${ax},${ay-k} ${ax},${ay}`:`M${cx},${cy} C${mx},${cy} ${mx},${ay} ${ax},${ay}`;
    const lw=s.low?' class="low"':'';
    out+=`<path data-id="${esc(s.id)}"${lw} d="${d}"/><circle${lw} cx="${ax}" cy="${ay}" r="${s.low?4.5:3.5}"/>`;
  }
  W.innerHTML=out;
}

/* ---------- selection drawer ---------- */
let dq=Q0;                 // quality the list calculates with: that of the fitted part when a slot opens
const ladOpen=new Set();   // parts whose ladder is unfolded (until another slot opens)
function openDrawer(id){
  const was=open?.id; open=SL.find(s=>s.id===id); if(!open) return;
  if(was!==id){dq=+item(cur(open))?.q||Q0; ladOpen.clear(); $k('drawer').scrollTop=$k('dlist').scrollTop=0;}
  const where=item(cur(open.parent||open))?.name||'';
  $k('dtitle').textContent=`${open.n>1?open.n+' × ':''}${T(...KP.types[open.type])}${open.blade?'':' '+sizeTxt(open)}${open.no?` · ${T(`Platz ${open.no} von ${open.of}`,`mount ${open.no} of ${open.of}`)}`:''}`;
  const sp=$k('dsplit'); sp.hidden=!(open.sub&&(open.n>1||open.no));
  sp.innerHTML=sp.hidden?'':`<button type="button" class="btn">${open.no?T(`Dieses Teil für alle ${open.of} Plätze`,`This part for all ${open.of} mounts`):T(`${open.n} Plätze einzeln wählen`,`Choose the ${open.n} mounts one by one`)}</button>`;
  $k('dsub').textContent=open.type==='Paints'?T('Alle Lackierungen, die laut Spieldaten auf dieses Schiff passen.','All liveries that fit this ship according to the game data.')
    :open.blade?(open.fixed?T('Fest verbaut – laut Spieldaten nicht tauschbar.','Built in – not swappable according to the game data.')
      :T('Passt nur in diesen Schiffstyp. Werte im Vergleich zum Werks-Blade.','Fits this ship type only. Values compared with the stock blade.'))
    :open.no?T(`Gilt nur für Platz ${open.no} in ${where}. Werte je Stück im Vergleich zum Standardteil.`,`Applies to mount ${open.no} in ${where} only. Values per piece compared with the stock part.`)
    :open.sub?T(`Gilt für ${open.n>1?'alle '+open.n+' Plätze':'den Platz'} in ${where}. Werte je Stück im Vergleich zum Standardteil.`,`Applies to ${open.n>1?'all '+open.n+' mounts':'the mount'} in ${where}. Values per piece compared with the stock part.`)
    :open.fixed&&open.type!=='MissileLauncher'?T(`Fest verbaute Waffe (${sideTxt(open)}) – laut Spieldaten nicht tauschbar.`,`Built-in weapon (${sideTxt(open)}) – not swappable according to the game data.`)
    :open.fixed?T(`Fest verbautes Rack (${sideTxt(open)}) – tauschen kannst du die Raketen darin (Karte darunter).`,`Built-in rack (${sideTxt(open)}) – you can swap the missiles inside (card below).`)
    :T(`Passend für diesen Steckplatz (${sideTxt(open)}). Werte im Vergleich zum Standardteil.`,`Fits this slot (${sideTxt(open)}). Values compared with the stock part.`);
  fillList(); highlight(); const d=$k('drawer'); d.classList.add('open'); d.setAttribute('aria-hidden','false'); document.body.classList.add('kp-open'); $k('dx').focus({preventScroll:true});
}
/* ---------- sorting the choice ---------- */
// Per component type the player picks the key (a value, grade, class, price or name) and the direction; both are kept.
// Values sort best first (less is better for LOWER), grade A first, price cheapest first; parts without the value go last.
const GRADE={A:1,B:2,C:3,D:4};
const CLSORD=['Military','Stealth','Competition','Industrial','Civilian'];
const sortOf=s=>{const o=DB.sort[s.type]||{}; return {k:o.k||MAIN[s.type]||'name',r:!!o.r};};
function sortKeys(s,list){const ks=[]; const has=k=>list.some(it=>typeof it.stats[k]==='number');
  const m=MAIN[s.type]; if(m&&STAT[m]&&has(m)) ks.push(m);
  for(const k in STAT) if(k!==m&&has(k)) ks.push(k);
  if(list.some(it=>it.grade)) ks.push('grade'); if(list.some(it=>it.cls)) ks.push('cls');
  ks.push('price','name'); return ks;}
const sortLbl=k=>k==='grade'?T('Güte (A–D)','Grade (A–D)'):k==='cls'?T('Klasse','Class'):k==='price'?T('Preis','Price'):k==='name'?T('Name','Name'):T(STAT[k][0],STAT[k][1]);
function dirTxt(k,r){if(k==='grade') return r?T('D zuerst','D first'):T('A zuerst','A first');
  if(k==='cls') return r?T('Zivil zuerst','Civilian first'):T('Militär zuerst','Military first');
  if(k==='price') return r?T('teuerste zuerst','dearest first'):T('günstigste zuerst','cheapest first');
  if(k==='name') return r?'Z–A':'A–Z';
  return r?T('schwächste zuerst','weakest first'):T('beste zuerst','best first');}
// Compare by the main value of the slot, best first (tie-breaker for grade and class).
const mainCmp=(s,a,b)=>{const k=MAIN[s.type]; const x=a.stats[k], y=b.stats[k]; const nx=typeof x==='number', ny=typeof y==='number';
  if(nx!==ny) return nx?-1:1; if(!nx) return 0; return LOWER.has(k)?x-y:y-x;};
function sortList(s,list,k,r){const sg=r?-1:1, pr=it=>it.buy?.price;
  const key=it=>k==='grade'?GRADE[it.grade]:k==='cls'?(CLSORD.indexOf(it.cls)+1||null):k==='price'?pr(it):k==='name'?null:(typeof it.stats[k]==='number'?it.stats[k]:null);
  list.sort((a,b)=>{if(k==='name') return sg*String(a.name).localeCompare(String(b.name));
    const x=key(a), y=key(b), nx=x!=null&&x!==undefined, ny=y!=null&&y!==undefined;
    if(nx!==ny) return nx?-1:1;  // without the value: always last
    if(nx&&x!==y){const up=k==='grade'||k==='cls'||k==='price'||LOWER.has(k); return sg*(up?x-y:y-x);}
    return (k==='grade'||k==='cls'?mainCmp(s,a,b):0)||((pr(a)||9e9)-(pr(b)||9e9))||String(a.name).localeCompare(String(b.name));});}
// Group heading for grade and class, so equal ones read as one block.
const grpOf=(k,it)=>k==='grade'?(it.grade?T(`Güte ${it.grade}`,`Grade ${it.grade}`):T('ohne Güte','no grade')):k==='cls'?(it.cls?cls(it):T('ohne Klasse','no class')):null;
function fillSort(s,list){const so=sortOf(s), ks=sortKeys(s,list), k=ks.includes(so.k)?so.k:ks[0];
  $k('sortk').innerHTML=ks.map(x=>`<option value="${x}"${x===k?' selected':''}>${esc(sortLbl(x))}${x===MAIN[s.type]?T(' (Hauptwert)',' (main value)'):''}</option>`).join('');
  const b=$k('sortr'); b.textContent='⇅ '+dirTxt(k,so.r); b.setAttribute('aria-pressed',so.r?'true':'false');
  b.title=T('Reihenfolge umkehren','Reverse the order'); return {k,r:so.r};}
// Switch "calculate with quality"; only for slots with at least one part whose values depend on it.
function fillQual(s){const b=$k('qual'); b.hidden=!!s.fixed||!fitting(s).some(hasQ); if(b.hidden){dq=Q0; return;}
  const own=!QSTEPS.includes(dq), foc=document.activeElement, keep=foc?.closest?.('#kp-qb')&&(foc.dataset.q||'own');
  $k('qb').innerHTML=QSTEPS.map(q=>`<button type="button" class="btn" data-q="${q}" aria-pressed="${q===dq}">${q===Q0?T('normal (500)','normal (500)'):q}</button>`).join('')
    +`<label>${T('eigener Wert','own value')} <input type="text" inputmode="numeric" id="kp-qown" maxlength="6" placeholder="1–1000" autocomplete="off" class="${own?'on':''}" value="${own?dq:''}"></label>`;
  if(keep) (keep==='own'?$k('qown'):$k('qb').querySelector(`[data-q="${keep}"]`))?.focus({preventScroll:true});
  const old=KP.patch&&KP.q.patch&&!String(KP.patch).startsWith(KP.q.patch)?' '+T(`Achtung: Qualitätsdaten aus ${KP.q.patch}, Spielstand ist ${KP.patch}.`,`Note: quality data from ${KP.q.patch}, the game version is ${KP.patch}.`):'';
  $k('qnote').textContent=(dq===Q0?T('500 entspricht gekauften Teilen. Für gecraftete Teile wähl eine andere Stufe.','500 equals bought parts. Pick another level for crafted parts.')
    :T(`Ein Klick auf ein Teil baut es mit Q ${dq} ein, gerechnet mit Material dieser Qualität auf jedem Platz. Craftbare Teile stehen auch ohne Kaufpreis in der Liste.`,`A click on a part fits it with Q ${dq}, calculated with material of this quality in every slot. Craftable parts are listed even without a price.`))+old;}
function setQ(q){if(!open||q===dq){if(open) fillQual(open); return;} dq=q; fillList();}
// Ladder of one part: values at each level, thresholds for whole points, material and effect per slot.
function ladderHtml(it){const [m,mats]=KP.q.teile[it.uuid], pat=KP.q.muster[m], keys=QKEY[TYPE[it.uuid]]||{}, eff=Object.fromEntries(QROWS.map(q=>[q,qEff(it.uuid,q)]));
  const props=Object.keys(eff[Q0]), key=p=>(keys[p]||[]).find(k=>typeof it.stats[k]==='number'), nam=p=>{const k=key(p); return k?T(STAT[k][0],STAT[k][1]):T(...(QNAME[p]||[p,p]));};
  const rank=p=>key(p)?(key(p)===MAIN[TYPE[it.uuid]]?0:1):2; props.sort((a,b)=>rank(a)-rank(b));
  const pct=f=>{const d=Math.round((f-1)*1000)/10; return (d>0?'+':'')+fmt(d)+' %';};
  const val=(p,q)=>{const k=key(p), e=eff[q]?.[p]||qEff(it.uuid,q)[p]; return k?fmt(qVal(k,it.stats[k],e))+STAT[k][2]:pct(e[0]);};
  const steps=props.filter(p=>key(p)&&pat.some(([,f])=>f.some(x=>x[0]===p&&x[1]==='+'))).map(p=>{const out=[]; let last=null;
    for(let q=1;q<=1000;q++){const v=val(p,q); if(v!==last){out.push(q===1?`<b>${v}</b>`:`${T('ab','from')} ${q}: <b>${v}</b>`); last=v;}}
    return `<p>${nam(p)} ${T('ändert sich nur an Schwellen','only changes at thresholds')}: ${out.join(' · ')}</p>`;}).join('');
  return steps+`<div class="kp-lt"><table><thead><tr><th>${T('Qualität','Quality')}</th>${props.map(p=>`<th>${nam(p)}</th>`).join('')}</tr></thead><tbody>${QROWS.map(q=>
    `<tr${q===Q0?' class="nrm"':''}><td>${q}${q===Q0?' '+T('normal','normal'):''}</td>${props.map(p=>`<td>${val(p,q)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>
    <ul>${pat.map(([n,f],i)=>`<li>${esc(n)}: <b>${esc(mats[i])}</b> → ${f.length?f.map(x=>nam(x[0])).join(', '):T('ohne Wirkung','no effect')}</li>`).join('')}</ul>`;}
function fillList(){
  const s=open; fillQual(s); const fit=baseOf(cur(s)), fitQ=item(cur(s))?.q||'', own=pieces(s); const k=MAIN[s.type]; const lac=s.type==='Paints'; const only=$k('onlybuy').checked&&!lac; $k('onlybuy').closest('label').hidden=lac; const base=item(stock(s));
  const all=fitting(s).map(it=>atQ(it,dq));
  // Nothing buyable fits (e.g. the Hornet's nose turret, which no shop sells): show every fitting part instead of a dead end.
  const mine=it=>!!inv(it);
  let list=all.filter(it=>!only||it.buy||it.q||it.uuid===fit||mine(it)); let forced=only&&all.length>0&&!list.some(it=>(it.buy||it.q)&&it.uuid!==fit);
  if(forced) list=all.slice();
  const so=fillSort(s,list); sortList(s,list,so.k,so.r);
  // Own parts first, each half in the chosen order.
  const nMine=list.filter(mine).length; if(nMine) list=[...list.filter(mine),...list.filter(it=>!mine(it))];
  const dl=$k('dlist');
  if(s.blade&&!lac&&all.length<=1){forced=false; list=all.slice();}
  if(!list.length&&!own.length){dl.innerHTML=`<p class="kp-empty">${T('Keine ingame kaufbare Alternative bekannt. Haken oben entfernen, um auch nicht kaufbare Teile zu sehen (Loot, Crafting, Werksteile anderer Varianten).','No buyable alternative known. Untick the box above to also see parts you cannot buy (loot, crafting, stock parts of other variants).')}</p>`;return;}
  let lastG=null;
  // Values of a part with the difference to the stock part.
  const stTxt=it=>Object.entries(it.stats).filter(([kk,v])=>v!=null&&STAT[kk]).map(([kk,v])=>{const b=base?.stats?.[kk]; const d=(typeof v==='number'&&typeof b==='number')?Math.round((v-b)*10)/10:0;
      const good=LOWER.has(kk)?d<0:d>0; const lb=`${T(STAT[kk][0],STAT[kk][1])} ${fmtK(kk,v)}${STAT[kk][2]}`; return `${kk===so.k?`<b>${lb}</b>`:lb}${d?` <span class="kp-d ${good?'up':'down'}">${d>0?'+':''}${fmt(d)}</span>`:''}`}).join(' · ');
  // The player's crafted pieces come first, each with its place and the ship that holds it.
  const ownHtml=own.length?`<h4 class="kp-grp">🛠 ${T('Deine gecrafteten Teile','Your crafted parts')}</h4>`+own.map(it=>{const e=inv(it), hs=holders(it.v,s.id), here=cur(s)===it.v;
    return `<button type="button" class="kp-opt have${here?' cur':''}" data-v="${esc(it.v)}"><span class="on">${esc(it.name)}<span class="kp-tag on" title="${esc(qWords(it))}">${qTxt(it.q)}</span>${here?`<span class="kp-tag on">${T('verbaut','fitted')}</span>`:''}</span>
      <span class="op"><b>${e.n} ${T('Stück',e.n===1?'piece':'pieces')}</b>${hs.length?T('schon eingesetzt','already fitted'):here?'':T('nicht zugewiesen','not assigned')}</span><span class="os inv">📦 ${esc(invAt(e))}</span>
      ${hs.length?`<span class="os">🚀 ${T('eingesetzt in','fitted in')}: ${esc(hs.map(h=>h.txt).join(', '))}</span>`:''}<span class="os st">${stTxt(it)||'&nbsp;'}</span></button>`;}).join('')+(nMine||!list.length?'':`<h4 class="kp-grp">${T('Alle passenden Teile','All fitting parts')}</h4>`):'';
  const alone=s.blade&&!lac&&all.length<=1?`<p class="kp-forced">${s.fixed?T('Dieses Blade ist fest verbaut.','This blade is built in.'):T(`Für dieses Schiff gibt es noch kein anderes Blade im Spiel (Spielstand ${(KP.patch||'–').split('-')[0]}).`,`There is no other blade for this ship in the game yet (game version ${(KP.patch||'–').split('-')[0]}).`)}</p>`:'';
  dl.innerHTML=ownHtml+alone+(forced?`<p class="kp-forced">${T('Für diesen Steckplatz ist kein kaufbares Teil bekannt. Gezeigt werden deshalb alle passenden Teile (Loot, Crafting, Werksteile anderer Varianten).','No buyable part is known for this slot. All fitting parts are shown instead (loot, crafting, stock parts of other variants).')}</p>`:'')+list.map((it,i)=>{
    const e=inv(it);
    const sts=stTxt(it);
    const on=it.uuid===fit, same=on&&(it.q||'')===fitQ;
    const tags=(it.uuid===stock(s)&&!it.q?`<span class="kp-tag">${T('Standard','Stock')}</span>`:'')+(on?`<span class="kp-tag on">${T('verbaut','fitted')}${same?'':fitQ?` (${qTxt(fitQ)})`:` (${T('normal','normal')})`}</span>`:'')+(e?`<span class="kp-tag inv">✓ ${T('im Besitz','owned')}</span>`:'');
    const own=i===0&&nMine?`<h4 class="kp-grp">📦 ${T('In deinem Inventar','In your inventory')}</h4>`:nMine&&i===nMine?`<h4 class="kp-grp">${T('Nicht im Inventar','Not in the inventory')}</h4>`:''; if(own) lastG=null;
    const g=grpOf(so.k,it), gh=own+(g!=null&&g!==lastG?`<h4 class="kp-grp">${esc(g)}</h4>`:''); lastG=g;
    return gh+`<button type="button" class="kp-opt${same?' cur':''}${e?' have':''}" data-u="${it.uuid}">
      <span class="on">${esc(it.name)}${tags}</span>
      <span class="op">${it.q?`<b>${T('craften','craft')} ${qTxt(it.q)}</b>${it.buy?`${T('normal','normal')} ${fmt(it.buy.price)} aUEC`:''}`:it.buy?`<b>${fmt(it.buy.price)} aUEC</b>${esc(it.buy.shop)}`:lac?`<b>–</b>${T('kein Spielpreis','no in-game price')}`:`<b>–</b>${T('nicht kaufbar','not buyable')}${it.loot?' · Loot':''}${it.craft?' · Crafting':''}`}</span>
      <span class="os">${[s.cats?'S'+it.size:'',it.maker&&it.maker!=='Unknown'?esc(it.maker):'',it.grade?`${T('Güte','Grade')} ${esc(it.grade)}`:'',cls(it),dq!==Q0&&!it.q?(it.craft?T('Qualität ohne Wirkung','quality has no effect'):T('nicht craftbar, normale Werte','not craftable, normal values')):''].filter(Boolean).join(' · ')}</span>
      ${e?`<span class="os inv">📦 ${esc(invAt(e))}</span>`:''}${sts||!lac?`<span class="os st">${sts||'&nbsp;'}</span>`:''}</button>${hasQ(it)&&!s.fixed?`<details class="kp-lad" data-l="${it.uuid}"${ladOpen.has(it.uuid)?' open':''}><summary aria-label="${esc(T('Qualitätsstufen','Quality levels')+': '+it.name)}">${T('Qualitätsstufen','Quality levels')}</summary>${ladOpen.has(it.uuid)?ladderHtml(byKey[it.uuid]):''}</details>`:''}`}).join('');
  dl.querySelectorAll('.kp-opt').forEach(b=>b.addEventListener('click',()=>{const v=b.dataset.v||withQ(byKey[b.dataset.u],dq); if(INV.has('q:'+v)) assign(v); else choose(v);}));
  dl.querySelectorAll('.kp-lad').forEach(d=>d.addEventListener('toggle',()=>{const u=d.dataset.l; if(!d.open){ladOpen.delete(u); return;}
    if(!ladOpen.has(u)){ladOpen.add(u); d.insertAdjacentHTML('beforeend',ladderHtml(byKey[u]));}}));
}
// Fit a part; a new turret or rack resets the choices for its sub-mounts (the same one in another quality keeps them).
function choose(u){if(!open.sub&&baseOf(cur(open))!==baseOf(u)) dropSubs(open.id); state[open.id]=u; changed();}
function dropSubs(id){for(const k in state) if(k.startsWith(id+'|')) delete state[k]; for(const k of [...SPLIT]) if(k.startsWith(splitKey(id)+'|')) SPLIT.delete(k);}
// A crafted part taken out of its slot is free again: its assignment goes with it.
function changed(){const h=DB.have[inst]; if(h) for(const k in h) if(specOf(h[k])&&state[k]!==h[k]) delete h[k]; keepFit(); syncMerk(); render(); open=open&&(SL.find(s=>s.id===open.id)||open); if(open) fillList();}
function highlight(){box.querySelectorAll('.kp-card').forEach(c=>c.classList.toggle('sel',!!open&&c.dataset.id===open.id));
  box.querySelectorAll('#kp-wires path').forEach(p=>p.classList.toggle('on',!!open&&p.dataset.id===open.id));}
function closeDrawer(){const d=$k('drawer'); d.classList.remove('open'); d.setAttribute('aria-hidden','true'); document.body.classList.remove('kp-open'); const id=open?.id; open=null; highlight();
  if(id) box.querySelector(`.kp-card[data-id="${CSS.escape(id)}"]`)?.focus({preventScroll:true});}

/* ---------- events ---------- */
$k('dsplit').addEventListener('click',e=>{if(!open||!e.target.closest('button')) return; if(open.no) sameForAll(open); else splitGroup(open);});
$k('dclose').addEventListener('click',closeDrawer);
$k('dx').addEventListener('click',closeDrawer);
// A click outside the drawer and outside the cards closes it (cards switch the selection instead).
// The event path is taken at dispatch, so re-rendered (detached) list items still count as inside.
document.addEventListener('click',e=>{if(open&&!e.composedPath().some(n=>n.id==='kp-drawer'||n.classList?.contains('kp-card'))) closeDrawer();});
$k('onlybuy').addEventListener('change',fillList);
$k('sortk').addEventListener('change',e=>{if(!open) return; const o=sortOf(open); DB.sort[open.type]={k:e.target.value,r:o.k===e.target.value?o.r:false}; persist(); fillList();});
$k('sortr').addEventListener('click',()=>{if(!open) return; const o=sortOf(open); DB.sort[open.type]={k:$k('sortk').value||o.k,r:!o.r}; persist(); fillList();});
$k('qb').addEventListener('click',e=>{const b=e.target.closest('button[data-q]'); if(b) setQ(+b.dataset.q);});
// Own value: "873", " 873 " and "Q873" all work; out of range is set to the nearest end, anything else is dropped.
$k('qb').addEventListener('change',e=>{if(e.target.id!=='kp-qown') return; const n=parseInt(e.target.value.replace(/\D+/g,''),10); setQ(Number.isFinite(n)?Math.min(1000,Math.max(1,n)):dq);});
$k('dreset').addEventListener('click',()=>{delete state[open.id]; dq=Q0; if(!open.sub) dropSubs(open.id); changed();});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&open) closeDrawer();});
$k('resetall').addEventListener('click',()=>{for(const k in state) delete state[k]; SPLIT.clear(); changed();});
// "I have it" takes a part off the shopping list, "Buy after all" puts it back; the part stays fitted either way.
$k('shoplist').addEventListener('click',e=>{const a=e.target.closest('button[data-own]'), b=e.target.closest('button[data-unown]'); if(!a&&!b||!inst) return;
  const h=DB.have[inst]||(DB.have[inst]={}), y=DB.buy[inst]||(DB.buy[inst]={}), id=a?a.dataset.own:b.dataset.unown; if(!state[id]) return;
  // "Buy after all" also holds against the inventory, which may have another one in storage.
  // Back from "buy after all": the inventory counts again; only without a piece there is the mark set by hand.
  if(a){const was=y[id]; delete y[id]; if(was&&!a.dataset.fit) OWN=allot(); const s=SL.find(x=>x.id===id); if(a.dataset.fit||!was||need(s)>0) h[id]=state[id];} else{delete h[id]; y[id]=state[id];}
  for(const o of [DB.have,DB.buy]) if(!Object.keys(o[inst]).length) delete o[inst];
  persist(); render(); syncMerk();
  ($k('shoplist').querySelector(a?'button[data-own]':'button[data-unown]')||$k('shoplist').querySelector('button'))?.focus({preventScroll:true});});
$k('mode').addEventListener('click',e=>{const b=e.target.closest('button[data-mode]'); if(!b||DB.shop===b.dataset.mode) return;
  DB.shop=b.dataset.mode; persist(); renderShop(); syncMerk();});
$k('merk').addEventListener('click',e=>{if(!window.SCData||!inst||inst===LINK) return;
  if(e.target.closest('#kp-merkon')){DB.merk[inst]=true; persist(); syncMerk(); renderMerk();}
  // Stopping drops the open reminders of this ship; ticked ones stay in the list.
  else if(e.target.closest('#kp-merkoff')){delete DB.merk[inst]; persist(); SCData.syncAuto('kp',inst,[]); renderMerk();}});
$k('copylink').addEventListener('click',async e=>{const b=e.currentTarget, t=b.innerHTML;
  try{await navigator.clipboard.writeText(linkUrl()); b.textContent=T('Link kopiert ✓','Link copied ✓');}catch(err){b.textContent=T('Kopieren nicht möglich, Adresse aus der Adresszeile nehmen','Copy failed, take the address bar URL');}
  setTimeout(()=>{b.innerHTML=t;},1800);});
$k('ships').addEventListener('click',e=>{
  // "+ add to my ships": the ship in preview becomes a fleet entry and keeps its loadout.
  if(e.target.closest('#kp-linkadd')){const m=model(linkSlug), id=newId(linkSlug);
    SCFleet.upsert({id,uex:m.uex,model:m.model,name:''}); STATE[id]={...STATE[LINK]}; dropProbe(); show(id); keepFit(); return;}
  if(e.target.closest('#kp-linkdrop')){dropProbe(); const f=fleet()[0]; if(f) show(f.id); else {inst=null; renderShips();} return;}
  const b=e.target.closest('button[data-id]'); if(!b||b.dataset.id===inst) return; show(b.dataset.id);});
// Switch to a fleet entry (or the ship in preview) with its own loadout.
function show(id){if(open) closeDrawer(); inst=id;
  if(id===LINK){ship=model(linkSlug); state=STATE[LINK]=STATE[LINK]||{}; DB.last=LINK;} else {ship=model(slugOf(fleetEntry(id))); state=loadFit(id); DB.last=id;}
  persist(); setup(); drawShip(); render(); syncMerk();}
// Open a model in preview; looking at the model already in preview keeps its loadout.
function preview(slug){if(linkSlug!==slug) STATE[LINK]={}; linkSlug=slug; DB.probe={slug,fit:{...STATE[LINK]}}; show(LINK);}
function dropProbe(){linkSlug=null; delete STATE[LINK]; delete DB.have[LINK]; delete DB.buy[LINK]; DB.probe=null; if(DB.last===LINK) DB.last=null; persist();}
// Buttons of my fleet; the ship in preview is shown dashed and marked, with "add" and "discard" next to it.
function renderShips(){
  const btn=(id,lab,cls)=>`<button type="button"${cls?` class="${cls}"`:''} data-id="${esc(id)}" aria-pressed="${id===inst}"${cls?` title="${esc(T('Vorschau – nicht in deiner Flotte','Preview – not in your fleet'))}"`:''}>${esc(lab)}${cls?`<span class="kp-pv">${T('Vorschau','preview')}</span>`:''}</button>`;
  const fl=fleet(), lm=linkSlug?model(linkSlug):null;
  $k('ships').innerHTML=fl.map(f=>btn(f.id,label(f),'')).join('')
    +(lm?btn(LINK,nm(lm),'link')+(lm.uex!=null?`<button type="button" class="btn kp-linkadd" id="kp-linkadd">+ ${T('zu meinen Schiffen','add to my ships')}</button>`:'')
      +`<button type="button" class="btn kp-linkdrop" id="kp-linkdrop">${T('Vorschau schließen','Close preview')}</button>`:'');
  const none=!fl.length&&!linkSlug; $k('none').hidden=!none; $k('body').hidden=none;
}
// "My ships" dialog: the whole shared fleet (rename, remove) and the models of this tab to add.
function renderFleet(){
  const all=fleetAll();
  $k('fleet').innerHTML=all.length?all.map(f=>{const m=byUex[f.uex], cargo=SCFleet.cargoPosts(f.id);
    const notes=[m?'':T('noch nicht im Komponenten-Planer','not in the component planner yet'),DB.fit[f.id]?T('eigene Bestückung','own loadout'):'',cargo?T('Fracht an Bord (Logbuch)','cargo aboard (ledger)'):''].filter(Boolean);
    const B=window.SCBilder, ref={kind:'Schiff',id:f.id,model:f.model||nm(m),name:f.name}, pic=B?B.url(ref)||(m&&m.img):null;
    const pb=B?`<button type="button" class="kp-fpic" ${B.attr(ref)} aria-label="${esc(T('Bild zuordnen:','Assign picture:')+' '+label(f))}">${pic?`<img src="${pic}" alt="">`:'🖼'}</button>`:'';
    return `<div class="kp-frow${B?' pic':''}">${pb}<input type="text" data-name="${esc(f.id)}" value="${esc(f.name)}" placeholder="${esc(label(f,true))}" aria-label="${esc(T('Name für','Name for')+' '+(m?.name||f.model))}" maxlength="40">
      <button type="button" class="btn kp-del" data-del="${esc(f.id)}">${T('Entfernen','Remove')}</button><small>${esc(f.model||m?.name||'')}${notes.length?' · '+notes.join(' · '):''}</small></div>`;}).join('')
    :`<p class="kp-empty">${T('Noch keine Schiffe. Füg unten eins hinzu.','No ships yet. Add one below.')}</p>`;
  const n=all.length; $k('minecount').textContent=T(`${n} ${n===1?'Schiff':'Schiffe'} in deiner Flotte`,`${n} ${n===1?'ship':'ships'} in your fleet`);
}
// Use (career) of the game data in both languages.
const CAREER={Combat:['Kampf','Combat'],Industrial:['Industrie','Industrial'],Exploration:['Erkundung','Exploration'],Transporter:['Transport','Transport'],Support:['Unterstützung','Support']};
const careerTxt=c=>c?T(...(CAREER[c]||[c,c])):'';
// Filter choices: kept while the page is open, rebuilt in the current language.
const MF={mk:'',cr:'',so:'maker'};
function fillFilters(){
  const opt=(v,t,sel)=>`<option value="${esc(v)}"${v===sel?' selected':''}>${esc(t)}</option>`;
  const mks=[...new Set(KP.ships.map(x=>x.maker).filter(Boolean))].sort((a,b)=>a.localeCompare(b));
  const crs=[...new Set(KP.ships.map(x=>x.career).filter(Boolean))].sort((a,b)=>careerTxt(a).localeCompare(careerTxt(b)));
  $k('minemk').innerHTML=opt('',T('alle','all'),MF.mk)+mks.map(m=>opt(m,m,MF.mk)).join('');
  $k('minecr').innerHTML=opt('',T('alle','all'),MF.cr)+crs.map(c=>opt(c,careerTxt(c),MF.cr)).join('');
  $k('mineso').innerHTML=[['maker',T('Hersteller','Manufacturer')],['name',T('Name','Name')],['size',T('Größe','Size')],['career',T('Einsatz','Use')]].map(([v,t])=>opt(v,t,MF.so)).join('');
}
// "All ships": filtered and sorted; grouped under a heading when sorted by manufacturer, size or use.
function renderMine(){
  renderFleet();
  const q=$k('mineq').value.trim().toLowerCase(), all=fleetAll();
  const list=KP.ships.filter(x=>x.uex!=null&&(!MF.mk||x.maker===MF.mk)&&(!MF.cr||x.career===MF.cr)
    &&(!q||[nm(x),x.name,x.maker,x.role,careerTxt(x.career)].join(' ').toLowerCase().includes(q)));
  const byName=(a,b)=>nm(a).localeCompare(nm(b));
  const key={maker:x=>x.maker||'–',size:x=>x.size!=null?`${T('Größe','Size')} ${x.size}`:'–',career:x=>careerTxt(x.career)||'–',name:()=>''}[MF.so];
  const ord={maker:(a,b)=>key(a).localeCompare(key(b))||byName(a,b),name:byName,
    size:(a,b)=>(a.size??99)-(b.size??99)||byName(a,b),career:(a,b)=>key(a).localeCompare(key(b))||byName(a,b)}[MF.so];
  list.sort(ord);
  let last=null;
  $k('minelist').innerHTML=list.length?list.map(x=>{
    const have=all.filter(f=>f.uex===x.uex).length, g=key(x), head=g&&g!==last?`<h4>${esc(g)}</h4>`:''; last=g;
    const meta=[x.role,x.size!=null?`${T('Größe','Size')} ${x.size}`:'',have?T(`${have} in der Flotte`,`${have} in fleet`):'',x.slug===linkSlug?T('in Vorschau','in preview'):''].filter(Boolean).join(' · ');
    return head+`<div class="kp-mrow"><span class="kp-mn">${esc(nm(x))}${meta?`<small>${esc(meta)}</small>`:''}</span><span class="kp-mb">
      <button type="button" class="btn" data-view="${x.slug}" aria-label="${esc(T('Ansehen:','View:')+' '+nm(x))}">${T('Ansehen','View')}</button>
      <button type="button" class="btn primary" data-add="${x.slug}" aria-label="${esc(T('Zur Flotte:','Add to fleet:')+' '+nm(x))}">+ ${T('Flotte','Fleet')}</button></span></div>`;}).join('')
    :`<p class="kp-empty">${T('Kein Schiff passt zu Suche und Filter.','No ship matches the search and filters.')} <button type="button" class="btn" id="kp-mineclr">${T('Filter zurücksetzen','Reset filters')}</button></p>`;
}
function openMine(){$k('mineq').value=''; fillFilters(); renderMine(); const d=$k('mine'); if(d.showModal) d.showModal(); else d.setAttribute('open',''); $k('mineq').focus();}
function closeMine(){const d=$k('mine'); if(d.close) d.close(); else d.removeAttribute('open');}
$k('minelist').addEventListener('click',e=>{
  if(e.target.closest('#kp-mineclr')){MF.mk=MF.cr=''; $k('mineq').value=''; fillFilters(); renderMine(); return;}
  const v=e.target.closest('[data-view]'); if(v){preview(v.dataset.view); closeMine(); return;}
  const b=e.target.closest('[data-add]'); if(!b) return; const m=model(b.dataset.add);
  SCFleet.upsert({id:newId(m.slug),uex:m.uex,model:m.model,name:''}); renderMine(); $k('minecount').textContent+=' ✓';});
$k('fleet').addEventListener('click',e=>{const b=e.target.closest('[data-del]'); if(!b) return; const f=fleetEntry(b.dataset.del); if(!f) return;
  // Cargo aboard (cargo ledger) blocks removing: the cargo would lose its place.
  if(SCFleet.cargoPosts(f.id)){alert(T(`„${label(f)}“ hat im Fracht-Logbuch noch Fracht an Bord. Buch sie dort zuerst aus oder verschieb sie, dann kannst du das Schiff entfernen.`,`"${label(f)}" still has cargo aboard in the cargo ledger. Book it out or move it there first, then you can remove the ship.`)); return;}
  const fit=DB.fit[f.id]?T(' Seine Bestückung hier geht verloren.',' Its loadout here is lost.'):'';
  if(!confirm(T(`„${label(f)}“ aus deiner Flotte entfernen? Es verschwindet auch aus dem Fracht-Logbuch.${fit}`,`Remove "${label(f)}" from your fleet? It also disappears from the cargo ledger.${fit}`))) return;
  SCFleet.remove(f.id); delete DB.fit[f.id]; delete STATE[f.id]; if(DB.merk[f.id]){delete DB.merk[f.id]; if(window.SCData) SCData.syncAuto('kp',f.id,[]);}
  if(DB.last===f.id) DB.last=null; persist(); renderMine();});
$k('fleet').addEventListener('input',e=>{const i=e.target.closest('[data-name]'); if(!i) return; const f=fleetEntry(i.dataset.name);
  if(f) SCFleet.upsert({...f,name:i.value});});
$k('mineq').addEventListener('input',renderMine);
for(const [id,k] of [['minemk','mk'],['minecr','cr'],['mineso','so']]) $k(id).addEventListener('change',e=>{MF[k]=e.target.value; renderMine();});
$k('mineok').addEventListener('click',closeMine); $k('minex').addEventListener('click',closeMine);
$k('mine').addEventListener('close',afterMine);
$k('minebtn').addEventListener('click',openMine); $k('nonebtn').addEventListener('click',openMine);
// After a fleet change: stay on the shown ship if it is still plannable (or linked), else go to the first ship.
function afterMine(){
  if(inst===LINK||slugOf(fleetEntry(inst))){renderShips(); return;}
  const f=fleet()[0]; if(f) show(f.id); else {inst=null; renderShips();}
}
// The cargo ledger (or another tab) changed the fleet: refresh buttons and an open dialog.
SCFleet.onChange(()=>{if($k('mine').open) renderFleet(); afterMine();});
// Cockpit: the player assigned or removed an own picture.
document.addEventListener('sc:bilder',()=>{if(inst) drawShip(); if($k('mine').open) renderFleet();});
// Follow the page language (set by the header switch).
new MutationObserver(()=>{render(); if(open) openDrawer(open.id); drawShip(); requestAnimationFrame(wires); if($k('mine').open){fillFilters(); renderMine();}}).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
// The panel starts hidden: redraw the lines whenever it gets a size (tab shown, window resized).
new ResizeObserver(()=>requestAnimationFrame(wires)).observe($k('stage'));

/* ---------- start ---------- */
// A loadout link opens as the preview (and replaces an older one); the hash is cleared so a reload
// does not open it again. Without a link the last shown ship comes back, the preview included.
const fromLink=readHash();
if(fromLink){linkSlug=ship.slug; inst=LINK; DB.probe={slug:linkSlug,fit:{...STATE[LINK]}}; DB.last=LINK; persist();
  history.replaceState(null,'',location.href.split('#')[0]);}
else{if(DB.probe&&model(DB.probe.slug)){linkSlug=DB.probe.slug; STATE[LINK]={...DB.probe.fit};} else DB.probe=null;
  const fl=fleet(), f=fl.find(x=>x.id===DB.last)||fl[0];
  if(linkSlug&&(DB.last===LINK||!f)){inst=LINK; ship=model(linkSlug); state=STATE[LINK];}
  else if(f){inst=f.id; ship=model(slugOf(f)); state=loadFit(f.id);} else state={};}
setup(); drawShip(); render(); persist();
// Hook for a host page (the cockpit's jump from a ship's name): open a fleet ship; false if it has no top view here.
window.KPX={open(id){const f=fleetEntry(id); if(!f||!slugOf(f)) return false; if(id!==inst) show(id); return true;}};
// A loadout link opens the tab (S and the page's render() are the ship list's; the cockpit has neither).
if(fromLink&&typeof S!=='undefined'&&typeof window.render==='function'){S.view='kp'; window.render();}
})();
"""
