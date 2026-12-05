# Make the hub's index.html from one paper site's opening (Sense2Sim kit), with the 13 papers added.
# Run: python3 tools/make-hub.py <opening/index.html of a paper site>  (writes index.html)
import json, re, sys, html
src = open(sys.argv[1], encoding="utf-8").read()
UNI = "pages/universe/index.html"; WORLD = "pages/world/index.html#home"
ASSETS = "https://ambient-intelligence-lab-umich-eecs.github.io/Sense2Sim_Assets/"
# the public version of each paper (the owner, 2026-12-05: “所有这里link都改为公开版本，不用user study版本”)
BASE = "https://ambient-intelligence-lab-umich-eecs.github.io/Sense2Sim-{}/"
P = json.load(open("tools/papers.json", encoding="utf-8"))

def sub(old, new, s, n=1):
    if s.count(old) < 1: sys.exit("not found: " + old[:80])
    return s.replace(old, new) if n == 0 else s.replace(old, new, n)

s = src
s = re.sub(r"<title>[^<]*</title>", "<title>Sense2Sim</title>", s)
s = re.sub(r"https://ambient-intelligence-lab-umich-eecs\.github\.io/Sense2Sim_Universe/pages/universe/index\.html", UNI, s)
s = re.sub(r"https://ambient-intelligence-lab-umich-eecs\.github\.io/Sense2Sim_Universe/pages/world/index\.html#home", WORLD, s)
s = re.sub(r'<a href="\.\./#who" class="navgo" data-in>[^<]*</a>', '<a href="#papers" class="navgo">Simulators ›</a>', s)
s = re.sub(r'\s*<p class="thispaper">.*?</p>', '\n      <p class="thispaper">Thirteen sensing papers, each rebuilt as a simulator you can run</p>\n      <b class="plays ptotal" data-total hidden></b>', s, flags=re.S)
s = re.sub(r"(<h2>Sensing Universe</h2>\s*<p>Every paper is a star, gathered by how it senses\.)[^<]*", r"\1", s)
# the bar on a phone: "Sensing" left out, so the four ways in fit
s = re.sub(r'(<nav aria-label="Entrances">.*?</nav>)', lambda m: m.group(1).replace(">Sensing Universe<", "><span class=\"nl\">Sensing </span>Universe<").replace(">Sensing World<", "><span class=\"nl\">Sensing </span>World<"), s, flags=re.S)
# how it works: any paper in, the thirteen simulators out
s = re.sub(r'<span class="hsheet"><b>.*?</b>', '<span class="hsheet"><b>A sensing paper</b>', s, flags=re.S)
s = re.sub(r'<em>The paper goes in</em><strong>[^<]*</strong>', '<em>The paper goes in</em><strong>A paper</strong>', s)
s = re.sub(r"Reusable 3D models of devices, sensors and people, [^<]*</span>", "Reusable 3D models of devices, sensors and people.</span>", s)
s = re.sub(r'<a class="hnode hsim" id="node-sim" data-n="4" href="\.\./#who" data-in><span class="hmedia hsimpic"><img src="\.\./thumbs/use\.jpg" alt=""></span>\s*<span class="htext"><em>4</em><strong>[^<]*</strong><span>[^<]*</span></span></a>',
           '<a class="hnode hsim" id="node-sim" data-n="4" href="#papers"><span class="hmedia hsimpic"><img src="img/papers/LLAP.jpg" alt=""></span>\n          <span class="htext"><em>4</em><strong>The Simulators</strong><span>Each paper\'s method, run in its place with its devices.</span></span></a>', s)
s = s.replace('src="../about/assets.jpg"', 'src="img/assets.jpg"')
s = s.replace("From the whole field, to one paper you can run", "From the whole field, to papers you can run")
# no authors' check on the hub (it is one paper's)
s = re.sub(r"\s*<!-- the authors' check.*?</section>", "", s, flags=re.S)
# the way in: to the papers below
s = re.sub(r'<section class="cap capgo" id="cap-go">.*?</section>',
 '''<section class="cap capgo" id="cap-go">
      <h2>Now try the papers yourself</h2>
      <p>Thirteen papers, each rebuilt as a simulator. Every control runs the paper's own method.</p>
      <a class="gobtn" id="go" href="#papers">See the simulators <svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2 4l4 4 4-4"/></svg></a>
    </section>''', s, flags=re.S)

# more papers on the way: three cards, each a paper being written that turns into a simulator, in turn (CSS only)
def paper_anim():
    # a paper writes itself, a scan passes, the paper becomes a simulator (the house animation of the incoming cards)
    if True:
        lines = []
        for r in range(9):
            y = 270 + r * 46; x2 = 1010 if r % 4 != 3 else 880
            lines.append('<line class="ln" x1="590" y1="%d" x2="%d" y2="%d" style="--l:%d;--d:%.2fs"/>' % (y, x2, y, x2 - 590, 0.35 + r * 0.12))
        sheet = ('<g class="sheet"><rect x="520" y="90" width="560" height="725" rx="8"/>'
                 '<line class="ln tl" x1="620" y1="150" x2="980" y2="150" style="--l:360;--d:.1s"/>'
                 '<line class="ln tl" x1="680" y1="200" x2="920" y2="200" style="--l:240;--d:.2s"/>' + "".join(lines) +
                 '<path class="ln fg" d="M600 760 C 660 690, 720 690, 780 745 S 900 800, 1000 710" style="--l:520;--d:1.5s"/></g>')
        sim = ('<g class="sim"><rect class="bg" x="0" y="0" width="1600" height="900"/>'
               '<rect class="tag" x="90" y="110" width="170" height="34" rx="4"/>'
               '<rect class="tx" x="90" y="180" width="360" height="30" rx="6"/><rect class="tx" x="90" y="226" width="280" height="30" rx="6"/>'
               '<rect class="row on" x="90" y="300" width="420" height="58" rx="8"/><rect class="row" x="90" y="374" width="420" height="58" rx="8"/><rect class="row" x="90" y="448" width="420" height="58" rx="8"/>'
               '<rect class="plot" x="600" y="610" width="900" height="200" rx="10"/>'
               '<path class="wave" d="M630 710 Q 690 640 750 710 T 870 710 T 990 710 T 1110 710 T 1230 710 T 1350 710 T 1470 710"/>'
               '<ellipse class="ring" cx="1050" cy="330" rx="300" ry="110"/><ellipse class="ring r2" cx="1050" cy="330" rx="190" ry="70"/>'
               '<circle class="dot" cx="1050" cy="330" r="26"/></g>')
        scan = '<rect class="scan" x="0" y="0" width="60" height="900"/>'
        return sim + sheet + scan


def incoming():
    def card(n, mod):
        steps = '<span class="st s1">Reading the paper</span><span class="st s2">Building the model</span><span class="st s3">Checking it against the paper</span>'
        return ('      <div class="pcard incard" style="--mc: var(--%s); --k: %d" aria-hidden="true"><span class="pimg"><svg viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice">%s</svg></span>\n'
                '        <span class="ptext"><strong>In the making</strong><span class="steps">%s</span><em>%s</em></span></div>') % (mod.lower(), n, paper_anim(), steps, mod)
    mods = ["RF", "Optical", "Mechanical"]
    return ('    <div class="pgroup incoming" id="incoming" style="--n: 3"><h3>More papers incoming</h3>\n'
            '    <p class="inlead">More papers are being rebuilt with the same Sense2Sim skill. Each one lands here as a simulator when it passes its checks.</p>\n'
            '    <div class="pgrid">\n' + "\n".join(card(i, m) for i, m in enumerate(mods)) + '\n    </div></div>')


