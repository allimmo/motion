"""Writes index.html for the SearchPlace logo sting in both formats.

  python3 build_sting.py   (from videos/searchplace-logo-sting)

16:9 -> ./index.html, 9:16 -> ../searchplace-logo-sting-9x16/index.html
The search bar ("Was suchst du?") morphs into the dark glossy logo, then a light wipe turns it
into the flat, light turquoise logo used in the app.
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent

TEMPLATE = r"""<!doctype html>
<html lang="de">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=__W__, height=__H__" />
    <title>SearchPlace.ai — Logo-Animation</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      @font-face {
        font-family: "Inter";
        src: url("assets/fonts/inter-latin-500-normal.woff2") format("woff2");
        font-weight: 500;
      }
      @font-face {
        font-family: "Inter";
        src: url("assets/fonts/inter-latin-700-normal.woff2") format("woff2");
        font-weight: 700;
      }
      @font-face {
        font-family: "Inter";
        src: url("assets/fonts/inter-latin-800-normal.woff2") format("woff2");
        font-weight: 800;
      }
      @font-face {
        font-family: "Josefin Sans";
        src: url("assets/fonts/josefin-sans-latin-700-normal.woff2") format("woff2");
        font-weight: 700;
      }
      * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
      }
      html,
      body {
        width: __W__px;
        height: __H__px;
        overflow: hidden;
        background: #04121a;
      }
      #root {
        position: relative;
        width: 100%;
        height: 100%;
        overflow: hidden;
        background: #04121a;
        font-family: "Inter", sans-serif;
      }
      #bgDark {
        position: absolute;
        inset: 0;
        background: radial-gradient(70% 70% at 50% 50%, #0f3444 0%, #08202b 55%, #04121a 100%);
      }
      #glow {
        position: absolute;
        left: __GLX__px;
        top: __GLY__px;
        width: __GLS__px;
        height: __GLS__px;
        border-radius: 50%;
        background: radial-gradient(circle, rgba(18, 180, 205, 0.3) 0%, rgba(18, 180, 205, 0.08) 40%, rgba(18, 180, 205, 0) 68%);
      }
      #bgLight {
        position: absolute;
        inset: 0;
        background: radial-gradient(70% 70% at 50% 50%, #ffffff 0%, #f1f8fb 55%, #e3f1f6 100%);
      }
      #wave {
        position: absolute;
        left: __WVX__px;
        top: __WVY__px;
        width: 400px;
        height: 400px;
        border-radius: 50%;
        border: 10px solid rgba(1, 152, 178, 0.35);
      }
      #logoCam {
        position: absolute;
        left: __LEFT__px;
        top: __TOP__px;
        width: __CAMW__px;
        height: __CAMH__px;
      }
      .fit {
        position: absolute;
        left: 0;
        top: 0;
        width: 1650px;
        height: 415px;
        transform: scale(__SCALE__);
        transform-origin: 0 0;
      }
      .shell {
        position: absolute;
        inset: 0;
        border-radius: 208px;
        overflow: hidden;
      }
      #shellBg {
        position: absolute;
        inset: 0;
        border-radius: 208px;
        background: linear-gradient(180deg, #2c566b 0%, #1d4255 38%, #143444 72%, #0f2a38 100%);
        box-shadow:
          inset 0 3px 0 rgba(255, 255, 255, 0.22),
          inset 0 -14px 40px rgba(0, 0, 0, 0.4);
      }
      #shellShadow {
        position: absolute;
        inset: 0;
        border-radius: 208px;
        box-shadow: 0 60px 120px rgba(0, 0, 0, 0.6);
      }
      #shellLight {
        position: absolute;
        inset: 38px;
        border-radius: 999px;
        background: #ffffff;
      }
      #gloss {
        position: absolute;
        left: 315px;
        width: 1040px;
        top: 12px;
        height: 5px;
        border-radius: 5px;
        background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.85) 20%, rgba(255, 255, 255, 0.85) 80%, transparent);
      }
      .ring {
        position: absolute;
        inset: 38px;
        border: 16px solid #12b4cd;
        border-radius: 999px;
      }
      #ph {
        position: absolute;
        left: 128px;
        top: 157px;
        height: 100px;
        display: flex;
        align-items: center;
      }
      #phText {
        display: block;
        overflow: hidden;
        white-space: nowrap;
        font-size: 72px;
        font-weight: 500;
        line-height: 100px;
        letter-spacing: -0.01em;
        color: #e3f3f8;
      }
      #caret {
        display: block;
        width: 7px;
        height: 84px;
        margin-left: 6px;
        border-radius: 4px;
        background: #6fe3f3;
      }
      #band {
        position: absolute;
        left: 695px;
        top: 132px;
        width: 550px;
        height: 133px;
        background: linear-gradient(180deg, #ffffff 0%, #edf5f7 70%, #d9e7eb 100%);
        box-shadow: 0 12px 26px rgba(0, 0, 0, 0.35);
        transform-origin: 0 50%;
      }
      .txt {
        position: absolute;
        display: flex;
        align-items: center;
        justify-content: center;
        line-height: 1;
      }
      .txt span {
        display: block;
      }
      .jo {
        font-family: "Josefin Sans", sans-serif;
        font-weight: 700;
        text-shadow: 0 4px 6px rgba(0, 0, 0, 0.25);
      }
      .in {
        font-family: "Inter", sans-serif;
        font-weight: 700;
      }
      #placeTxt {
        left: 695px;
        top: 132px;
        width: 570px;
        height: 133px;
        padding-top: 20px;
        font-size: 114px;
        letter-spacing: 0.03em;
        color: #12b4cd;
      }
      #placeTxtL {
        left: 745px;
        top: 132px;
        width: 540px;
        height: 151px;
        font-size: 116px;
        letter-spacing: 0.08em;
        color: #0198b2;
      }
      .pill {
        position: absolute;
        top: 85px;
        height: 225px;
        border-radius: 112.5px;
        background: linear-gradient(180deg, #2cc7de 0%, #12b4cd 55%, #0c9db4 100%);
        box-shadow:
          inset 0 5px 8px rgba(255, 255, 255, 0.28),
          inset 0 -8px 14px rgba(0, 0, 0, 0.22),
          0 20px 36px rgba(0, 0, 0, 0.45);
        overflow: hidden;
      }
      .flat {
        position: absolute;
        inset: 0;
        border-radius: 112.5px;
        background: #0198b2;
      }
      #searchPill {
        left: 90px;
        width: 625px;
      }
      #mic {
        right: 120px;
        width: 225px;
      }
      .micsvg {
        position: absolute;
        left: 57px;
        top: 57px;
        width: 110px;
        height: 110px;
      }
      #pulse {
        position: absolute;
        right: 120px;
        top: 85px;
        width: 225px;
        height: 225px;
        border-radius: 50%;
        border: 8px solid rgba(184, 246, 255, 0.8);
      }
      #searchTxt,
      #searchTxtL {
        inset: 0;
        color: #ffffff;
      }
      #searchTxt {
        padding-top: 18px;
        font-size: 112px;
        letter-spacing: 0.06em;
      }
      #searchTxtL {
        font-size: 112px;
        letter-spacing: 0.07em;
        padding-left: 0.07em;
      }
      #aiTxt,
      #aiTxtL {
        inset: 0;
        color: #ffffff;
      }
      #aiTxt {
        gap: 34px;
        padding-top: 12px;
        font-size: 168px;
      }
      #aiTxtL {
        font-size: 150px;
        font-weight: 800;
        letter-spacing: -0.02em;
      }
      #sweep {
        position: absolute;
        top: 0;
        bottom: 0;
        left: 0;
        width: 300px;
        background: linear-gradient(105deg, transparent 0%, rgba(255, 255, 255, 0.26) 50%, transparent 100%);
      }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="6.5" data-width="__W__" data-height="__H__">
      <div id="bgDark"></div>
      <div id="glow" data-layout-allow-overflow></div>
      <div id="bgLight"></div>
      <div id="wave" data-layout-allow-overflow></div>
      <div id="logoCam">
        <div class="fit">
          <div id="shellShadow"></div>
          <div class="shell">
            <div id="shellBg"></div>
            <div id="shellLight"></div>
            <div id="gloss"></div>
            <div class="ring" id="ring"></div>
            <div id="ph"><span id="phText" data-layout-allow-overflow>Was suchst du?</span><span id="caret"></span></div>
            <div id="band"></div>
            <div id="placeTxt" class="txt jo" data-layout-ignore><span>P</span><span>L</span><span>A</span><span>C</span><span>E</span></div>
            <div id="placeTxtL" class="txt in" data-layout-ignore>PLACE</div>
            <div id="searchPill" class="pill" data-layout-allow-overflow>
              <i class="flat" id="flatS"></i>
              <div id="searchTxt" class="txt jo" data-layout-ignore><span>S</span><span>E</span><span>A</span><span>R</span><span>C</span><span>H</span></div>
              <div id="searchTxtL" class="txt in" data-layout-ignore>SEARCH</div>
            </div>
            <div id="pulse"></div>
            <div id="mic" class="pill">
              <i class="flat" id="flatA"></i>
              <svg id="micIcon" class="micsvg" viewBox="0 0 110 110" fill="none">
                <rect x="38" y="8" width="34" height="58" rx="17" fill="#ffffff" />
                <path d="M22 50 a33 33 0 0 0 66 0" stroke="#ffffff" stroke-width="9" stroke-linecap="round" />
                <path d="M55 84 V100" stroke="#ffffff" stroke-width="9" stroke-linecap="round" />
              </svg>
              <div id="aiTxt" class="txt jo" data-layout-ignore><span>A</span><span>I</span></div>
              <div id="aiTxtL" class="txt in" data-layout-ignore>AI</div>
            </div>
            <div id="sweep" data-layout-allow-overflow></div>
          </div>
        </div>
      </div>
      <audio id="sting" src="assets/music/logo-sting.wav" data-start="0" data-duration="6.5" data-track-index="2" data-volume="1"></audio>
    </div>

    <script>
      (function () {
        gsap.set(["#bgLight"], { clipPath: "circle(0px at 50% 50%)" });
        gsap.set(["#searchPill", "#gloss", "#searchTxt span", "#aiTxt span", "#placeTxt span", "#pulse", "#logoCam", "#wave"], { opacity: 0 });
        gsap.set(["#shellLight", "#flatS", "#flatA", "#placeTxtL", "#searchTxtL", "#aiTxtL"], { opacity: 0 });
        gsap.set("#band", { scaleX: 0 });
        gsap.set("#sweep", { x: -420 });
        gsap.set("#phText", { maxWidth: 0 });

        const tl = gsap.timeline({ paused: true });
        const soft = "power3.out";

        // 1 — the search bar, "Was suchst du?"
        tl.fromTo("#logoCam", { opacity: 0, scale: 0.92, y: 20 }, { opacity: 1, scale: 1, y: 0, duration: 0.7, ease: soft }, 0.1);
        tl.fromTo("#glow", { opacity: 0.5, scale: 0.9 }, { opacity: 1, scale: 1, duration: 1.2, ease: "sine.out" }, 0.1);
        tl.to("#phText", { maxWidth: 640, duration: 0.7, ease: "power1.inOut" }, 0.5);
        [1.25, 1.45].forEach((t, k) => tl.to("#caret", { opacity: k ? 1 : 0, duration: 0.02 }, t));
        tl.to("#mic", { scale: 0.9, duration: 0.12, ease: "power2.in" }, 1.3);
        tl.to("#mic", { scale: 1, duration: 0.35, ease: soft }, 1.42);
        tl.fromTo("#pulse", { scale: 1, opacity: 0.8 }, { scale: 1.45, opacity: 0, duration: 0.6, ease: soft, immediateRender: false }, 1.35);

        // 2 — it becomes the dark logo
        const M = 1.65;
        tl.to("#ph", { opacity: 0, x: -30, duration: 0.3, ease: "power2.in" }, M);
        tl.to("#micIcon", { scale: 0.5, opacity: 0, duration: 0.3, ease: "power2.in" }, M + 0.05);
        tl.to("#mic", { width: 310, duration: 0.6, ease: "power3.inOut" }, M + 0.15);
        tl.fromTo("#searchPill", { x: -760, opacity: 0 }, { x: 0, opacity: 1, duration: 0.8, ease: "expo.out" }, M + 0.2);
        tl.fromTo("#band", { scaleX: 0 }, { scaleX: 1, duration: 0.7, ease: "expo.out" }, M + 0.45);
        tl.fromTo("#searchTxt span", { y: 60, opacity: 0 }, { y: 0, opacity: 1, duration: 0.5, ease: soft, stagger: 0.04 }, M + 0.4);
        tl.fromTo("#aiTxt span", { y: 80, opacity: 0 }, { y: 0, opacity: 1, duration: 0.5, ease: soft, stagger: 0.07 }, M + 0.5);
        tl.fromTo("#placeTxt span", { y: 60, opacity: 0 }, { y: 0, opacity: 1, duration: 0.5, ease: soft, stagger: 0.04 }, M + 0.6);
        tl.fromTo("#gloss", { opacity: 0, scaleX: 0.3 }, { opacity: 1, scaleX: 1, duration: 0.7, ease: soft }, M + 0.75);
        tl.to("#sweep", { x: 1800, duration: 0.9, ease: "power2.inOut" }, M + 0.85);
        tl.to("#glow", { scale: 1.15, duration: 0.4, ease: "power2.out", yoyo: true, repeat: 1 }, M + 0.7);

        // 3 — a wave of light turns it into the light turquoise logo
        const L = 3.75;
        tl.to("#bgLight", { clipPath: "circle(__REVEAL__px at 50% 50%)", duration: 0.9, ease: "power2.inOut" }, L);
        tl.fromTo("#wave", { opacity: 0.9, scale: 0.6 }, { opacity: 0, scale: __WAVES__, duration: 1.0, ease: "power2.out", immediateRender: false }, L + 0.05);
        tl.to("#logoCam", { scale: 1.035, duration: 0.3, ease: "power2.out", yoyo: true, repeat: 1 }, L);
        tl.to(["#shellBg", "#gloss", "#band"], { opacity: 0, duration: 0.5, ease: "power1.inOut" }, L + 0.1);
        tl.to("#shellShadow", { boxShadow: "0 40px 90px rgba(13, 80, 110, 0.16)", duration: 0.7, ease: "power1.inOut" }, L + 0.1);
        tl.to("#shellLight", { opacity: 1, duration: 0.5, ease: "power1.inOut" }, L + 0.1);
        tl.to("#ring", { borderColor: "#0198b2", duration: 0.5 }, L + 0.1);
        tl.to(["#flatS", "#flatA"], { opacity: 1, duration: 0.5 }, L + 0.1);
        tl.to([".pill"], { boxShadow: "inset 0 0px 0px rgba(255, 255, 255, 0), inset 0 0px 0px rgba(0, 0, 0, 0), 0 0px 0px rgba(0, 0, 0, 0)", duration: 0.5 }, L + 0.1);
        tl.to("#mic", { width: 225, duration: 0.6, ease: "power3.inOut" }, L + 0.2);
        tl.to(["#searchTxt", "#aiTxt", "#placeTxt"], { opacity: 0, duration: 0.3 }, L + 0.3);
        tl.to(["#searchTxtL", "#aiTxtL", "#placeTxtL"], { opacity: 1, duration: 0.35 }, L + 0.38);
        tl.fromTo("#placeTxtL", { x: -20 }, { x: 0, duration: 0.6, ease: soft, immediateRender: false }, L + 0.38);

        window.__timelines["main"] = tl;
      })();
    </script>
  </body>
</html>
"""


def build(out, W, H, camw):
    scale = camw / 1650
    camh = round(415 * scale, 2)
    left = (W - camw) / 2
    top = round((H - camh) / 2, 2)
    gls = int(camw * 1.4)
    rep = {
        "__W__": str(W),
        "__H__": str(H),
        "__CAMW__": str(camw),
        "__CAMH__": str(camh),
        "__SCALE__": f"{scale:.6f}",
        "__LEFT__": str(left),
        "__TOP__": str(top),
        "__GLS__": str(gls),
        "__GLX__": str((W - gls) / 2),
        "__GLY__": str((H - gls) / 2),
        "__WVX__": str((W - 400) / 2),
        "__WVY__": str((H - 400) / 2),
        "__REVEAL__": str(int((W**2 + H**2) ** 0.5 / 2 + 40)),
        "__WAVES__": f"{max(W, H) / 400 * 1.2:.2f}",
    }
    html = TEMPLATE
    for k, v in rep.items():
        html = html.replace(k, v)
    Path(out).write_text(html)
    print("wrote", out)


build(HERE / "index.html", 1920, 1080, 1400)
build(HERE.parent / "searchplace-logo-sting-9x16" / "index.html", 1080, 1920, 940)
