# -*- coding: utf-8 -*-
"""Flache, eigene Illustrationen der Orte (SVG). Keine Fotos."""

C = dict(sky="#d7e6e8", sky2="#eef5f5", sea="#2f6f7a", deep="#1d4e5a", sand="#e8d9bb", sand2="#d9c39b",
         grass="#8aa07a", pine="#2f5544", yellow="#f0b429", red="#b8432f", white="#ffffff", ink="#17323a",
         night="#10283a", night2="#1c3f55")

_n = [0]
def _id(p):
    _n[0] += 1
    return f"{p}{_n[0]}"

def wrap(inner, cls="ill", bg=None):
    g = _id("g")
    sky = bg or f'<defs><linearGradient id="{g}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C["sky"]}"/><stop offset="1" stop-color="{C["sky2"]}"/></linearGradient></defs><rect width="400" height="240" fill="url(#{g})"/>'
    return f'<svg class="{cls}" viewBox="0 0 400 240" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg" role="img">{sky}{inner}</svg>'

def sun(x=320, y=70, r=22, col="#f7d27a"):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" opacity=".9"/>'

def birds(x, y):
    return f'<path d="M{x} {y} q6 -6 12 0 q6 -6 12 0 M{x+40} {y-14} q5 -5 10 0 q5 -5 10 0" stroke="{C["ink"]}" stroke-width="2" fill="none" opacity=".55"/>'

def dune():
    return wrap(sun(300, 62) + birds(60, 60) +
        f'<path d="M0 170 Q90 70 210 120 Q290 150 400 110 L400 240 L0 240Z" fill="{C["sand2"]}"/>'
        f'<path d="M0 190 Q120 120 230 165 Q320 195 400 160 L400 240 L0 240Z" fill="{C["sand"]}"/>'
        f'<path d="M30 160 Q90 120 150 128" stroke="#fff" stroke-width="2" fill="none" opacity=".6"/>'
        f'<g fill="{C["ink"]}"><circle cx="196" cy="112" r="3"/><rect x="194" y="115" width="4" height="9" rx="1"/><circle cx="206" cy="116" r="2.5"/><rect x="204.5" y="118" width="3" height="7" rx="1"/></g>'
        f'<path d="M330 175 l4 -18 m3 18 l6 -16 m-2 16 l10 -12 M40 205 l3 -16 m3 16 l7 -14" stroke="{C["grass"]}" stroke-width="2.5"/>')

def grenen():
    return wrap(
        f'<rect y="130" width="400" height="110" fill="{C["sea"]}"/>'
        f'<path d="M0 130 L200 165 L0 240Z" fill="{C["deep"]}" opacity=".55"/>'
        f'<path d="M120 240 Q190 175 205 150 Q215 175 280 240Z" fill="{C["sand"]}"/>'
        f'<path d="M150 200 q10 -6 20 0 q10 6 20 0 M220 200 q10 -6 20 0 q10 6 20 0 M60 170 q10 -6 20 0 M320 165 q10 -6 20 0" stroke="#fff" stroke-width="2" fill="none" opacity=".7"/>'
        f'<g transform="translate(300 62)"><rect x="-7" y="0" width="14" height="70" fill="#fff"/><rect x="-7" y="18" width="14" height="10" fill="{C["red"]}"/><rect x="-7" y="44" width="14" height="10" fill="{C["red"]}"/><rect x="-10" y="-10" width="20" height="10" fill="{C["ink"]}"/><path d="M-10 -10 L0 -22 L10 -10Z" fill="{C["red"]}"/><path d="M10 -5 L60 -22 L60 12Z" fill="#fff6cc" opacity=".55"/></g>'
        f'<text x="40" y="150" font-size="13" fill="#fff" opacity=".85" font-family="sans-serif">Skagerrak</text><text x="290" y="222" font-size="13" fill="#fff" opacity=".85" font-family="sans-serif">Kattegat</text>')