# the demo video, first on the page: an HLS ladder of five levels (480p, 720p, 1080p, 1440p, 2160p; H.264 High, ref 4:
# a film with ref 16 does not decode in Chrome on macOS), 32 parts of 4 s in each level, each part under GitHub's 100 MB
# limit; the 720p level joined without a new encode into one MP4 file for browsers that cannot play HLS
VIDEO = """
<section class="vid" id="video" aria-label="Sense2Sim demo video">
  <div class="vidbox">
    <video id="demo" controls playsinline preload="metadata" poster="video/poster.jpg" aria-label="Sense2Sim demo video, 2 minutes"></video>
    <div class="vcover" id="vcover" role="button" tabindex="0" aria-label="Play the film: Sense2Sim Demo in two minutes, with sound">
      <span class="vcchip" aria-hidden="true"><i></i>Film · 2:07</span>
      <span class="vchead" aria-hidden="true">
        <span class="vcbrand">Sense2Sim</span>
        <span class="vch1"><span>Turning Ubiquitous and Wearable Sensing</span> <span class="b">Research Into Interactive Physical Models</span></span>
        <span class="vctag">Thirteen sensing papers, each rebuilt as a simulator you can run</span>
        <b class="plays ptotal" data-total hidden></b>
      </span>
      <span class="vcstage" aria-hidden="true">
        <span class="incard vcanim" style="--mc: var(--acoustic); --k: 0"><svg viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid meet">@@ANIM@@</svg></span>
        <span class="vcrow"><span class="vcplay"><svg viewBox="0 0 24 24"><path d="M8 5.5v13l11-6.5z"/></svg></span>
          <span class="vcrt"><strong class="vctitle"><span class="vcagain">Watch again: </span>Demo in two minutes</strong>
          <span class="vcsub"><svg viewBox="0 0 24 24"><path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z"/><path class="w" d="M15.5 9.5a3.5 3.5 0 0 1 0 5M18 7a7 7 0 0 1 0 10"/></svg>With sound</span></span></span>
      </span>
      <span class="vcbar" aria-hidden="true"><span>0:00</span><span class="vctrack"></span><span>2:07</span></span>
    </div>
    <button class="vidplay" id="vidplay" type="button" aria-label="Play the video"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg></button>
    <button class="vidsound" id="vidsound" type="button" hidden><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z"/><path class="w" d="M16 9l5 6M21 9l-5 6"/></svg><span>Click for sound</span></button>
  </div>
  <div class="vidcap"><span>Sense2Sim Demo in two minutes</span><a href="#track" id="vidnext">Scroll to explore <svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2 4l4 4 4-4"/></svg></a></div>
</section>
"""
VIDEO = VIDEO.replace("@@ANIM@@", paper_anim())
VIDEO_JS = """<script>
// the demo video (the owner, 2026-12-05: “还是做成点击再直接有声播放吧，但是我想有一个好看的封面，来引导用户点击，并且告诉他这是
// 一个视频”; “也可以不从视频里面截，而是自己做动画，和其他跳转的动画一样”): a cover in the house animation (a paper writes
// itself and becomes a simulator), marked as a film; a click or Enter on it plays the film with sound. The page pauses the
// film when it is less than half in view or the tab is hidden, and goes on when it is back; a pause by the reader stays.
// The source: hls.js (from jsdelivr), the level that fits the player on this screen first, then by bandwidth; the parts load only once
// the film is asked for. Without MediaSource the browser's own HLS; on any failure the 720p file.
(function () {
  var v = document.getElementById("demo"), b = document.getElementById("vidplay"), snd = document.getElementById("vidsound"), cov = document.getElementById("vcover"),
      SRC = "video/demo.m3u8", MP4 = "video/demo-720p.mp4", h = null;
  var ready = false, held = false, blocked = false, seen = false, heard = false, mp4 = false; // held: paused by the page, to go on
  var entered = !document.getElementById("s2s-enter");
  b.hidden = true;
  function apart() { return document.pictureInPictureElement === v || document.fullscreenElement || document.webkitFullscreenElement || v.webkitDisplayingFullscreen; }
  // (the owner, 2026-12-05: “能不能读用户浏览器的渲染分辨率？这个是不是也可以用来adaptive”) the first level is the smallest whose
  // width fills the player on this screen (its width in CSS pixels times devicePixelRatio); hls.js then caps the levels to the
  // player's size (larger in full screen) and moves between them with the measured bandwidth
  function fit() {
    if (!h || !h.levels || !h.levels.length) return -1;
    var px = v.getBoundingClientRect().width * (window.devicePixelRatio || 1), i;
    for (i = 0; i < h.levels.length; i++) if (h.levels[i].width >= px * 0.9) return i;
    return h.levels.length - 1;
  }
  function kick() { if (h && !h.s2sLoading) { h.s2sLoading = true; if (h.levels && h.levels.length) h.startLevel = fit(); h.startLoad(-1); } }
  function go() {
    if (pend) { v.src = pend; pend = null; } // (the browser's own HLS gets its list only at the first play)
    kick(); var r = v.play();
    if (r && r.catch) r.catch(function (e) { if (e && e.name === "NotAllowedError") { blocked = true; idle(); cover(true); sync(); } });
  }
  // the cover: while it shows, the film under it takes no focus; its label says what a click does now
  function label() { cov.setAttribute("aria-label", cov.classList.contains("busy") ? "Loading the film" : (cov.classList.contains("again") ? "Watch again" : "Play the film") + ": Sense2Sim Demo in two minutes, with sound"); }
  function cover(on) {
    var had = cov.contains(document.activeElement) || cov === document.activeElement, inFilm = v === document.activeElement;
    cov.classList.toggle("gone", !on); cov.setAttribute("aria-hidden", on ? "false" : "true"); cov.tabIndex = on ? 0 : -1; v.inert = on; label();
    if (!on && had) v.focus(); else if (on && inFilm) cov.focus();
  }
  function idle() { cov.classList.remove("busy"); held = false; label(); }
  function start() {
    if (cov.classList.contains("gone") || cov.classList.contains("busy")) return; // (one start at a time)
    cov.classList.add("busy"); label(); v.muted = false; if (!v.volume) v.volume = 1; held = true;
    if (ready || h) go(); // (play() inside the click, so the browser lets the sound play; hls.js feeds it once the parts come)
  }
  v.inert = true;
  cov.addEventListener("click", start);
  cov.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); start(e); } });
  v.addEventListener("playing", function () { cov.classList.remove("busy", "again"); cover(false); });
  function auto() { if (ready && held && entered && !document.hidden && (seen || apart()) && v.paused) go(); }
  function hold() { if (!v.paused && !apart()) { held = true; v.pause(); } }
  function sync() { snd.hidden = heard || !(v.muted || v.volume === 0) || v.paused; }
  function toMp4() {
    if (mp4) { b.hidden = false; return; } mp4 = true;
    var t = v.currentTime; if (!v.paused) held = true;
    if (h) { h.destroy(); h = null; window.S2S_HLS = null; }
    v.addEventListener("loadedmetadata", function () { if (t > 0.5) v.currentTime = t; }, { once: true });
    pend = null; v.src = MP4; ready = true; if (cov.classList.contains("busy")) go(); else auto();
  }
  var pend = null;
  function native() { pend = SRC; ready = true; if (cov.classList.contains("busy")) go(); }
  function load() {
    var can = v.canPlayType("application/vnd.apple.mpegurl");
    if (!(window.MediaSource || window.ManagedMediaSource)) return can ? native() : toMp4();
    var s = document.createElement("script"); s.src = "https://cdn.jsdelivr.net/npm/hls.js@1.5.20/dist/hls.min.js";
    s.onerror = function () { can ? native() : toMp4(); };
    s.onload = function () {
      if (!window.Hls || !Hls.isSupported()) return s.onerror();
      h = new Hls({ capLevelToPlayerSize: true, maxBufferLength: 30, autoStartLoad: false }); window.S2S_HLS = h;
      h.on(Hls.Events.ERROR, function (e, d) { if (!d.fatal) return;
        if (d.type === Hls.ErrorTypes.NETWORK_ERROR && !/manifest/i.test(d.details) && !h.s2sRetried) { h.s2sRetried = true; h.startLoad(); return; }
        toMp4(); });
      h.on(Hls.Events.MANIFEST_PARSED, function () { ready = true; h.startLevel = fit(); if (cov.classList.contains("busy") && v.paused) go(); else auto(); });
      h.loadSource(SRC); h.attachMedia(v); };
    document.head.appendChild(s);
  }
  function focusFilm(e) { if (e && e.detail === 0) v.focus(); }
  b.addEventListener("click", function (e) { if (blocked) { v.muted = false; blocked = false; } held = true; b.hidden = true; focusFilm(e); if (ready) go(); });
  snd.addEventListener("click", function (e) { v.muted = false; if (!v.volume) v.volume = 1; focusFilm(e); if (v.paused) { held = true; if (ready) go(); } });
  v.addEventListener("play", function () { if (!v.muted && v.volume > 0) heard = true; if (!snd.s2sTimer) snd.s2sTimer = setTimeout(function () { snd.classList.add("mini"); }, 6000); kick(); held = false; blocked = false; b.hidden = true; sync(); });
  v.addEventListener("pause", function () { if (held || v.ended) return sync(); b.hidden = false; sync(); });
  v.addEventListener("ended", function () { held = false; sync(); if (apart()) return; b.hidden = true; cov.classList.add("again"); cover(true); }); // (in full screen the player's own controls replay it)
  v.addEventListener("volumechange", function () { if (!v.muted && v.volume > 0) heard = true; sync(); });
  v.addEventListener("error", function () { if (!mp4) toMp4(); else if (/\\.mp4$/.test(v.currentSrc)) { idle(); b.hidden = false; } });
  // (the owner: “这俩都做”) the first click on the playing, silent picture gives the sound, not a pause; the control bar works as usual
  v.addEventListener("click", function (e) {
    if (heard || !v.muted || v.paused || e.detail === 0 || apart()) return; var r = v.getBoundingClientRect(); if (e.clientY > r.bottom - 64) return;
    e.preventDefault(); e.stopImmediatePropagation(); v.muted = false; if (!v.volume) v.volume = 1;
  }, true);
  window.addEventListener("s2s-entered", function () { entered = true; auto(); });
  // the cover's drawing runs only while it is in view
  if ("IntersectionObserver" in window) new IntersectionObserver(function (es) { cov.classList.toggle("run", es[es.length - 1].isIntersecting); }).observe(cov); else cov.classList.add("run");
  document.addEventListener("visibilitychange", function () { if (document.hidden) hold(); else auto(); });
  if ("IntersectionObserver" in window) new IntersectionObserver(function (es) {
    var e = es[es.length - 1]; seen = e.isIntersecting && e.intersectionRatio >= 0.5;
    if (seen) auto(); else hold();
  }, { threshold: [0, 0.5, 1] }).observe(v); else { seen = true; }
  // one title, not two (the owner, 2026-12-05: “往下滑的时候，如果视频没有开，这个标题能不能直接继承给下面啊，不要显示俩”):
  // while the cover shows, the cover's title moves down with the scroll into the title of the scene below. A copy of the
  // scene's title flies from the cover's place to the scene's place; the two titles themselves are hidden while it flies.
  (function () {
    var hero = document.getElementById("cap-hero"), track = document.getElementById("track"), sec = document.getElementById("video");
    if (!hero || !track || !sec) return;
    var from = [cov.querySelector(".vcbrand"), cov.querySelector(".vch1"), cov.querySelector(".vctag"), cov.querySelector(".plays")];
    var to = [hero.querySelector(".eyebrow"), hero.querySelector("h1"), hero.querySelector(".thispaper"), hero.querySelector(".plays")];
    if (from.concat(to).some(function (x) { return !x; })) return;
    var fly = document.createElement("div"); fly.className = "cap s2sfly"; fly.setAttribute("aria-hidden", "true");
    var cl = to.map(function (x) { var c = x.cloneNode(true); c.removeAttribute("id"); fly.appendChild(c); return c; });
    document.body.appendChild(fly);
    var on = null, raf = 0, rest = [cov.querySelector(".vcstage"), cov.querySelector(".vcbar"), cov.querySelector(".vcchip"), document.querySelector(".vidcap")];
    var faded = null;
    function fade(a) {
      var v = a >= 1 ? "" : a.toFixed(3); if (v === faded) return; faded = v;
      rest.forEach(function (x) { if (x) { x.style.opacity = v; x.inert = a <= 0; } }); // (nothing that cannot be seen takes focus)
    } // (the rest of the cover gives way, so the title flies over nothing)
    function docTop(el) { return el.getBoundingClientRect().top + scrollY; }
    function ease(t) { return t * t * (3 - 2 * t); }
    function set(state) { // 0: only the cover's title shows; 1: only the copy shows, in flight; 2: the scene's title shows; 3: each title stays where it is
      if (state === on) return; on = state;
      cov.classList.toggle("flying", state === 1 || state === 2); hero.classList.toggle("flying", state < 2); fly.classList.toggle("on", state === 1);
    }
    var mq = window.matchMedia ? matchMedia("(prefers-reduced-motion: reduce)") : null, navEl = document.querySelector("header.nav");
    function step() {
      raf = 0;
      // the film was opened, or the cover waits for it or offers it again: each title stays where it is
      if (cov.classList.contains("gone") || cov.classList.contains("busy") || cov.classList.contains("again")) { fade(1); return set(3); }
      var nav = navEl ? navEl.getBoundingClientRect().height : 48;
      var t0 = Math.max(0, docTop(sec) - nav), t1 = docTop(track) - nav, k = t1 > t0 ? (scrollY - t0) / (t1 - t0) : 1;
      if (mq && mq.matches) { fade(1); return set(k < 0.5 ? 0 : 2); } // (less motion: the title changes place without a flight)
      fade(Math.max(0, 1 - k / 0.12));
      if (k <= 0) return set(0);
      // (at the end the copy stays until the scene has shown its own title again: intro.js fades it in after a fast jump; not after a jump past the scene)
      if (k >= 1 && !(on === 1 && scrollY - t1 < innerHeight * 0.6 && (parseFloat(hero.style.opacity || "1") < 0.95 || hero.style.visibility === "hidden"))) return set(2);
      set(1); var e = ease(Math.min(k, 1)), r = [];
      for (var i = 0; i < from.length; i++) r.push([from[i].getBoundingClientRect(), to[i].getBoundingClientRect()]); // (all reads, then all writes)
      for (i = 0; i < from.length; i++) {
        var a = r[i][0], b = r[i][1], c = cl[i];
        if (!b.width || !b.height) continue;
        var sc = (a.height / b.height) * (1 - e) + e, top = a.top + (b.top - a.top) * e,
            cx = (a.left + a.width / 2) + ((b.left + b.width / 2) - (a.left + a.width / 2)) * e;
        c.style.width = b.width + "px";
        c.style.transform = "translate(" + (cx - b.width * sc / 2) + "px," + top + "px) scale(" + sc + ")";
      }
      if (k >= 1) req();
    }
    function req() { if (!raf) raf = requestAnimationFrame(step); }
    addEventListener("scroll", req, { passive: true }); addEventListener("resize", req);
    if (mq) { if (mq.addEventListener) mq.addEventListener("change", req); else if (mq.addListener) mq.addListener(req); }
    new MutationObserver(req).observe(cov, { attributes: true, attributeFilter: ["class"] });
    step();
  })();
  load();
})();
</script>
"""

