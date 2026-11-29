"""Build an HTML proof page comparing two builds of the font in the browser.

The page sets the same control strings (HHMHH, nnmnn ...), words, code,
Cyrillic, Greek and running text in both builds, side by side or flipped in
place (press F), at real screen sizes, with a blur slider for the squint
test. Characters whose outline differs between the builds are listed, and
can be underlined in the text.

Usage:
    # build main somewhere else first, e.g. in a git worktree:
    git worktree add /tmp/main main && (cd /tmp/main && make install build-font)
    make build-font
    uv run python -m nordwand_mono.scripts.colour_proof /tmp/main/fonts/ttf fonts/ttf \\
        --labels "main,this branch" -o proof
    uv run python -m nordwand_mono.scripts.serve proof 8002   # http://localhost:8002/

Each directory needs NordwandMono-Regular (and optionally -Bold, -Italic)
as .ttf or .otf files.
"""

import argparse
import html
import json
from pathlib import Path

from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont

STYLES = {"regular": "Regular", "bold": "Bold", "italic": "Italic"}
FACE = {"regular": (400, "normal"), "bold": (700, "normal"), "italic": (400, "italic")}


def find_font(directory, family, style):
    for ext in ("ttf", "otf"):
        path = Path(directory) / f"{family}-{style}.{ext}"
        if path.exists():
            return path
    return None


def outline(font, glyph_name):
    pen = DecomposingRecordingPen(font.getGlyphSet())
    font.getGlyphSet()[glyph_name].draw(pen)
    return pen.value


def changed_characters(pairs):
    """Characters drawn differently in any of the (before, after) font pairs."""
    changed = set()
    for before, after in pairs:
        bc, ac = before.getBestCmap(), after.getBestCmap()
        for code in sorted(set(bc) & set(ac)):
            if chr(code) in changed:
                continue
            if (
                outline(before, bc[code]) != outline(after, ac[code])
                or before["hmtx"][bc[code]] != after["hmtx"][ac[code]]
            ):
                changed.add(chr(code))
    return "".join(sorted(changed))


def script_json(value):
    """JSON safe to place inside a <script> element."""
    return json.dumps(value).replace("</", "<\\/")


def main():
    parser = argparse.ArgumentParser(description="HTML proof page comparing two builds")
    parser.add_argument("before", help="Directory with the earlier build's fonts")
    parser.add_argument("after", help="Directory with the new build's fonts")
    parser.add_argument(
        "--family",
        default="NordwandMono",
        help="File name prefix (default NordwandMono)",
    )
    parser.add_argument(
        "--labels",
        default="before,after",
        help="Comma-separated names for the two builds",
    )
    parser.add_argument(
        "-o", "--output", default="proof", help="Output directory (default proof)"
    )
    args = parser.parse_args()

    labels = [part.strip() for part in args.labels.split(",")]
    if len(labels) != 2:
        raise SystemExit("--labels needs two names, e.g. 'main,this branch'")
    out = Path(args.output)
    (out / "fonts").mkdir(parents=True, exist_ok=True)

    styles, faces, pairs = [], [], []
    for key, style in STYLES.items():
        paths = [find_font(d, args.family, style) for d in (args.before, args.after)]
        if not all(paths):
            if key == "regular":
                raise SystemExit(
                    f"No {args.family}-Regular.ttf or .otf in both directories"
                )
            continue
        fonts = [TTFont(p) for p in paths]
        pairs.append(fonts)
        for side, path in zip(("before", "after"), paths):
            web = TTFont(path)
            web.flavor = "woff2"
            web.save(out / "fonts" / f"{side}-{key}.woff2")
            weight, slant = FACE[key]
            faces.append(
                f'@font-face{{font-family:NW{side.title()};src:url(fonts/{side}-{key}.woff2) format("woff2");'
                f"font-weight:{weight};font-style:{slant}}}"
            )
        styles.append(key)

    changed = changed_characters(pairs)
    shown = changed if len(changed) <= 400 else changed[:400] + " ..."
    summary = (
        f"{len(changed)} characters are drawn differently in {html.escape(labels[1])}: "
        f'<span class="list">{html.escape(shown)}</span>'
        if changed
        else "No character is drawn differently in the two builds."
    )
    page = (
        TEMPLATE.replace("__FACES__", "\n".join(faces))
        .replace("__BEFORE__", html.escape(labels[0]))
        .replace("__AFTER__", html.escape(labels[1]))
        .replace("__SUMMARY__", summary)
        .replace("__LABELS__", script_json(labels))
        .replace("__STYLES__", script_json(styles))
        .replace("__CHANGED__", script_json(changed))
    )
    (out / "index.html").write_text(page, encoding="utf-8")
    print(f"Wrote {out / 'index.html'}: {len(changed)} characters differ")


TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Nordwand colour proof</title>
<link rel="icon" href="data:,">
<style>
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#0f1217);--ink:light-dark(#10131a,#e8e9ec);--mute:light-dark(#5b606b,#9aa0ab);--rule:light-dark(#d9dbe0,#2a2f38);--before:light-dark(#c1121f,#ff6b6b);--after:light-dark(#0b4f8a,#6cb0ff)}
*{box-sizing:border-box;min-width:0}
[hidden]{display:none!important}
html{scroll-padding-top:120px}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 system-ui,-apple-system,"Segoe UI",sans-serif;overflow-x:clip}
__FACES__
.band{padding:clamp(24px,3.5vw,48px) max(5vw,16px)}
.wrap{max-width:1240px;margin:0 auto}
h1{font-size:clamp(32px,4.4vw,44px);line-height:1.05;letter-spacing:-.02em;margin:0 0 10px;font-weight:650}
.lede{margin:0;max-width:92ch;color:var(--mute)}
.lede b{color:var(--ink)}
.key{display:inline-flex;align-items:center;gap:6px;font-weight:600}
.key i{width:12px;height:12px;border-radius:2px;display:inline-block}
.o{color:var(--before)}.e{color:var(--after)}
.rail{position:sticky;top:0;z-index:5;background:color-mix(in srgb,var(--bg) 92%,transparent);backdrop-filter:blur(6px);border-block:1px solid var(--rule);padding:10px max(5vw,16px)}
.rail .wrap{display:flex;flex-wrap:wrap;gap:10px 22px;align-items:center}
.grp{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.grp>span,.grp label{font-size:14px;color:var(--mute)}
.seg{display:inline-flex;border:1px solid var(--rule);border-radius:8px;overflow:hidden}
.seg button{font:inherit;font-size:15px;min-height:40px;min-width:40px;padding:0 11px;border:0;background:transparent;color:var(--ink);cursor:pointer}
.seg button+button{border-left:1px solid var(--rule)}
.seg button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
.seg button:focus-visible,.flip:focus-visible,input:focus-visible{outline:2px solid var(--after);outline-offset:2px}
input[type=range]{width:120px;accent-color:var(--after)}
.chk{display:inline-flex;align-items:center;gap:6px;font-size:15px;min-height:40px;cursor:pointer}
.chk input{width:18px;height:18px;accent-color:var(--after)}
.flip{font:inherit;font-weight:600;font-size:15px;min-height:40px;padding:0 14px;border-radius:8px;border:1px solid var(--after);background:transparent;color:var(--after);cursor:pointer}
.plate{border-top:1px solid var(--rule);padding-top:18px;margin-top:26px}
.plate:first-child{margin-top:0;border-top:0;padding-top:0}
.plate h2{font-size:20px;line-height:1.2;margin:0 0 4px;font-weight:600}
.plate p.n{margin:0 0 12px;color:var(--mute);font-size:15px;max-width:75ch}
.cols{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.flipmode .cols{grid-template-columns:minmax(0,1fr)}
.col h3{font-size:14px;line-height:1.3;margin:0 0 6px}
.spec{border-radius:8px;padding:16px 18px;font-size:var(--size,14px);line-height:1.6;white-space:pre-wrap;overflow-wrap:anywhere;filter:blur(var(--blur,0px));font-weight:var(--wt,400);font-style:var(--st,normal);font-kerning:none;font-variant-ligatures:none}
.paper-dark .spec{background:#16181d;color:#e6e6e6}
.paper-light .spec{background:#ffffff;color:#121212;box-shadow:inset 0 0 0 1px var(--rule)}
.f-before{font-family:NWBefore,monospace}.f-after{font-family:NWAfter,monospace}
mark.c{background:none;color:inherit;text-decoration:underline 2px;text-underline-offset:4px;text-decoration-color:#e8a33d}
.status{font-weight:600;font-size:15px}
.foot{color:var(--mute);font-size:14px}
.foot .list{font-family:NWAfter,monospace;color:var(--ink);overflow-wrap:anywhere}
@media(max-width:700px){.cols{grid-template-columns:minmax(0,1fr)}html{scroll-padding-top:200px}.rail{position:static}}
</style>
</head>
<body class="paper-dark">
<header class="band">
  <div class="wrap">
    <h1>Nordwand colour proof</h1>
    <p class="lede">The same text in <span class="key o"><i style="background:var(--before)"></i>__BEFORE__</span> and <span class="key e"><i style="background:var(--after)"></i>__AFTER__</span>, in your browser at real screen sizes. Look for letters that read darker than their neighbours. <b>Flip</b> swaps the two in place, which shows small differences best; the blur slider is the squint test.</p>
  </div>
</header>
<div class="rail" role="toolbar" aria-label="Proof settings">
  <div class="wrap">
    <div class="grp"><span id="l-size">Size</span><div class="seg" id="size" aria-labelledby="l-size"></div></div>
    <div class="grp"><span id="l-style">Style</span><div class="seg" id="style" aria-labelledby="l-style"></div></div>
    <div class="grp"><span id="l-paper">Paper</span><div class="seg" id="paper" aria-labelledby="l-paper"></div></div>
    <div class="grp"><span id="l-view">View</span><div class="seg" id="view" aria-labelledby="l-view"></div></div>
    <div class="grp"><label for="blur">Squint</label><input type="range" id="blur" min="0" max="2.5" step="0.25" value="0"></div>
    <label class="chk"><input type="checkbox" id="mark"> Underline changed letters</label>
    <div class="grp" id="flipgrp" hidden><button class="flip" id="flip" type="button">Flip (F)</button><span class="status" id="status"></span></div>
  </div>
</div>
<main class="band"><div class="wrap" id="plates"></div></main>
<footer class="band foot"><div class="wrap">
  <p>__SUMMARY__</p>
  <p>Sizes are CSS pixels: on a high-density screen each is drawn with two or three times as many device pixels, so try your editor's actual size.</p>
</div></footer>
<script>
{
const LABELS=__LABELS__;
const STYLES=__STYLES__;
const CH=new Set([...__CHANGED__]);
const PLATES=[
 {t:"Capital control strings",n:"Each test letter between H or O. In an even font no letter in a line reads darker than the H's.",x:"HHMHH  HHWHH  HHNHH  HHAHH\\nHHVHH  HHKHH  HHXHH  HHYHH\\nOOMOO  OOWOO  OONOO  OOKOO\\nHMHWHNHAHVHKHXH"},
 {t:"Lowercase control strings",n:"The same test with n and o.",x:"nnmnn  nnwnn  nnknn  nnvnn  nnxnn\\noomoo  oowoo  ookoo  oovoo  ooxoo\\nnmnwnknvnxnmmnwwnkkn"},
 {t:"Words where dark letters cluster",n:"Doubled and neighbouring dense letters are where uneven colour shows first.",x:"MINIMUM HAMMER MAXIMUM WALKWAY KNACK\\nNAVY VAN AXEMAN KNOWN WAX MAMMAL\\nmammoth awkward knack skywalk vexing\\nwinnow swim knows commit mummy waxwork"},
 {t:"Code",n:"Comments, identifiers and symbols at editor sizes.",x:"# Make the max-width work with markdown\\nimport numpy as np\\n\\nMAX_WINDOW = 64  # kernel width in px\\n\\ndef make_kernel(k: int, mask: np.ndarray) -> np.ndarray:\\n    \\"\\"\\"Normalise a k-by-k window, masked.\\"\\"\\"\\n    w = np.ones((k, k)) * mask\\n    return w / max(w.sum(), 1e-9)\\n\\n## Known issues\\n### Week 47: KV cache, wakeword model, NAV menu"},
 {t:"Cyrillic and Greek",n:"Letters that share a construction with Latin ones should keep the same colour.",x:"ННЖНН  ннжнн  ннкнн  НННИНН  ННХНН\\nЖУРНАЛ МУЖЧИНА КАМИН ХИМИК\\nжук кожа камин химик книжка можно\\nΑΝΑΚΑΜΨΗ ΜΝΗΜΗ ΚΑΝΩΝ ΧΑΟΣ\\nκάνω νέα κίνηση μάχη ακμή"},
 {t:"Running text",n:"A paragraph shows the overall texture: it should read as an even grey.",x:"Pack my box with five dozen liquor jugs. The quick brown fox jumps over the lazy dog while a wizard's job is to vex chumps quickly in fog. Sphinx of black quartz, judge my vow: Kim's jukebox, max volume, woke the whole town. 0123456789 #!@$%&*(){}[]<>=+-~"}
];
const esc=s=>s.replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const st={size:14,style:"regular",paper:"dark",view:"side",blur:0,mark:false,flipped:false};
try{Object.assign(st,JSON.parse(localStorage.getItem("nwproof")||"{}"));st.flipped=false}catch(e){}
if(!STYLES.includes(st.style))st.style="regular";
const save=()=>{try{localStorage.setItem("nwproof",JSON.stringify(st))}catch(e){}};
const OPTS={size:[11,12,13,14,16,20,28],style:STYLES,paper:["dark","light"],view:["side","flip"]};
const NAMES={regular:"Regular",bold:"Bold",italic:"Italic",dark:"Dark",light:"Light",side:"Side by side",flip:"Flip"};
const body=x=>st.mark?[...x].map(c=>CH.has(c)?'<mark class="c">'+esc(c)+'</mark>':esc(c)).join(""):esc(x);
const plates=document.getElementById("plates");
const render=()=>{
  const flip=st.view==="flip";
  const both=[["before",LABELS[0]],["after",LABELS[1]]];
  const cols=flip?[both[st.flipped?0:1]]:both;
  plates.innerHTML=PLATES.map(p=>'<section class="plate"><h2>'+esc(p.t)+'</h2><p class="n">'+esc(p.n)+'</p><div class="cols">'+cols.map(([k,l])=>'<div class="col"><h3 class="'+(k==="before"?"o":"e")+'">'+esc(l)+'</h3><div class="spec f-'+k+'">'+body(p.x)+'</div></div>').join("")+'</div></section>').join("");
  const r=document.documentElement.style;
  r.setProperty("--size",st.size+"px");r.setProperty("--blur",st.blur+"px");
  r.setProperty("--wt",st.style==="bold"?700:400);r.setProperty("--st",st.style==="italic"?"italic":"normal");
  document.body.className="paper-"+st.paper+(flip?" flipmode":"");
  document.getElementById("flipgrp").hidden=!flip;
  const s=document.getElementById("status");s.textContent="Showing "+(st.flipped?LABELS[0]:LABELS[1]);s.className="status "+(st.flipped?"o":"e");
  for(const k of Object.keys(OPTS))for(const b of document.querySelectorAll("#"+k+" button"))b.setAttribute("aria-pressed",String(String(st[k])===b.dataset.v));
};
for(const [k,vals] of Object.entries(OPTS)){
  const el=document.getElementById(k);
  el.innerHTML=vals.map(v=>'<button type="button" data-v="'+v+'" aria-pressed="false">'+(k==="size"?v:NAMES[v])+'</button>').join("");
  el.addEventListener("click",ev=>{const b=ev.target.closest("button");if(!b)return;st[k]=k==="size"?Number(b.dataset.v):b.dataset.v;save();render()});
}
const blur=document.getElementById("blur");blur.value=st.blur;
blur.addEventListener("input",()=>{st.blur=Number(blur.value);save();render()});
const mark=document.getElementById("mark");mark.checked=st.mark;
mark.addEventListener("change",()=>{st.mark=mark.checked;save();render()});
const doFlip=()=>{if(st.view!=="flip"){st.view="flip";save()}st.flipped=!st.flipped;render()};
document.getElementById("flip").addEventListener("click",doFlip);
document.addEventListener("keydown",ev=>{if((ev.key==="f"||ev.key==="F")&&!ev.metaKey&&!ev.ctrlKey&&!/INPUT|TEXTAREA/.test(ev.target.tagName)){ev.preventDefault();doFlip()}});
render();
}
</script>
</body>
</html>
"""

if __name__ == "__main__":
    main()