def church():
    return wrap(sun(80, 70, 20, "#f4c56a") +
        f'<path d="M0 185 Q120 150 230 175 Q320 190 400 165 L400 240 L0 240Z" fill="{C["sand"]}"/>'
        f'<g transform="translate(185 70)"><rect x="0" y="40" width="58" height="85" fill="#fff"/>'
        f'<path d="M0 40 L0 24 L8 24 L8 12 L16 12 L16 0 L42 0 L42 12 L50 12 L50 24 L58 24 L58 40Z" fill="#fff"/>'
        f'<path d="M0 40 L0 24 L8 24 L8 12 L16 12 L16 0 L42 0 L42 12 L50 12 L50 24 L58 24 L58 40" stroke="#c9d2d3" stroke-width="1.5" fill="none"/>'
        f'<rect x="24" y="60" width="10" height="18" rx="5" fill="{C["ink"]}" opacity=".7"/><rect x="21" y="18" width="16" height="10" fill="{C["ink"]}" opacity=".15"/></g>'
        f'<g fill="{C["pine"]}"><path d="M40 190 l16 -50 l16 50Z"/><path d="M75 190 l12 -36 l12 36Z"/><path d="M320 180 l14 -44 l14 44Z"/><path d="M350 182 l11 -32 l11 32Z"/></g>'
        f'<path d="M120 200 l3 -14 m3 14 l6 -12 M280 190 l3 -14 m3 14 l6 -12" stroke="{C["grass"]}" stroke-width="2.5"/>')

def palm():
    return wrap(
        f'<rect y="120" width="400" height="60" fill="{C["sea"]}"/>'
        f'<path d="M300 128 q12 -6 24 0 q12 6 24 0" stroke="#fff" stroke-width="2" fill="none" opacity=".6"/>'
        f'<rect y="175" width="400" height="65" fill="{C["sand"]}"/>'
        f'<g stroke="{C["ink"]}" stroke-width="2.5" stroke-dasharray="6 6" fill="none" opacity=".45">'
        f'<path d="M110 200 Q104 150 118 108"/><path d="M118 108 q-30 -6 -48 12 M118 108 q-8 -26 -30 -34 M118 108 q22 -20 46 -14 M118 108 q30 4 40 26"/>'
        f'<path d="M210 205 Q204 160 216 122"/><path d="M216 122 q-28 -4 -44 12 M216 122 q-6 -24 -28 -30 M216 122 q20 -18 42 -12 M216 122 q28 4 36 24"/></g>'
        f'<g transform="translate(300 120)"><rect x="-3" y="0" width="6" height="58" fill="{C["ink"]}"/><rect x="-18" y="0" width="36" height="22" fill="#fff" stroke="{C["ink"]}" stroke-width="2"/><path d="M-22 0 L0 -12 L22 0Z" fill="{C["red"]}"/></g>'
        f'<text x="70" y="228" font-size="12" fill="{C["ink"]}" font-family="sans-serif" opacity=".7">Palmen: nur Mai–Sept.</text>')

def harbor():
    return wrap(
        f'<rect y="160" width="400" height="80" fill="{C["sea"]}"/>'
        f'<g><rect x="30" y="95" width="80" height="65" fill="{C["red"]}"/><path d="M26 97 L70 62 L114 97Z" fill="#8f2f22"/><rect x="62" y="125" width="16" height="35" fill="#fff"/>'
        f'<rect x="125" y="105" width="70" height="55" fill="{C["red"]}"/><path d="M121 107 L160 76 L199 107Z" fill="#8f2f22"/><rect x="152" y="130" width="14" height="30" fill="#fff"/>'
        f'<rect x="210" y="100" width="76" height="60" fill="{C["red"]}"/><path d="M206 102 L248 70 L290 102Z" fill="#8f2f22"/><rect x="240" y="128" width="15" height="32" fill="#fff"/></g>'
        f'<rect y="158" width="300" height="6" fill="{C["ink"]}" opacity=".5"/>'
        f'<g transform="translate(320 168)"><path d="M-30 0 L40 0 L28 18 L-20 18Z" fill="#fff"/><rect x="0" y="-40" width="3" height="40" fill="{C["ink"]}"/><path d="M3 -38 L26 -6 L3 -6Z" fill="{C["yellow"]}"/></g>'
        f'<path d="M20 200 q10 -5 20 0 q10 5 20 0 M150 215 q10 -5 20 0 q10 5 20 0" stroke="#fff" stroke-width="2" fill="none" opacity=".6"/>')