# the papers, in the page's flow under the scene
groups = []
for p in P:
    if not groups or groups[-1][0] != p["mod"]: groups.append((p["mod"], []))
    groups[-1][1].append(p)
cards = []
for mod, ps in groups:
    cards.append('    <div class="pgroup" style="--mc: var(--%s); --n: %d"><h3>%s</h3><div class="pgrid">' % (mod.lower(), len(ps), mod))
    for p in ps:
        cards.append('''      <a class="pcard" href="%s" target="_blank" rel="noopener"><span class="pimg"><img src="img/papers/%s.jpg" alt="" loading="lazy"></span>
        <span class="ptext"><strong>%s</strong><span>%s</span><em>%s</em><b class="plays" data-site="%s" hidden></b></span></a>''' % (BASE.format(p["repo"]), p["repo"], html.escape(p["short"]), html.escape(re.sub(r"^"+re.escape(p["short"])+r":\s*","",p["title"])), html.escape(p["venue"]), "Sense2Sim-" + p["repo"]))
    cards.append('    </div></div>')
papers = '''
<section class="papers" id="papers" aria-label="The papers">
  <div class="phead"><p class="howeye">The papers</p><h2>Thirteen papers you can run</h2>
    <p>Each opens its own simulator in a new tab: the paper's method, in its place, with its devices.</p></div>
%s
%s
  <p class="madeby pmade">The Sensing Universe, the Sensing World, the 3D assets and these simulators are generated by the Sense2Sim skill and AI agent models. AI agent models may make mistakes.</p>
</section>
''' % ("\n".join(cards), incoming())
s = sub("</main>", "</main>\n" + papers, s)
s = sub('<main class="track" id="track">', VIDEO + '\n<main class="track" id="track">', s)
s = sub("<!-- page:end -->", VIDEO_JS + "<!-- page:end -->", s)
# the scripts: no paper of its own, nothing of a simulator to fetch, no medal
s = re.sub(r"<script>\s*// this simulation's paper.*?</script>\s*", "", s, flags=re.S)
hub = json.dumps([{"g": p["g"], "i": p["i"], "short": p["short"]} for p in P], ensure_ascii=False)
s = sub('<script src="intro-data.js"></script>', '<script>\n// the papers that have a simulator: their stars in intro-data.js ({ g, i }), named in the Universe (intro.js)\nwindow.S2S_HUB = ' + hub + ';\n</script>\n<script src="intro-data.js"></script>', s)
s = re.sub(r'<script src="medal\.js"></script>\s*<script type="module" src="medal3d\.js"></script>\s*', "", s)
css = '''
/* ---- the hub: the thirteen papers, in the page's flow under the scene */
.papers { scroll-margin-top: var(--navh); position: relative; z-index: 1; background: var(--bg); padding: clamp(56px, 10vh, 120px) var(--gutter-r) 64px var(--gutter-l); border-top: 1px solid var(--line); }
.phead { text-align: center; margin: 0 auto clamp(28px, 5vh, 56px); max-width: 60ch; }
.phead .howeye { margin: 0; font: 600 clamp(14px, 1.2vw, 19px)/1 var(--mono); letter-spacing: .16em; text-transform: uppercase; color: var(--ink-3); }
.phead h2 { margin: 10px 0 0; font-weight: 600; letter-spacing: -0.03em; font-size: clamp(32px, 4.4vw, 68px); line-height: 1.16; padding-bottom: .1em; text-wrap: balance;
  background: linear-gradient(180deg, #ffffff 30%, #b9bcc6 100%); -webkit-background-clip: text; background-clip: text; color: transparent; }
.phead > p:last-child { margin: 12px auto 0; color: var(--ink-2); font-size: clamp(17px, 1.5vw, 24px); line-height: 1.4; text-wrap: balance; }
.pgroup { width: min(1760px, 100%); margin: 0 auto clamp(28px, 4vh, 48px); }
.pgroup h3 { margin: 0 0 14px; padding: 0 4px; font: 600 clamp(14px, 1.1vw, 18px)/1.2 var(--mono); letter-spacing: .16em; text-transform: uppercase; color: var(--mc); }
.pgrid { display: grid; grid-template-columns: repeat(var(--n, 3), minmax(0, 1fr)); gap: clamp(14px, 1.6vw, 24px); }
/* (each group fills the row: its cards share the width, two wider than three; one under another on a phone) */
@media (max-width: 720px) { .pgrid { grid-template-columns: minmax(0, 1fr); } }
.pcard { display: flex; flex-direction: column; min-width: 0; border: 1px solid var(--line); border-radius: 22px; background: var(--card); overflow: hidden;
  transition: border-color .3s ease, box-shadow .3s ease, transform .3s ease; }
.pcard:hover, .pcard:focus-visible { border-color: color-mix(in srgb, var(--mc) 70%, transparent); box-shadow: 0 0 44px color-mix(in srgb, var(--mc) 30%, transparent); transform: translateY(-3px); }
.pimg { display: block; aspect-ratio: 16 / 9; overflow: hidden; background: #0d1422; border-bottom: 1px solid var(--line); }
.pimg img { display: block; width: 100%; height: 100%; object-fit: cover; transition: transform .6s ease; }
.pcard:hover .pimg img { transform: scale(1.04); }
.ptext { display: flex; flex-direction: column; gap: 6px; padding: 16px 18px 18px; }
.ptext strong { font-size: clamp(22px, 1.8vw, 30px); font-weight: 600; letter-spacing: -0.02em; line-height: 1.15; overflow-wrap: anywhere; }
.pcard:hover .ptext strong { color: var(--mc); }
.ptext strong::after { content: " ›"; color: var(--ink-3); }
.ptext span { color: var(--ink-2); font-size: clamp(15px, 1.1vw, 18px); line-height: 1.38; }
.ptext em { font: 600 13px/1.3 var(--mono); font-style: normal; letter-spacing: .08em; text-transform: uppercase; color: var(--ink-3); margin-top: 4px; }
.papers .pmade { position: static; margin-top: 24px; }
/* how many times each simulator was tried (the kit's own pill, alpha.103: .capgo .plays), small for a card; shown only once the count comes */
.plays { display: inline-flex; align-items: center; gap: .64em; padding: .43em 1em .43em .57em; border-radius: 999px;
  background: rgba(255,255,255,.035); border: 1px solid rgba(255,255,255,.16); -webkit-backdrop-filter: blur(14px); backdrop-filter: blur(14px);
  color: #a1a1a6; font-weight: 500; line-height: 1.15; max-width: 100%; box-sizing: border-box; text-align: left; letter-spacing: 0; }
.ptext .plays { align-self: flex-start; margin-top: 10px; font-size: 14px; }
.vcover .vchead .plays { margin-top: 2.6cqh; font-size: min(2.7cqh, 2.2cqw); }
.cap .plays { display: flex; width: fit-content; margin: 18px auto 0; font-size: clamp(13px, min(1.15vw, 2vh), 17px); }
.plays[hidden], .ptext .plays[hidden] { display: none; }
.plays .pl-stack, .plays .pn { flex: none; }
.plays .sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
.plays b { font: inherit; }
.plays .pl-stack { display: block; width: 4em; height: 2.57em; overflow: visible; } /* (56 × 36 px at 14 px) */
.ptext .plays .pl-stack { width: 3.2em; height: 2.06em; } /* (a card: 0.8 ×) */
.plays .pl-stack .e { fill: none; stroke: rgba(255,255,255,.38); stroke-width: 1; }
.plays .pl-stack .ring { fill: none; stroke: #d9f272; stroke-width: 1.2; opacity: 0; transform-box: fill-box; transform-origin: center; }
.plays .pn { display: inline-flex; font-weight: 700; font-size: 1.3em; font-variant-numeric: tabular-nums; line-height: 1; height: 1em; overflow: hidden; }
.plays .pn > b, .plays .pn .pd, .plays .pn .pd b { background: linear-gradient(90deg, #d9f272, #6b98ff 45%, #c7a2ff); background-size: var(--pw, 4em) 100%; -webkit-background-clip: text; background-clip: text; color: transparent; }
.plays .pd { display: inline-flex; flex-direction: column; height: 1em; transform: translateY(calc(var(--to) * -1em)); } /* (the number, also where no motion rule applies) */
.plays .pd b { display: block; height: 1em; line-height: 1; }
@media (prefers-reduced-motion: no-preference) {
  .ptext .plays, .vchead .plays { opacity: 0; transform: translateY(8px); transition: opacity .7s ease, transform .7s ease; }
  .ptext .plays.in, .vchead .plays.in { opacity: 1; transform: none; }
  .plays .pl-stack .b { opacity: 0; transform: translateY(-14px); transition: transform .55s cubic-bezier(.3,1.5,.5,1) var(--d), opacity .25s ease var(--d); }
  .plays.in .pl-stack .b { opacity: 1; transform: none; }
  .plays.in .pl-stack .ring { animation: pring 2.2s ease-out var(--d) infinite; }
  .plays:not(.in) .pd { transform: translateY(0); }
  .plays .pd { transition: transform 1.6s cubic-bezier(.16,1,.3,1); transition-delay: calc(.25s + var(--i) * 90ms); }
}
.plays.snap, .plays.snap * { transition: none !important; }
.plays.snap { opacity: 1 !important; transform: none !important; }
.s2sfly .plays { max-width: none; white-space: nowrap; } /* (the flying copy: its box has no width of its own) */
.plays.still, .plays.still * { transition: none !important; animation: none !important; }
.plays.still .pl-stack .ring { opacity: .6; }
@media (prefers-reduced-motion: reduce) { .plays .pl-stack .ring { opacity: .6; } }
@keyframes pring { 0% { opacity: .7; transform: scale(1); } 80%, 100% { opacity: 0; transform: scale(2.6); } }

/* ---- more papers incoming: a paper is written, a scan passes, it turns into a simulator; three cards in turn */
.incoming h3 { background: linear-gradient(90deg, var(--acoustic), var(--rf) 38%, var(--electric) 68%, var(--optical)); -webkit-background-clip: text; background-clip: text; color: transparent; display: inline-block; }
.incoming .inlead { margin: -4px 0 16px; padding: 0 4px; max-width: 70ch; color: var(--ink-2); font-size: clamp(15px, 1.2vw, 19px); line-height: 1.45; }
.incard { border-style: dashed; cursor: default; }
.incard:hover { transform: none; box-shadow: none; border-color: var(--line); }
.incard .pimg { background: #0b111c; } .incard svg { display: block; width: 100%; height: 100%; }
.incard .ptext strong::after { content: none; } .incard .ptext strong { color: var(--ink); }
.incard .sheet rect { fill: #f6f5f0; }
.incard .ln { stroke: #3a3d45; stroke-width: 10; stroke-linecap: round; stroke-dasharray: var(--l); stroke-dashoffset: var(--l); fill: none; }
.incard .ln.tl { stroke: #16181d; stroke-width: 18; } .incard .ln.fg { stroke: var(--mc); stroke-width: 9; }
.incard .sim { opacity: 0; } .incard .sim .bg { fill: #0f1a2c; }
.incard .sim .tag { fill: var(--mc); opacity: .85; } .incard .sim .tx { fill: rgba(255,255,255,.55); }
.incard .sim .row { fill: none; stroke: rgba(255,255,255,.18); stroke-width: 3; } .incard .sim .row.on { stroke: var(--mc); fill: color-mix(in srgb, var(--mc) 14%, transparent); }
.incard .sim .plot { fill: none; stroke: rgba(255,255,255,.16); stroke-width: 3; }
.incard .sim .wave { fill: none; stroke: var(--mc); stroke-width: 8; stroke-linecap: round; }
.incard .sim .ring { fill: none; stroke: var(--mc); stroke-width: 4; opacity: .55; } .incard .sim .ring.r2 { opacity: .35; }
.incard .sim .dot { fill: #fff; filter: drop-shadow(0 0 18px var(--mc)); }
.incard .scan { fill: var(--mc); opacity: 0; filter: blur(10px); }
.incard .steps { display: grid; }
.incard .st { grid-area: 1 / 1; opacity: 0; } .incard .st.s1 { opacity: 1; }
/* one cycle: 9 s; the cards start a third apart; only while the section is in view (the hub's script adds .run) */
@media (prefers-reduced-motion: no-preference) {
:is(.incoming.run, .vcover.run:not(.gone)) .incard .ln { animation: inDraw 9s ease-out infinite; animation-delay: calc(var(--k) * 3s + var(--d)); }
:is(.incoming.run, .vcover.run:not(.gone)) .incard .sheet { animation: inSheet 9s ease-in-out infinite; animation-delay: calc(var(--k) * 3s); }
:is(.incoming.run, .vcover.run:not(.gone)) .incard .sim { animation: inSim 9s ease-in-out infinite; animation-delay: calc(var(--k) * 3s); }
:is(.incoming.run, .vcover.run:not(.gone)) .incard .scan { animation: inScan 9s linear infinite; animation-delay: calc(var(--k) * 3s); }
:is(.incoming.run, .vcover.run:not(.gone)) .incard .wave { stroke-dasharray: 120 40; animation: inWave 1.2s linear infinite; }
:is(.incoming.run, .vcover.run:not(.gone)) .incard .dot { animation: inDot 3s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }
:is(.incoming.run, .vcover.run:not(.gone)) .incard .st.s1 { animation: inS1 9s infinite; animation-delay: calc(var(--k) * 3s); }
:is(.incoming.run, .vcover.run:not(.gone)) .incard .st.s2 { animation: inS2 9s infinite; animation-delay: calc(var(--k) * 3s); }
:is(.incoming.run, .vcover.run:not(.gone)) .incard .st.s3 { animation: inS3 9s infinite; animation-delay: calc(var(--k) * 3s); }
}
@keyframes inDraw { 0% { stroke-dashoffset: var(--l); } 30%, 59% { stroke-dashoffset: 0; } 60%, 100% { stroke-dashoffset: var(--l); } } /* (reset while the page is hidden) */
@keyframes inSheet { 0%, 40% { opacity: 1; transform: none; } 50% { opacity: 0; transform: translateY(-20px); } 92% { opacity: 0; } 100% { opacity: 1; } }
@keyframes inSim { 0%, 42% { opacity: 0; } 52%, 88% { opacity: 1; } 96%, 100% { opacity: 0; } }
@keyframes inScan { 0%, 36% { opacity: 0; transform: translateX(-80px); } 38% { opacity: .7; } 50% { opacity: .7; transform: translateX(1640px); } 51%, 100% { opacity: 0; transform: translateX(1640px); } }
@keyframes inWave { to { stroke-dashoffset: -160; } }
@keyframes inDot { 0%, 100% { transform: translate(-120px, 20px); } 50% { transform: translate(120px, -20px); } }
@keyframes inS1 { 0%, 31% { opacity: 1; } 33%, 100% { opacity: 0; } }
@keyframes inS2 { 0%, 34% { opacity: 0; } 36%, 64% { opacity: 1; } 66%, 100% { opacity: 0; } }
@keyframes inS3 { 0%, 67% { opacity: 0; } 69%, 96% { opacity: 1; } 98%, 100% { opacity: 0; } }
@media (max-width: 720px) { .incard:nth-child(n+2) { display: none; } }
/* less motion: the simulator, still */
@media (prefers-reduced-motion: reduce) { .incard .sheet, .incard .scan { display: none; } .incard .sim { opacity: 1; } .incoming .incard .st.s1 { opacity: 0; } .incoming .incard .st.s3 { opacity: 1; } }
.incoming.still .incard .sheet, .incoming.still .incard .scan { display: none; } .incoming.still .incard .sim { opacity: 1; } .incoming.still .incard .st.s1 { opacity: 0; } .incoming.still .incard .st.s3 { opacity: 1; }

/* ---- the demo video, first: the whole screen under the bar, the film as large as fits */
.vid { padding: calc(var(--navh) + clamp(12px, 2.4vh, 28px)) var(--gutter-r) clamp(14px, 3vh, 32px) var(--gutter-l); min-height: 100vh; min-height: 100dvh;
  display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 14px; scroll-margin-top: 0; }
.vidbox { position: relative; width: min(100%, calc((100vh - var(--navh) - 110px) * 16 / 9)); width: min(100%, calc((100dvh - var(--navh) - 110px) * 16 / 9)); aspect-ratio: 16 / 9; border-radius: 18px; overflow: hidden;
  border: 1px solid var(--line); background: #05070b; box-shadow: 0 0 80px rgba(107,152,255,.16); }
.vidbox video { display: block; width: 100%; height: 100%; background: #000; }
.vidplay { position: absolute; left: 50%; top: 50%; width: clamp(64px, 8vw, 104px); height: clamp(64px, 8vw, 104px); transform: translate(-50%, -50%); border: 0; border-radius: 50%; cursor: pointer;
  background: linear-gradient(90deg, var(--acoustic), #9fc1ff); box-shadow: 0 0 50px rgba(159,193,255,.45); display: grid; place-items: center; transition: transform .25s ease; }
.vidplay:hover { transform: translate(-50%, -50%) scale(1.06); } .vidplay[hidden] { display: none; }
.vidplay svg { width: 44%; height: 44%; fill: #000; margin-left: 6%; }
/* the title that flies from the cover to the scene below (copies of the scene's title) */
.cap.s2sfly { position: fixed !important; left: 0; right: auto; top: 0 !important; z-index: 40; margin: 0; padding: 0; pointer-events: none; opacity: 1 !important; transform: none !important; visibility: hidden !important; }
.cap.s2sfly.on { visibility: visible !important; }
.s2sfly > * { position: absolute; left: 0; top: 0; margin: 0 !important; transform-origin: 0 0; box-sizing: border-box; }
.vcover.flying .vchead { visibility: hidden; }
#cap-hero.flying > :not(.cue) { opacity: 0; }
#cap-hero .plays { transition: none; } #cap-hero.flying > .plays { opacity: 0; } /* (the scene's pill and its flying copy change places at once, with no fade) */ /* (not hidden from screen readers: the page keeps its h1) */
/* the cover: the house animation behind, a film's marks on it (a chip, a large play button, the length, a player's bar) */
.vcover { position: absolute; inset: 0; z-index: 2; cursor: pointer; overflow: hidden; background: #0b111c; transition: opacity .45s ease, visibility 0s linear 0s; }
.vcover.gone { opacity: 0; visibility: hidden; pointer-events: none; transition: opacity .45s ease, visibility 0s linear .45s; }
.vcover:focus-visible { outline: 3px solid #9fc1ff; outline-offset: -3px; }
.vcover { display: flex; flex-direction: column; align-items: center; padding: 9cqh 4cqw 11cqh; }
.vidbox, .vcover { container-type: size; } /* (the box too: the cover's own padding in cq units measures the box, not the window) */
.vcover .vcchip { position: absolute; left: clamp(10px, 1.6vw, 22px); top: clamp(10px, 1.6vw, 22px); display: inline-flex; align-items: center; gap: 8px; padding: 6px 12px;
  border-radius: 999px; background: rgba(5,7,11,.7); border: 1px solid rgba(255,255,255,.2); color: #fff; font-size: clamp(11px, 1vw, 14px); font-weight: 700; letter-spacing: .08em; text-transform: uppercase; }
.vcover .vcchip i { width: 8px; height: 8px; border-radius: 50%; background: #ff5b5b; box-shadow: 0 0 10px #ff5b5b; }
.vcover .vchead { flex: none; display: flex; flex-direction: column; align-items: center; text-align: center; width: 100%; }
.vcover .vcstage { flex: 1; min-height: 0; width: 100%; margin-top: 4cqh; display: flex; flex-direction: column; align-items: center; gap: 3cqh; } /* (one under the other, none over another: the title, the play row in the middle, the drawing under it; the owner, 2026-12-05: “不重叠，上下排，播放按钮放中间，这个动画放下面”) */
.vcover .vcstage .vcrow { order: -1; flex: none; }
.vcover .vcanim { position: relative; flex: 1 1 0; min-height: 0; height: auto; max-width: 100%; aspect-ratio: 16 / 9; border-radius: 1.6cqh; overflow: hidden; border: 1px solid rgba(255,255,255,.12); }
.vcover .vcanim svg { display: block; width: 100%; height: 100%; }
.vcover .vcbrand { font-size: min(12cqh, 10cqw); font-weight: 700; letter-spacing: -0.035em; line-height: 1.08;
  background: linear-gradient(90deg, var(--acoustic), var(--rf) 38%, var(--electric) 68%, var(--optical)); -webkit-background-clip: text; background-clip: text; color: transparent; }
.vcover .vch1 { margin-top: 1.2cqh; font-size: min(5.2cqh, 4cqw); font-weight: 700; line-height: 1.22; letter-spacing: -0.022em; color: #fff; max-width: 24em; text-wrap: balance; }
.vcover .vch1 > span { display: block; } .vcover .vch1 .b { color: #c9ccd4; }
.vcover .vctag { margin-top: 1.8cqh; font-size: min(3.1cqh, 2.5cqw); color: var(--ink-2); line-height: 1.3; }
.vcover .vcrow { display: flex; align-items: center; gap: min(2.4cqh, 2cqw); text-align: left; }
.vcover .vcrt { display: flex; flex-direction: column; gap: .6cqh; }
.vcover .vcplay { flex: none; width: min(12cqh, 10cqw); height: min(12cqh, 10cqw); border-radius: 50%; display: grid; place-items: center;
  background: linear-gradient(90deg, var(--acoustic), #9fc1ff); box-shadow: 0 0 0 0 rgba(159,193,255,.55), 0 0 60px rgba(159,193,255,.35); transition: transform .25s ease; }
.vcover .vcplay svg { width: 42%; height: 42%; fill: #000; margin-left: 7%; }
.vcover:hover .vcplay { transform: scale(1.07); }
.vcover .vctitle { color: #fff; font-size: min(4.4cqh, 3.3cqw); line-height: 1.15; }
.vcover .vcagain { display: none; } .vcover.again .vcagain { display: inline; }
.vcover .vcsub { display: inline-flex; align-items: center; gap: .5em; color: var(--ink-2); font-size: min(3cqh, 2.4cqw); }
.vcover .vcsub svg { width: 1.3em; height: 1.3em; fill: currentColor; } .vcover .vcsub svg .w { fill: none; stroke: currentColor; stroke-width: 2; stroke-linecap: round; }
.vcover .vcbar { position: absolute; left: clamp(12px, 2vw, 28px); right: clamp(12px, 2vw, 28px); bottom: clamp(10px, 1.8vw, 24px); display: flex; align-items: center; gap: 12px;
  color: rgba(255,255,255,.75); font-size: clamp(11px, .95vw, 14px); font-variant-numeric: tabular-nums; }
.vcover .vctrack { position: relative; flex: 1; height: 4px; border-radius: 2px; background: rgba(255,255,255,.22); }
.vcover.busy .vcplay { background: rgba(255,255,255,.12); box-shadow: none; }
.vcover.busy .vcplay svg { display: none; }
.vcover.busy .vcplay::after { content: ""; width: 44%; height: 44%; border-radius: 50%; border: 4px solid rgba(255,255,255,.25); border-top-color: #fff; }
@media (prefers-reduced-motion: no-preference) { .vcover.busy .vcplay::after { animation: vcspin .8s linear infinite; } }
@media (prefers-reduced-motion: reduce) { .vcover, .vcover.gone, .vcover .vcplay { transition: none; } .vcover:hover .vcplay { transform: none; } }
@keyframes vcspin { to { transform: rotate(360deg); } }
@media (prefers-reduced-motion: no-preference) { .vcover:not(.busy):not(.gone) .vcplay { animation: sndPulse 2s ease-out infinite; } }
@media (max-width: 700px) and (orientation: portrait) { .vidbox:has(.vcover:not(.gone)) { aspect-ratio: 4 / 5; } .vcover.gone { transition: none; }
  .vcover { padding: 13cqw 4cqw 13cqw; } .vcover .vcstage { margin-top: 5cqw; gap: 4cqw; }
  .vcover .vcbrand { font-size: 13cqw; } .vcover .vch1 { font-size: 4.9cqw; } .vcover .vctag { font-size: 3.8cqw; }
  .vcover .vcplay { width: 13cqw; height: 13cqw; } .vcover .vctitle { font-size: 5cqw; } .vcover .vcsub { font-size: 3.8cqw; } }
@media (max-width: 380px) { .vcover .vcbar span:not(.vctrack) { display: none; } }
/* the sound (the owner, 2026-12-05: “现在很难找到 取消静音按钮”): first large in the middle of the film, after 6 s small
   in its corner; both in the colours of the play button, with a slow pulse */
.vidsound { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%); display: inline-flex; align-items: center; gap: 12px;
  padding: 16px 28px 16px 22px; border: 0; border-radius: 999px; background: linear-gradient(90deg, var(--acoustic), #9fc1ff); color: #000;
  font-family: inherit; font-size: clamp(16px, 1.5vw, 22px); font-weight: 700; line-height: 1; cursor: pointer; white-space: nowrap;
  box-shadow: 0 0 0 0 rgba(159,193,255,.55), 0 10px 40px rgba(0,0,0,.45);
  transition: left .6s cubic-bezier(.6,0,.3,1), top .6s cubic-bezier(.6,0,.3,1), transform .6s cubic-bezier(.6,0,.3,1), padding .6s ease, font-size .6s ease; }
.vidsound.mini { left: 14px; top: 14px; transform: none; padding: 10px 16px 10px 12px; font-size: 15px; gap: 8px; }
.vidsound:hover { filter: brightness(1.08); } .vidsound[hidden] { display: none; }
.vidsound svg { width: 1.3em; height: 1.3em; fill: #000; flex: none; } .vidsound svg .w { fill: none; stroke: #000; stroke-width: 2.2; stroke-linecap: round; }
@media (prefers-reduced-motion: no-preference) { .vidsound { animation: sndPulse 2s ease-out infinite; } }
@keyframes sndPulse { 0% { box-shadow: 0 0 0 0 rgba(159,193,255,.6), 0 10px 40px rgba(0,0,0,.45); } 70%, 100% { box-shadow: 0 0 0 18px rgba(159,193,255,0), 0 10px 40px rgba(0,0,0,.45); } }
@media (prefers-reduced-motion: reduce) { .vidsound { transition: none; } }
@media (max-width: 700px) { .vidsound { padding: 10px 16px 10px 12px; font-size: 14px; gap: 8px; } .vidsound.mini { left: 8px; top: 8px; padding: 7px 12px 7px 9px; font-size: 13px; } }
.vidcap { width: min(100%, calc((100vh - var(--navh) - 110px) * 16 / 9)); width: min(100%, calc((100dvh - var(--navh) - 110px) * 16 / 9)); display: flex; flex-wrap: wrap; justify-content: space-between; gap: 6px 18px; color: var(--ink-3); font-size: clamp(14px, 1.1vw, 17px); }
.vidcap a { color: var(--ink-2); display: inline-flex; align-items: center; gap: 8px; } .vidcap a:hover { color: var(--ink); }
.vidcap svg { width: 12px; height: 12px; fill: none; stroke: currentColor; stroke-width: 1.6; stroke-linecap: round; }
@media (prefers-reduced-motion: no-preference) { .vidcap svg { animation: nudge 1.9s ease-in-out infinite; } }
@media (max-width: 700px) and (orientation: portrait) { .vid { min-height: 0; padding-top: calc(var(--navh) + 16px); } .vidbox, .vidcap { width: 100%; } .vidbox { border-radius: 12px; } }
@media (max-height: 520px) { .vid { gap: 8px; padding-top: calc(var(--navh) + 8px); padding-bottom: 8px; } .vidbox, .vidcap { width: min(100%, calc((100vh - var(--navh) - 56px) * 16 / 9)); width: min(100%, calc((100dvh - var(--navh) - 56px) * 16 / 9)); } }
@media (max-width: 600px) { .nav .nl { display: none; } }
/* a narrow phone: the five entrances ("Simulators ›" is the longest) fit the bar */
@media (max-width: 420px) { .nav .brand { font-size: 16px; } .nav nav { font-size: 12.5px; gap: 9px; } }
/* how it works on a phone: the five steps fit the stage (names only, smaller pictures) */
@media (max-width: 600px) {
  .how .howhead h2 { font-size: 26px; } .howgrid { gap: 10px 14px; }
  .howgrid .htext > span { display: none; }
  .how .gate-media, .hmedia { border-radius: 14px; }
  #gate-uni .gate-media, .hpaper .hmedia { aspect-ratio: 4 / 3; max-height: 17vh; }
  #node-assets .hmedia, #gate-world .gate-media, .hsim .hmedia { aspect-ratio: 16 / 9; max-height: 15vh; }
  .htext strong { font-size: 19px; }
}
@media (prefers-reduced-motion: reduce) { .pcard, .pimg img { transition: none; } .pcard:hover { transform: none; } }
'''
s = sub("</style>", css + "</style>", s)
PLAYS_JS = r'''<script>
// how many times each simulator was tried, from the kit's feedback service (alpha.103: ?counts=1 gives
// {"ok":true,"counts":{"Sense2Sim-LLAP":{"people":12,"visits":30,"weeks":{"<Monday yyyy-MM-dd>":7,...}},...}}); every
// visit counts, the same reader again too (the owner, 2026-12-05: “改为times 被try了多少次”); one fetch a page load; a card
// shows its pill only when the count comes and is more than 0. The icon: the last 8 weeks, one column of balls a week
// (the owner: “用小球堆出量 竖着堆放表示”, “小球没问题”), as the kit's own pill draws it
(function () {
  var URL_ = "https://script.google.com/macros/s/AKfycbw_pzgsHGV_sqcWgCvdHgdYBe7U1y-17fbvVPtfTzwvG5plu8RRf9q409QoDaIAaBqe/exec?counts=1";
  var pills = [].slice.call(document.querySelectorAll(".plays[data-site]")); if (!pills.length || !window.fetch) return;
  // a count: a whole number 0 or more (a number, or digits), else 0
  function num(x) { var n = typeof x === "number" ? x : (typeof x === "string" && /^\d+$/.test(x) ? +x : NaN); return Number.isSafeInteger(n) && n >= 0 ? n : 0; }
  // the last 8 weeks' visits, oldest first. The service names a week by its Monday in its own time zone; this week is the
  // reader's Monday, or the service's newest week where that is up to 7 days later (a reader behind the service's clock).
  // Visits counted before the service kept weeks go to this week.
  function lastWeeks(weeks, visits) {
    var DAY = 864e5, ok = {}, kept = 0, now = new Date(), cur = Date.UTC(now.getFullYear(), now.getMonth(), now.getDate()) - ((now.getDay() + 6) % 7) * DAY;
    Object.keys(weeks || {}).forEach(function (k) {
      if (!/^\d{4}-\d{2}-\d{2}$/.test(k)) return; var t = Date.parse(k + "T00:00:00Z"), v = num(weeks[k]); if (!isFinite(t)) return;
      ok[t] = (ok[t] || 0) + v; kept += v; if (t > cur && t - cur <= 7 * DAY) cur = t;
    });
    var out = []; for (var k = 7; k >= 0; k--) out.push(ok[cur - 7 * k * DAY] || 0);
    if (visits > kept) out[7] += visits - kept;
    return out;
  }
  // one column a week; a ball is "unit" visits, at most 5 a column; an empty week is a faint dot; this week's top ball pulses
  function stack(v) {
    var R = 5, unit = Math.max(1, Math.ceil(Math.max.apply(null, v) / R)), col = ["#d9f272", "#b9e08a", "#93c7a8", "#7fb0d8", "#6b98ff", "#8a9cff", "#a8a0ff", "#c7a2ff"];
    var D = 5.4, out = "", ring = "";
    v.forEach(function (x, c) {
      var n = x > 0 ? Math.min(R, Math.max(1, Math.round(x / unit))) : 0, cx = (3 + c * 7).toFixed(1);
      if (!n) { out += '<circle class="b e" style="--d:' + (0.12 + 0.09 * c).toFixed(2) + 's" cx="' + cx + '" cy="32.8" r="2.2"/>'; return; } // (a week with none: one hollow ball, the owner, 2026-12-05 “上线吧”)
      for (var r = 0; r < n; r++) {
        var cy = (36 - 3.2 - r * 7).toFixed(1), d = (0.12 + 0.09 * c + 0.05 * r).toFixed(2);
        out += '<circle class="b" style="--d:' + d + 's" cx="' + cx + '" cy="' + cy + '" r="' + (D / 2) + '" fill="' + col[c] + '"/>';
        if (c === v.length - 1 && r === n - 1) ring = '<circle class="ring" style="--d:' + (+d + .6).toFixed(2) + 's" cx="' + cx + '" cy="' + cy + '" r="' + (D / 2) + '"/>';
      }
    });
    return { svg: '<svg class="pl-stack" viewBox="0 0 56 36" aria-hidden="true">' + out + ring + "</svg>", unit: unit };
  }
  function fill(el, n, wk) {
    var sig = n + "|" + wk.join(","); if (el.s2sSig === sig && !el.hidden) return; el.s2sSig = sig;
    var txt = n.toLocaleString("en-US"), who = n === 1 ? "time" : "times", d = 0, num = "", st = stack(wk);
    for (var k = 0; k < txt.length; k++) {
      var c = txt.charAt(k);
      if (c < "0" || c > "9") { num += "<b>" + c + "</b>"; continue; }
      var col = ""; for (var j = 0; j <= 9; j++) col += "<b>" + j + "</b>";
      num += '<b class="pd" style="--to:' + c + ";--i:" + (d++) + '">' + col + "</b>";
    }
    el.title = "Tries per week, the last 8 weeks (one ball = " + st.unit + (st.unit === 1 ? " try" : " tries") + "; a hollow ball: none that week): " + wk.join(", ");
    el.innerHTML = st.svg + '<b aria-hidden="true">Tried</b><b class="pn" aria-hidden="true">' + num + '</b><b aria-hidden="true">' + who + "</b>" +
      '<b class="sr">Tried ' + txt + " " + who + "</b>";
    el.hidden = false;
  }
  // (the owner, 2026-12-05: “hub的最后每个paper入口的地方鼠标hover就要出来这个动画，然后数字要滚动翻页效果”): each time the
  // pointer comes onto a card, or the card takes focus, its dots pop in and its digits roll again from 0
  var mq = window.matchMedia ? matchMedia("(prefers-reduced-motion: reduce)") : null;
  function replay(el) {
    var card = el.closest(".pcard"); if (!card || el.s2sReplay) return; el.s2sReplay = true;
    function go() {
      if (!el.classList.contains("in") || el.hidden || (mq && mq.matches)) return;
      el.classList.add("snap"); el.classList.remove("in"); void el.offsetWidth; el.classList.remove("snap"); el.classList.add("in");
    }
    card.addEventListener("mouseenter", go); card.addEventListener("focus", go);
  }
  function show(el) {
    if (el.s2sShown) return; el.s2sShown = true;
    if (!("IntersectionObserver" in window)) return el.classList.add("in");
    var io = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { io.disconnect(); requestAnimationFrame(function () { el.classList.add("in"); }); } }, { threshold: 0.6 });
    io.observe(el);
  }
  // the last reply is kept in this browser: a return visit shows the pills at once, and the fresh reply follows
  var KEY = "s2s-hub-counts", last = null;
  function apply(j, raw) {
    if (!j || !j.ok || !j.counts || raw === last) return; last = raw;
    var sum = 0, all = [0, 0, 0, 0, 0, 0, 0, 0];
    pills.forEach(function (el) {
      var c = j.counts[el.getAttribute("data-site")], n = c ? num(c.visits) : 0;
      if (!n) { el.hidden = true; el.s2sSig = null; return; }
      var wk = lastWeeks(c.weeks, n); wk.forEach(function (x, k) { all[k] += x; });
      sum += n; fill(el, n, wk); show(el); replay(el);
    });
    // (the owner, 2026-12-05: “我需要在hub显示总计 放在标题下面…然后play换成try”): the total, under the title on the cover
    // and in the scene below (and in the copy that flies between them, which shows its end state at once)
    [].forEach.call(document.querySelectorAll(".plays[data-total]"), function (el) {
      if (!sum) { el.hidden = true; el.s2sSig = null; return; }
      fill(el, sum, all); if (el.closest(".s2sfly")) el.classList.add("still", "in"); else show(el);
    });
    if (sum > 0) try { window.dispatchEvent(new Event("resize")); } catch (e) {} // (the scene below lays its pages out under the title, now taller)
  }
  try { var kept = localStorage.getItem(KEY); if (kept) apply(JSON.parse(kept), kept); } catch (e) {}
  fetch(URL_, { cache: "no-store" }).then(function (r) { return r.ok ? r.text() : null; }).then(function (t) {
    if (!t) return; var j = JSON.parse(t); if (!j || !j.ok || !j.counts) return;
    try { localStorage.setItem(KEY, t); } catch (e) {}
    apply(j, t);
  }).catch(function () {});
})();
</script>
<!-- page:end -->'''
s = sub("<!-- page:end -->", '<script>\n// more papers incoming: the cards\' animation runs only while they are in view\n(function () { var el = document.getElementById("incoming"); if (!el) return;\n  if (!("IntersectionObserver" in window)) { el.classList.add("still"); return; }\n  new IntersectionObserver(function (es) { es.forEach(function (e) { el.classList.toggle("run", e.isIntersecting); }); }, { rootMargin: "0px" }).observe(el); })();\n</script>\n<!-- page:end -->', s)
s = sub("<!-- page:end -->", PLAYS_JS, s)
for bad in ("../", "data-in", "Sense2Sim_Universe", "S2S_PAPER =", "id=\"cap-badge\"", "thumbs/use.jpg"):
    if bad in s: sys.exit("left from the paper's opening: " + bad)
open("index.html", "w", encoding="utf-8").write(s)
print("ok", len(s))