def seaview():
    return wrap(sun(300, 110, 26, "#f6c66e") +
        f'<rect y="120" width="400" height="120" fill="{C["sea"]}"/>'
        f'<rect x="270" y="122" width="60" height="4" fill="#f6c66e" opacity=".6"/><rect x="285" y="132" width="34" height="3" fill="#f6c66e" opacity=".5"/>'
        f'<rect x="0" y="0" width="400" height="240" fill="none" stroke="{C["ink"]}" stroke-width="22"/>'
        f'<rect x="196" y="0" width="10" height="240" fill="{C["ink"]}"/>'
        f'<rect x="20" y="190" width="360" height="30" fill="#fff"/><rect x="20" y="186" width="360" height="6" fill="#e9eeee"/>'
        f'<g fill="none" stroke="{C["ink"]}" stroke-width="2.5"><path d="M90 186 l0 -26 q0 -8 8 -8 l0 0"/></g>'
        f'<path d="M84 160 q8 -10 16 0 l-2 26 l-12 0Z" fill="#fff" stroke="{C["ink"]}" stroke-width="2"/><circle cx="260" cy="178" r="7" fill="{C["yellow"]}"/><rect x="258" y="160" width="4" height="12" fill="#fff"/>')

def fish():
    return wrap(
        f'<circle cx="200" cy="140" r="92" fill="#fff"/><circle cx="200" cy="140" r="76" fill="none" stroke="#d6e1e2" stroke-width="3"/>'
        f'<path d="M135 140 Q190 95 245 140 Q190 185 135 140Z" fill="{C["sea"]}"/><path d="M245 140 L280 115 L272 140 L280 165Z" fill="{C["sea"]}"/>'
        f'<circle cx="158" cy="134" r="5" fill="#fff"/><path d="M175 125 q10 15 0 30 M195 122 q10 18 0 36" stroke="#fff" stroke-width="2" fill="none" opacity=".6"/>'
        f'<path d="M250 70 l10 -14 l10 14 l-10 14Z" fill="{C["yellow"]}"/><circle cx="110" cy="80" r="10" fill="{C["yellow"]}" opacity=".85"/>')

def steak():
    return wrap(
        f'<rect x="60" y="170" width="280" height="14" rx="7" fill="{C["ink"]}"/>'
        f'<g stroke="{C["ink"]}" stroke-width="5"><line x1="90" y1="184" x2="70" y2="230"/><line x1="310" y1="184" x2="330" y2="230"/></g>'
        f'<path d="M110 165 Q120 110 190 112 Q270 112 285 150 Q290 170 250 168 Q170 172 110 165Z" fill="#8c3b2b"/>'
        f'<path d="M140 150 l90 -26 M150 160 l100 -28 M175 162 l90 -25" stroke="#4b1f16" stroke-width="5" opacity=".55"/>'
        f'<path d="M150 100 q-10 -20 6 -40 M200 98 q-12 -24 8 -46 M250 102 q-8 -18 6 -34" stroke="#9fb3b5" stroke-width="3" fill="none" opacity=".8"/>')

def bakery():
    return wrap(
        f'<ellipse cx="200" cy="190" rx="150" ry="22" fill="#fff"/>'
        f'<g transform="translate(140 150)"><circle r="40" fill="#d79a52"/><path d="M0 0 m-28 0 a28 28 0 1 0 28 -28 a20 20 0 1 1 -20 20 a12 12 0 1 0 12 -12" stroke="#8a5a2b" stroke-width="5" fill="none"/></g>'
        f'<path d="M210 175 Q240 120 300 130 Q330 140 310 175Z" fill="#c88a45"/><path d="M240 150 l12 -14 M262 152 l12 -16 M284 156 l10 -14" stroke="#f3d7a8" stroke-width="4"/>'
        f'<g transform="translate(330 70)"><rect x="-22" y="0" width="44" height="40" rx="6" fill="#fff" stroke="{C["ink"]}" stroke-width="3"/><path d="M22 10 q16 0 16 12 q0 12 -16 12" stroke="{C["ink"]}" stroke-width="3" fill="none"/><path d="M-8 -6 q-6 -10 2 -20 M6 -6 q-6 -10 2 -20" stroke="#9fb3b5" stroke-width="2.5" fill="none"/></g>')

def shop():
    return wrap(
        f'<rect x="70" y="80" width="260" height="130" fill="#fff"/>'
        f'<path d="M60 80 L340 80 L330 55 L70 55Z" fill="{C["sea"]}"/>'
        f'<g fill="{C["yellow"]}"><path d="M70 80 h26 l0 14 a13 13 0 0 1 -26 0Z"/><path d="M122 80 h26 l0 14 a13 13 0 0 1 -26 0Z"/><path d="M174 80 h26 l0 14 a13 13 0 0 1 -26 0Z"/><path d="M226 80 h26 l0 14 a13 13 0 0 1 -26 0Z"/><path d="M278 80 h26 l0 14 a13 13 0 0 1 -26 0Z"/></g>'
        f'<rect x="95" y="118" width="80" height="60" fill="{C["sky"]}"/><rect x="215" y="118" width="60" height="92" fill="{C["deep"]}"/>'
        f'<g transform="translate(120 150)"><path d="M-14 0 L14 0 L10 22 L-10 22Z" fill="{C["red"]}"/><circle cx="-6" cy="-4" r="7" fill="#8fbf5a"/><circle cx="6" cy="-6" r="6" fill="{C["yellow"]}"/></g>')

def museum():
    return wrap(
        f'<rect x="60" y="100" width="280" height="110" fill="{C["yellow"]}"/>'
        f'<path d="M50 102 L200 50 L350 102Z" fill="{C["red"]}"/><rect x="50" y="100" width="300" height="6" fill="#fff"/>'
        f'<g fill="#fff"><rect x="88" y="125" width="44" height="36"/><rect x="178" y="125" width="44" height="36"/><rect x="268" y="125" width="44" height="36"/></g>'
        f'<g fill="{C["sea"]}"><rect x="92" y="129" width="36" height="28"/><rect x="182" y="129" width="36" height="28"/><rect x="272" y="129" width="36" height="28"/></g>'
        f'<path d="M92 150 q18 -14 36 0 M182 152 q18 -18 36 -6 M272 147 q18 -10 36 3" stroke="{C["sand"]}" stroke-width="3" fill="none"/>'
        f'<rect x="185" y="172" width="30" height="38" fill="{C["ink"]}"/><rect y="208" width="400" height="32" fill="{C["sand"]}"/>')

def deer():
    return wrap(
        f'<g fill="{C["pine"]}" opacity=".85"><path d="M20 200 l26 -110 l26 110Z"/><path d="M70 200 l20 -80 l20 80Z"/><path d="M300 200 l26 -120 l26 120Z"/><path d="M345 200 l18 -70 l18 70Z"/></g>'
        f'<rect y="198" width="400" height="42" fill="{C["grass"]}"/>'
        f'<g transform="translate(200 150)" fill="#9a6a3e"><ellipse cx="0" cy="0" rx="40" ry="20"/><rect x="-30" y="10" width="6" height="40"/><rect x="-16" y="10" width="6" height="40"/><rect x="14" y="10" width="6" height="40"/><rect x="26" y="10" width="6" height="40"/>'
        f'<path d="M30 -8 L48 -40 L60 -38 L44 -4Z"/><ellipse cx="58" cy="-42" rx="14" ry="9"/><path d="M52 -50 l-8 -22 m4 10 l-10 -4 M60 -50 l6 -24 m-3 12 l10 -6" stroke="#6b4527" stroke-width="3" fill="none"/>'
        f'<g fill="#fff" opacity=".6"><circle cx="-14" cy="-6" r="3"/><circle cx="0" cy="-10" r="3"/><circle cx="12" cy="-4" r="3"/></g></g>')

def pool():
    return wrap(
        f'<rect x="20" y="110" width="360" height="110" rx="6" fill="#5fb3c1"/>'
        f'<g stroke="#fff" stroke-width="3" stroke-dasharray="10 8" opacity=".8"><line x1="20" y1="146" x2="380" y2="146"/><line x1="20" y1="182" x2="380" y2="182"/></g>'
        f'<path d="M300 110 C300 40 360 50 360 20" stroke="{C["yellow"]}" stroke-width="16" fill="none" stroke-linecap="round"/>'
        f'<g fill="{C["ink"]}"><circle cx="120" cy="160" r="7"/><path d="M128 160 q20 -8 34 4" stroke="{C["ink"]}" stroke-width="5" fill="none"/><circle cx="220" cy="198" r="7"/></g>'
        f'<path d="M60 128 q8 -5 16 0 q8 5 16 0 M180 200 q8 -5 16 0" stroke="#fff" stroke-width="2" fill="none"/>')

def bowling():
    pins = "".join(f'<g transform="translate({x} {y})"><path d="M0 -26 q-8 6 -5 16 q-6 10 -4 24 l18 0 q2 -14 -4 -24 q3 -10 -5 -16Z" fill="#fff" stroke="{C["ink"]}" stroke-width="2"/><rect x="-5" y="-12" width="10" height="3" fill="{C["red"]}"/></g>' for x,y in [(250,150),(275,150),(300,150),(262,170),(288,170),(275,190)])
    return wrap(f'<path d="M0 240 L130 90 L270 90 L400 240Z" fill="#d9b98a"/><path d="M180 240 L190 90 M220 240 L210 90" stroke="#c49a63" stroke-width="2"/>' + pins +
        f'<circle cx="120" cy="190" r="30" fill="{C["deep"]}"/><g fill="#fff" opacity=".7"><circle cx="112" cy="180" r="4"/><circle cx="126" cy="178" r="4"/><circle cx="120" cy="192" r="4"/></g>'
        f'<path d="M30 200 l40 -8 M36 214 l30 -4" stroke="{C["ink"]}" stroke-width="3" opacity=".4"/>')

def cinema():
    seats = "".join(f'<rect x="{x}" y="{y}" width="26" height="20" rx="5" fill="{C["red"]}"/>' for y in (175, 205) for x in range(40, 370, 36))
    return wrap(f'<rect x="60" y="30" width="280" height="120" rx="4" fill="#fff"/><path d="M60 30 h280 v120 h-280Z" fill="{C["sky"]}" opacity=".6"/>'
        f'<path d="M150 120 Q200 50 250 120Z" fill="{C["sand"]}"/>' + sun(200, 70, 14, C["yellow"]) + seats,
        bg=f'<rect width="400" height="240" fill="{C["night"]}"/>')

def beach():
    return wrap(sun(90, 80, 18, "#f6d48a") +
        f'<rect y="125" width="400" height="45" fill="{C["sea"]}"/>'
        f'<path d="M30 135 q10 -5 20 0 q10 5 20 0 M240 145 q10 -5 20 0 q10 5 20 0" stroke="#fff" stroke-width="2" fill="none" opacity=".6"/>'
        f'<path d="M0 170 L400 160 L400 240 L0 240Z" fill="{C["sand"]}"/>'
        f'<path d="M230 240 Q300 150 400 150 L400 240Z" fill="{C["sand2"]}"/>'
        f'<g stroke="{C["ink"]}" stroke-width="2.5" opacity=".6"><line x1="250" y1="200" x2="250" y2="178"/><line x1="270" y1="192" x2="270" y2="170"/><line x1="290" y1="186" x2="290" y2="164"/><path d="M250 184 L290 170" /></g>'
        f'<path d="M330 160 l3 -18 m4 18 l6 -16 m-1 16 l10 -12 M360 158 l3 -16 m3 16 l7 -14" stroke="{C["grass"]}" stroke-width="2.5"/>'
        f'<g fill="{C["ink"]}"><circle cx="140" cy="182" r="3"/><rect x="138" y="185" width="4" height="10"/><circle cx="152" cy="186" r="2.4"/><rect x="150.5" y="188" width="3" height="7"/></g>')

def fireworks(big=False):
    bursts = ""
    for (x, y, r, col) in [(100, 70, 34, C["yellow"]), (240, 50, 42, "#e87d6a"), (330, 95, 28, "#8fd3df"), (170, 105, 22, "#ffffff")]:
        rays = "".join(f'<line x1="0" y1="0" x2="{r*__import__("math").cos(a*0.3927):.1f}" y2="{r*__import__("math").sin(a*0.3927):.1f}"/>' for a in range(16))
        bursts += f'<g transform="translate({x} {y})" stroke="{col}" stroke-width="2.5" stroke-linecap="round">{rays}</g>'
    return wrap(bursts +
        f'<rect y="175" width="400" height="30" fill="{C["night2"]}"/><path d="M0 205 L400 196 L400 240 L0 240Z" fill="#c9b893"/>'
        f'<g fill="{C["ink"]}">' + "".join(f'<circle cx="{x}" cy="208" r="4"/><rect x="{x-3}" y="212" width="6" height="14" rx="2"/>' for x in (150, 166, 182, 200, 218, 234)) + '</g>',
        bg=f'<rect width="400" height="240" fill="{C["night"]}"/>' + "".join(f'<circle cx="{(i*73)%400}" cy="{(i*41)%160}" r="1.2" fill="#fff" opacity=".6"/>' for i in range(30)))

def weather():
    return wrap(sun(110, 120, 30, "#f4c56a") +
        f'<g fill="#fff"><ellipse cx="230" cy="100" rx="70" ry="34"/><ellipse cx="180" cy="110" rx="44" ry="26"/><ellipse cx="280" cy="112" rx="44" ry="24"/></g>'
        f'<g stroke="{C["sea"]}" stroke-width="3" stroke-linecap="round" fill="none"><path d="M40 180 h180 q20 0 20 -14 q0 -12 -12 -12"/><path d="M80 202 h220 q18 0 18 12"/><path d="M140 160 h120"/></g>'
        f'<g stroke="{C["deep"]}" stroke-width="3" stroke-linecap="round"><line x1="210" y1="140" x2="204" y2="156"/><line x1="236" y1="140" x2="230" y2="156"/><line x1="262" y1="140" x2="256" y2="156"/></g>')

def forest():
    return wrap(
        f'<g fill="{C["pine"]}" opacity=".9"><path d="M10 200 l28 -120 l28 120Z"/><path d="M330 200 l26 -110 l26 110Z"/></g>'
        f'<rect y="195" width="400" height="45" fill="{C["grass"]}"/><path d="M0 225 Q200 200 400 228" stroke="#5fb3c1" stroke-width="10" fill="none"/>'
        f'<g transform="translate(200 120)"><rect x="-70" y="0" width="140" height="78" fill="#fff"/><path d="M-80 2 L0 -46 L80 2Z" fill="{C["red"]}"/>'
        f'<g fill="{C["yellow"]}" opacity=".9"><rect x="-55" y="20" width="26" height="22"/><rect x="29" y="20" width="26" height="22"/></g><rect x="-10" y="38" width="20" height="40" fill="{C["ink"]}"/></g>')

ILL = dict(dune=dune, grenen=grenen, church=church, palm=palm, harbor=harbor, seaview=seaview, fish=fish, steak=steak,
           bakery=bakery, shop=shop, museum=museum, deer=deer, pool=pool, bowling=bowling, cinema=cinema, beach=beach,
           fireworks=fireworks, weather=weather, forest=forest)
