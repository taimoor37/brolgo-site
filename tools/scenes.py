"""Illustrated scene pictures for Insights articles (flat style, Brolgo colours).

Usage: python3 tools/scenes.py /tmp/node_modules img [scene ...]
Add a new scene as a function returning SVG markup (720 x 480) and list it in SCENES.
Reuse person(), plant(), table(), paper() and the icons so every article looks the same.
"""
import sys, base64, io
K, R, BG, SAND, LINE, TAN, W, GREY = '#141414', '#DB001B', '#FBFAF6', '#EFE9DB', '#DDD8CC', '#CDBFA3', '#FFFFFF', '#4A4844'
SKIN = {'a': '#E8B48F', 'b': '#8D5A3B', 'c': '#C98A5E', 'd': '#F2C9A8'}


def person(x, y, s=1, skin='a', shirt=R, pants=K, hair='short', hc=K, la=((-40, -135), (-36, -92)), ra=((40, -135), (36, -92)), look=0, mood='smile', legs=True, front=''):
    """Standing figure, feet at (x, y). la and ra are (elbow, hand) points for each arm."""
    sk = SKIN[skin]
    arm = lambda sx, a: (f'<path d="M{sx} -160Q{a[0][0]} {a[0][1]} {a[1][0]} {a[1][1]}" stroke="{shirt}" stroke-width="19" fill="none" stroke-linecap="round"/>'
                         f'<circle cx="{a[1][0]}" cy="{a[1][1]}" r="9.500" fill="{sk}"/>')
    o = f'<g transform="translate({x} {y}) scale({s})">'
    if legs:
        o += f'<ellipse cx="0" cy="2" rx="46" ry="7" fill="{K}" opacity=".10"/>'
        o += f'<path d="M-13 -92V-8M13 -92V-8" stroke="{pants}" stroke-width="23" fill="none"/>'
        o += f'<path d="M-29 0q0 -13 13 -13h14v13zM2 0v-13h14q13 0 13 13z" fill="{GREY if pants == K else K}"/>'
    back = {'long': f'<path d="M-29 -224q0 -34 29 -34t29 34v50h-58z" fill="{hc}"/>', 'bun': f'<circle cx="0" cy="-258" r="13" fill="{hc}"/>'}
    o += back.get(hair, '')
    o += f'<path d="M-8 -200h16v24h-16z" fill="{sk}"/><path d="M-8 -190q8 9 16 2v6h-16z" fill="{K}" opacity=".13"/>'
    o += f'<path d="M-33 -152q0 -24 22 -26q11 10 22 0q22 2 22 26l-5 66h-56z" fill="{shirt}"/>'
    o += f'<path d="M-24 -222q0 -26 24 -26t24 26v7q0 23 -24 23t-24 -23z" fill="{sk}"/>'
    if hair == 'beard':
        o += f'<path d="M-24 -216q5 8 12 4q12 -5 24 0q7 4 12 -4q1 29 -24 29t-24 -29z" fill="{hc}"/>'
    if hair in ('short', 'beard'):
        o += f'<path d="M-26 -219q-4 -35 26 -36q31 1 26 36q-5 -2 -6 -13q-18 4 -30 -5q-9 5 -10 13q-1 5 -6 5z" fill="{hc}"/>'
    else:
        o += f'<path d="M-26 -216q-4 -38 26 -38q30 0 26 38q-6 -4 -9 -17q-19 2 -27 -8q-5 13 -11 14q-2 8 -5 11z" fill="{hc}"/>'
    o += f'<circle cx="{-8 + look}" cy="-217" r="2.700" fill="{K}"/><circle cx="{8 + look}" cy="-217" r="2.700" fill="{K}"/>'
    m = {'smile': 'M-6 -206q6 6 12 0', 'worry': 'M-5 -203q5 -5 10 0', 'flat': 'M-5 -204h10'}[mood]
    o += f'<path transform="translate({look} 0)" d="{m}" stroke="{W if hair == "beard" else K}" stroke-width="2.400" fill="none" stroke-linecap="round"/>'
    return o + front + arm(-25, la) + arm(25, ra) + '</g>'


def plant(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -40q-34 -22 -30 -66q30 14 30 66zM0 -40q34 -18 36 -56q-34 8 -36 56zM0 -38q-6 -50 4 -88q18 40 -4 88z" fill="{K}"/><path d="M-22 -44h44l-6 44h-32z" fill="{R}"/></g>'


def table(x, y, w, h=96):
    return f'<path d="M{x+26} {y}v{h}M{x+w-26} {y}v{h}" stroke="{K}" stroke-width="9"/><rect x="{x}" y="{y-7}" width="{w}" height="14" rx="7" fill="{K}"/>'


def paper(x, y, w, h, rot=0, lines=4, extra=''):
    l = ''.join(f'<path d="M{12} {20+i*15}H{w-12-(18 if i%2 else 0)}" stroke="{TAN}" stroke-width="5" stroke-linecap="round"/>' for i in range(lines))
    return f'<g transform="translate({x} {y}) rotate({rot})"><rect width="{w}" height="{h}" rx="5" fill="{W}" stroke="{LINE}" stroke-width="2"/>{l}{extra}</g>'


def ic(d, x, y, s=1, c=R, w=3):
    return f'<path transform="translate({x} {y}) scale({s})" d="{d}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'


TICK, CROSS = 'M-11 1L-3 9L12 -8', 'M-9 -9L9 9M9 -9L-9 9'
CARD = 'M-15 -10H15V10H-15ZM-15 -4H15M-9 4H-3'
MAIL = 'M-15 -10H15V10H-15ZM-15 -9L0 3L15 -9'
CHART = 'M-14 12H14M-9 12V2M0 12V-10M9 12V-4'
CHAT = 'M-14 -10H14V6H-2L-9 13V6H-14Z'
BACK = 'M-10 -3A11 11 0 1 1 -8 8M-11 -12V-3H-2'
BILL = 'M-10 -14H10V14L5 10L0 14L-5 10L-10 14ZM-4 -6H4M-4 1H4'
CALC = 'M-11 -14H11V14H-11ZM-6 -8H6M-5 0H-4M4 0H5M-5 7H-4M4 7H5'
txt = lambda x, y, t, s=24, c=K, a='middle', wt=700: f'<text x="{x}" y="{y}" font-size="{s}" font-weight="{wt}" fill="{c}" text-anchor="{a}">{t}</text>'
floor = lambda y=420: f'<rect y="{y}" width="720" height="{480-y}" fill="{SAND}"/>'
window = lambda x, y: f'<rect x="{x}" y="{y}" width="112" height="126" rx="8" fill="{SAND}" stroke="{LINE}" stroke-width="5"/><path d="M{x+56} {y}v126M{x} {y+63}h112" stroke="{LINE}" stroke-width="5"/>'


def bill():
    o = floor() + window(60, 60)
    o += f'<circle cx="360" cy="112" r="52" fill="{W}" stroke="{K}" stroke-width="8"/><path d="M360 80V112L384 126" stroke="{R}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    o += plant(650, 420, 1.15)
    o += person(170, 432, 1.12, 'c', TAN, K, 'long', '#3A241A', la=((-46, -130), (-40, -90)), ra=((48, -148), (78, -118)), look=5, mood='worry')
    o += person(550, 432, 1.12, 'd', K, GREY, 'short', '#6B3F22', la=((-48, -148), (-78, -118)), ra=((46, -130), (40, -90)), look=-5, mood='worry')
    o += table(236, 322, 250, 98)
    # the long bill runs over the table and along the floor
    o += f'<path d="M318 226q42 -16 84 0V316H318z" fill="{W}" stroke="{LINE}" stroke-width="2"/><path d="M318 313h84v96q0 22 26 22h148q14 0 14 12v10q0 12 -14 12H392q-74 0 -74 -60z" fill="{W}" stroke="{LINE}" stroke-width="2"/>'
    o += txt(360, 262, 'Bill', 27, R) + ''.join(f'<path d="M334 {y}h{w}M378 {y}h10" stroke="{TAN}" stroke-width="5" stroke-linecap="round"/>' for y, w in [(282, 30), (299, 22), (342, 30), (361, 20), (380, 32), (399, 24)])
    o += ''.join(f'<path d="M{x} 440v12" stroke="{TAN}" stroke-width="5" stroke-linecap="round"/>' for x in range(436, 570, 22))
    return o


def steps():
    o = floor(430)
    for x, y, f in [(60, 350, K), (230, 280, K)]:
        o += f'<rect x="{x}" y="{y}" width="170" height="{430-y}" fill="{f}"/>'
    o += f'<rect x="60" y="350" width="170" height="10" fill="{R}"/><rect x="230" y="280" width="170" height="10" fill="{R}"/>'
    for x, y in [(400, 210), (570, 140)]:
        o += f'<path d="M{x} 430V{y}H{x+(170 if x<500 else 160)}" fill="none" stroke="{TAN}" stroke-width="5" stroke-dasharray="4 13" stroke-linecap="round"/>'
    o += txt(145, 405, '1', 36, W) + txt(315, 365, '2', 36, W) + txt(485, 325, '3', 36, TAN) + txt(650, 290, '4', 36, TAN)
    o += f'<path d="M96 350V262" stroke="{K}" stroke-width="6" stroke-linecap="round"/><path d="M99 264h52l-12 17l12 17H99z" fill="{R}"/>' + ic(TICK, 121, 281, .85, W, 4)
    o += person(305, 280, .84, 'b', R, GREY, 'bun', K, la=((-48, -128), (-30, -100)), ra=((62, -168), (60, -222)), look=6)
    o += f'<path d="M505 196q0 -34 -27 -34" stroke="none" fill="none"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="{R}"/>' for x, y in [(404, 168), (426, 152), (450, 143), (475, 143)]) + ic('M-9 -10L2 0L-9 10', 498, 147, 1, R, 5)
    o += f'<circle cx="120" cy="110" r="38" fill="{SAND}"/>'
    return o


def iceberg():
    o = f'<rect y="178" width="720" height="302" fill="{SAND}"/>'
    o += f'<path d="M392 178L424 108L462 78L498 112L536 178z" fill="{W}" stroke="{LINE}" stroke-width="3"/>'
    o += f'<path d="M314 178H622L664 262L640 392L516 458L370 420L288 290z" fill="{K}"/><path d="M314 178H622L664 262L566 232L470 258L376 228L288 290z" fill="#2A2927"/>'
    o += f'<path d="M0 178H720" stroke="{TAN}" stroke-width="5"/>'
    o += ''.join(f'<path d="M{x} {y}q10 -8 20 0t20 0" stroke="{TAN}" stroke-width="4" fill="none" stroke-linecap="round"/>' for x, y in [(60, 250), (190, 320), (90, 400), (680, 430), (238, 224)])
    o += ic(CARD, 464, 144, 1.35, R, 2.8)
    for d, x, y, t in [(BACK, 394, 296, 'Refunds'), (BILL, 560, 296, 'Receipts'), (CROSS, 452, 378, 'Failed cards'), (CALC, 588, 378, 'Xero')]:
        o += ic(d, x, y - 14, 1.05, R, 3.2) + txt(x, y + 24, t, 22, W, wt=600)
    o += f'<g>{person(150, 226, .62, "a", R, K, "short", "#6B3F22", la=((-44, -140), (-30, -106)), ra=((50, -158), (86, -176)), look=7, legs=False)}<path d="M64 162H240q-10 42 -44 42H104q-32 0 -40 -42z" fill="{K}"/><path d="M60 162H244" stroke="{R}" stroke-width="8" stroke-linecap="round"/></g>'
    return o


def dataout():
    o = floor(400) + f'<circle cx="214" cy="200" r="150" fill="{SAND}"/>'
    o += person(84, 432, 1.02, 'c', R, K, 'bun', '#3A241A', la=((-44, -130), (-38, -92)), ra=((48, -150), (84, -168)), look=6)
    o += f'<rect x="166" y="92" width="168" height="340" rx="26" fill="{K}"/><rect x="178" y="108" width="144" height="306" rx="14" fill="{W}"/><rect x="224" y="98" width="52" height="5" rx="2" fill="{GREY}"/>'
    o += f'<circle cx="250" cy="168" r="26" fill="{SAND}"/><circle cx="250" cy="161" r="9" fill="{TAN}"/><path d="M232 186q0 -15 18 -15t18 15q-18 12 -36 0z" fill="{TAN}"/>'
    o += ''.join(f'<rect x="196" y="{y}" width="108" height="26" rx="7" fill="{SAND}"/><path d="M208 {y+13}h{w}" stroke="{TAN}" stroke-width="6" stroke-linecap="round"/>' for y, w in [(214, 60), (250, 76), (286, 48)]) + f'<rect x="196" y="330" width="108" height="34" rx="17" fill="{R}"/>' + txt(250, 354, 'Join', 22, W)
    o += f'<circle cx="168" cy="262" r="10" fill="{SKIN["c"]}"/>'
    for i, (y, d, x) in enumerate([(98, CARD, 560), (196, MAIL, 610), (294, CHART, 610), (392, CHAT, 560)]):
        o += f'<path d="M346 {190+i*36}Q440 {y+(-14 if i<2 else 14)} {x-58} {y}" stroke="{R}" stroke-width="4" fill="none" stroke-dasharray="1 12" stroke-linecap="round"/>'
        o += f'<path d="M{x-42} {y-22}L{x} {y-52}L{x+42} {y-22}z" fill="{R}"/><rect x="{x-36}" y="{y-24}" width="72" height="62" fill="{W}" stroke="{LINE}" stroke-width="2"/>' + ic(d, x, y + 8, 1.1, K, 3)
    for x, y, r in [(424, 146, -14), (482, 208, 4), (430, 292, 10)]:
        o += f'<g transform="translate({x} {y}) rotate({r})"><rect x="-21" y="-14" width="42" height="28" rx="4" fill="{W}" stroke="{K}" stroke-width="3"/><path d="M-20 -12L0 4L20 -12" stroke="{K}" stroke-width="3" fill="none"/></g>'
    return o


def machine():
    o = floor(400)
    o += person(64, 432, .98, 'b', GREY, K, 'beard', K, look=4)
    o += person(166, 438, 1.02, 'd', R, K, 'long', '#6B3F22', la=((-44, -130), (-38, -92)), ra=((46, -150), (80, -146)), look=6, mood='flat')
    o += paper(232, 262, 44, 54, 8, 3)
    o += f'<path d="M372 118V82" stroke="{K}" stroke-width="7"/><circle cx="372" cy="74" r="13" fill="{R}"/>'
    o += f'<rect x="284" y="118" width="176" height="300" rx="22" fill="{K}"/><rect x="306" y="142" width="132" height="92" rx="12" fill="{BG}"/><circle cx="346" cy="182" r="10" fill="{K}"/><circle cx="398" cy="182" r="10" fill="{K}"/><path d="M350 212h44" stroke="{K}" stroke-width="6" stroke-linecap="round"/>'
    o += f'<rect x="276" y="268" width="66" height="12" rx="6" fill="{R}"/><path d="M330 340a42 42 0 0 1 84 0" stroke="{GREY}" stroke-width="13" fill="none"/><path d="M372 340L394 312" stroke="{R}" stroke-width="7" stroke-linecap="round"/><circle cx="372" cy="340" r="8" fill="{W}"/><path d="M320 382h104" stroke="{GREY}" stroke-width="7" stroke-linecap="round" stroke-dasharray="1 17"/>'
    for x, c, d, t in [(500, W, TICK, 'Yes'), (610, R, CROSS, 'No')]:
        o += f'<rect x="{x}" y="196" width="88" height="222" rx="6" fill="{c}" stroke="{K}" stroke-width="6"/><circle cx="{x+72}" cy="318" r="6" fill="{K}"/>' + ic(d, x + 44, 256, 1.7, R if c == W else W, 4) + txt(x + 44, 174, t, 28)
    return o


def cupboard():
    o = floor(400) + f'<rect x="60" y="40" width="250" height="112" rx="6" fill="{W}" stroke="{K}" stroke-width="8"/>' + txt(185, 84, 'Our policy', 22, GREY, wt=600) + txt(185, 122, 'We delete it all', 26, R)
    o += person(222, 432, .93, 'a', K, GREY, 'short', '#6B3F22', la=((-52, -170), (-60, -222)), ra=((48, -140), (34, -100)), look=-4)
    o += plant(82, 428, 1)
    o += f'<rect x="404" y="112" width="226" height="310" rx="8" fill="{R}"/><rect x="420" y="128" width="194" height="278" fill="#A30014"/>'
    for y in (214, 306): o += f'<rect x="420" y="{y}" width="194" height="9" fill="{R}"/>'
    cols = [W, TAN, K, W, SAND, TAN, W, K]
    for r, y in enumerate((214, 306, 406)):
        x = 424
        for i in range(8):
            w = [22, 18, 25, 20, 26, 19, 24, 22][(i + r * 3) % 8]; h = [66, 58, 70, 62, 72, 56, 68, 60][(i * 3 + r) % 8]
            o += f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" rx="2" fill="{cols[(i+r*3)%8]}"/>'; x += w + 1
    o += f'<path d="M404 116L352 96V442L404 420z" fill="{K}"/><path d="M630 116L682 96V442L630 420z" fill="{K}"/><circle cx="364" cy="268" r="5" fill="{W}"/><circle cx="670" cy="268" r="5" fill="{W}"/>'
    o += paper(430, 428, 52, 40, -8, 2) + paper(512, 420, 56, 42, 12, 2) + paper(590, 440, 46, 30, -14, 1) + paper(492, 72, 50, 40, -5, 2) + paper(540, 70, 56, 42, 4, 2)
    return o


def locked():
    o = floor(410) + f'<circle cx="250" cy="200" r="140" fill="{SAND}"/>'
    o += f'<rect x="402" y="78" width="196" height="340" rx="8" fill="{K}"/><rect x="418" y="94" width="164" height="324" fill="{R}"/>'
    o += ''.join(f'<rect x="{x}" y="{y}" width="58" height="{h}" rx="5" fill="none" stroke="#A30014" stroke-width="5"/>' for x in (434, 508) for y, h in [(112, 84), (310, 92)])
    o += f'<path d="M418 252H582" stroke="{K}" stroke-width="10"/><path d="M474 244v-22a26 26 0 0 1 52 0v22" stroke="{GREY}" stroke-width="11" fill="none"/><rect x="458" y="240" width="84" height="68" rx="11" fill="{TAN}" stroke="{K}" stroke-width="5"/><circle cx="500" cy="268" r="8" fill="{K}"/><path d="M500 270v18" stroke="{K}" stroke-width="7" stroke-linecap="round"/>'
    o += f'<rect x="378" y="416" width="244" height="14" rx="7" fill="{TAN}"/>' + plant(662, 432, 1.05)
    o += paper(300, 146, 80, 112, 7, 0, txt(40, 36, 'Paid', 26, R) + f'<path d="M14 54h52M14 70h38" stroke="{TAN}" stroke-width="5" stroke-linecap="round"/>')
    o += person(228, 438, 1.28, 'b', TAN, K, 'long', K, la=((-58, -134), (-24, -106)), ra=((56, -126), (72, -150)), look=6, mood='worry')
    return o


def postie():
    o = floor(400)
    o += f'<path d="M440 214L566 112L692 214z" fill="{K}"/><rect x="462" y="212" width="208" height="190" fill="{W}" stroke="{LINE}" stroke-width="3"/><rect x="586" y="292" width="56" height="110" rx="4" fill="{K}"/><circle cx="630" cy="350" r="4" fill="{W}"/><rect x="490" y="250" width="66" height="60" rx="5" fill="{SAND}" stroke="{K}" stroke-width="5"/><path d="M523 250v60M490 280h66" stroke="{K}" stroke-width="4"/>'
    o += f'<path d="M584 402h60l30 78H520z" fill="{W}" opacity=".7"/>'
    o += f'<path d="M382 298V436" stroke="{K}" stroke-width="13"/><path d="M336 300v-40a30 30 0 0 1 30 -30h44a30 30 0 0 1 30 30v40z" fill="{R}"/><rect x="348" y="256" width="46" height="8" rx="4" fill="{K}"/><path d="M440 262h16v-26h-16" fill="{K}"/>'
    let = lambda x, y, r: f'<g transform="translate({x} {y}) rotate({r})"><rect x="-27" y="-18" width="54" height="36" rx="4" fill="{W}" stroke="{K}" stroke-width="3"/><path d="M-26 -16L0 5L26 -16" stroke="{K}" stroke-width="3" fill="none"/></g>'
    o += let(318, 256, -4) + let(296, 446, 14)
    bag = f'<path d="M26 -172L-38 -100" stroke="{K}" stroke-width="7"/>'
    o += person(188, 440, 1.24, 'c', R, GREY, 'short', K, la=((-46, -130), (-40, -90)), ra=((46, -132), (82, -146)), look=7, front=bag)
    o += f'<g transform="translate(188 440) scale(1.24)"><path d="M-27 -228q0 -27 27 -27t27 27z" fill="{R}"/><path d="M-27 -230H42q0 8 -10 8H-27z" fill="{K}"/><rect x="-62" y="-112" width="46" height="44" rx="6" fill="{TAN}" stroke="{K}" stroke-width="4"/><path d="M-62 -98h46" stroke="{K}" stroke-width="4"/></g>'
    o += f'<circle cx="92" cy="92" r="32" fill="{SAND}"/>'
    return o


def selfserve():
    o = floor(400)
    o += ''.join(f'<path d="M{160+i*50} 34h50v44a25 25 0 0 1 -50 0z" fill="{R if i%2 else W}" stroke="{K}" stroke-width="3"/>' for i in range(8)) + f'<rect x="152" y="24" width="416" height="14" rx="7" fill="{K}"/>'
    o += person(486, 424, 1.14, 'd', K, GREY, 'bun', '#6B3F22', la=((-50, -146), (-76, -134)), ra=((46, -130), (40, -90)), look=-6)
    o += f'<path d="M462 250h48l5 80h-58z" fill="{R}"/>'
    o += f'<rect x="300" y="306" width="290" height="124" rx="4" fill="{TAN}"/><rect x="288" y="294" width="314" height="16" rx="8" fill="{K}"/>' + ''.join(f'<path d="M{x} 322v96" stroke="{W}" stroke-width="4" opacity=".45"/>' for x in (358, 416, 474, 532))
    o += f'<path d="M534 294l8 -50h44l8 50z" fill="{K}"/><rect x="546" y="222" width="36" height="22" rx="4" fill="{W}" stroke="{K}" stroke-width="4"/>'
    o += f'<rect x="352" y="262" width="46" height="32" rx="5" fill="{K}"/><rect x="359" y="268" width="32" height="10" rx="2" fill="{W}"/>'
    o += person(206, 440, 1.2, 'd', K, GREY, 'bun', '#6B3F22', la=((-46, -130), (-40, -90)), ra=((52, -134), (92, -160)), look=6)
    o += f'<g transform="translate(332 240) rotate(-12)"><rect x="-24" y="-16" width="48" height="32" rx="5" fill="{R}"/><path d="M-24 -6h48" stroke="{K}" stroke-width="6"/><path d="M-16 8h14" stroke="{W}" stroke-width="4" stroke-linecap="round"/></g>'
    o += f'<path d="M158 340h-44q-2 -30 22 -30t22 30" fill="none" stroke="{K}" stroke-width="5"/><path d="M106 338h60l6 62h-72z" fill="{W}" stroke="{K}" stroke-width="4"/>' + plant(660, 430, 1.1)
    return o


def laptop(x, y, s=1):
    """Open laptop sitting on a surface, base centre at (x, y)."""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-46 -4L-38 -66H38L46 -4z" fill="{K}"/><path d="M-33 -12L-27 -58H27L33 -12z" fill="{W}"/>'
            f'<path d="M-20 -46h26M-20 -36h34M-20 -26h18" stroke="{R}" stroke-width="4" stroke-linecap="round"/><rect x="-60" y="-6" width="120" height="8" rx="4" fill="{GREY}"/></g>')


def crowd():
    o = floor(410) + f'<circle cx="200" cy="170" r="120" fill="{SAND}"/>'
    o += table(150, 322, 220, 96) + laptop(270, 314, 1.1) + plant(60, 428, .9)
    o += person(118, 438, 1.12, 'a', K, GREY, 'short', '#6B3F22', la=((-44, -130), (-38, -92)), ra=((50, -150), (92, -150)), look=6)
    o += f'<rect x="452" y="92" width="210" height="330" rx="6" fill="{K}"/><rect x="468" y="108" width="178" height="314" fill="{W}"/><rect x="440" y="414" width="234" height="12" rx="6" fill="{TAN}"/>'
    o += person(608, 420, .78, 'b', TAN, K, 'bun', K, look=-5)
    o += person(500, 424, .82, 'd', R, K, 'long', '#6B3F22', look=-4)
    o += person(560, 440, .9, 'c', GREY, K, 'beard', K, look=-6)
    return o


def doormat():
    o = floor(400)
    o += f'<rect x="330" y="70" width="330" height="332" fill="{W}" stroke="{LINE}" stroke-width="3"/><path d="M310 74H680" stroke="{K}" stroke-width="12" stroke-linecap="round"/>'
    o += f'<rect x="506" y="150" width="112" height="252" rx="4" fill="{R}"/><rect x="522" y="168" width="80" height="94" rx="4" fill="none" stroke="#A30014" stroke-width="5"/><rect x="522" y="282" width="80" height="94" rx="4" fill="none" stroke="#A30014" stroke-width="5"/><circle cx="600" cy="286" r="6" fill="{K}"/>'
    o += window(360, 170)
    # the mat, with a key poking out from under its front edge
    o += f'<path d="M486 410H638L654 450H470z" fill="{K}"/><path d="M496 420H628" stroke="{GREY}" stroke-width="4" stroke-dasharray="10 8"/>'
    o += f'<g transform="translate(520 456) rotate(-10)"><circle cx="0" cy="0" r="12" fill="none" stroke="{R}" stroke-width="7"/><path d="M12 0H52M40 0v10M50 0v8" stroke="{R}" stroke-width="7" stroke-linecap="round"/></g>'
    o += plant(684, 432, .8)
    o += person(190, 444, 1.16, 'c', R, K, 'long', K, la=((-46, -130), (-40, -90)), ra=((52, -142), (92, -118)), look=7, mood='worry')
    o += f'<circle cx="110" cy="90" r="34" fill="{SAND}"/>'
    return o


def gardener():
    o = floor(410)
    o += f'<rect x="512" y="60" width="182" height="170" rx="8" fill="{W}" stroke="{K}" stroke-width="6"/><rect x="512" y="60" width="182" height="34" rx="6" fill="{R}"/><circle cx="550" cy="60" r="7" fill="{K}"/><circle cx="656" cy="60" r="7" fill="{K}"/>'
    for i in range(12):
        cx, cy = 538 + (i % 4) * 43, 120 + (i // 4) * 38
        o += f'<rect x="{cx-16}" y="{cy-13}" width="32" height="26" rx="4" fill="{SAND}"/>' + (ic(TICK, cx, cy, .8, R, 4) if i < 9 else '')
    # growing plant in a big pot
    o += f'<path d="M430 300q-60 -40 -56 -130q56 28 56 130zM430 300q62 -30 70 -112q-64 16 -70 112zM430 296q-14 -90 8 -170q34 80 -8 170z" fill="{K}"/><path d="M430 260q-34 -20 -40 -60q36 10 40 60z" fill="{TAN}"/>'
    o += f'<path d="M376 300h108l-14 120h-80z" fill="{R}"/><rect x="368" y="292" width="124" height="18" rx="6" fill="#A30014"/>'
    # watering can held by the person
    o += person(146, 440, 1.16, 'b', GREY, K, 'short', K, la=((-44, -130), (-38, -92)), ra=((58, -168), (90, -214)), look=6)
    o += f'<g transform="translate(250 232)"><path d="M-22 -20q22 -40 44 0" stroke="{K}" stroke-width="7" fill="none"/><path d="M28 14L82 -26" stroke="{K}" stroke-width="9" stroke-linecap="round"/><ellipse cx="86" cy="-29" rx="7" ry="12" transform="rotate(-37 86 -29)" fill="{K}"/><path d="M-32 -20H30L36 36H-38z" fill="{TAN}" stroke="{K}" stroke-width="5" stroke-linejoin="round"/></g>'
    o += f'<circle cx="250" cy="192" r="11" fill="{SKIN["b"]}"/>'
    o += ''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="{TAN}"/>' for x, y in [(346, 214), (354, 232), (342, 246), (360, 258), (348, 272)])
    o += plant(50, 430, .8)
    return o

def crossroads():
    o = f'<rect y="250" width="720" height="230" fill="{SAND}"/><circle cx="610" cy="96" r="40" fill="{SAND}"/>'
    o += f'<path d="M360 490Q360 330 90 262M360 490Q360 330 630 262" stroke="{W}" stroke-width="64" fill="none"/>'
    o += f'<path d="M360 470Q360 340 120 272M360 470Q360 340 600 272" stroke="{TAN}" stroke-width="4" fill="none" stroke-dasharray="14 14"/>'
    o += f'<path d="M362 420V138" stroke="{K}" stroke-width="11" stroke-linecap="round"/><ellipse cx="362" cy="422" rx="26" ry="6" fill="{K}" opacity=".12"/>'
    o += f'<path d="M352 150H214L188 176L214 202H352z" fill="{R}"/>' + txt(276, 186, 'Web', 27, W)
    o += f'<path d="M372 216H566L592 242L566 268H372z" fill="{K}"/>' + txt(474, 251, 'App Store', 24, W)
    o += person(104, 446, 1.04, 'b', TAN, K, 'short', K, la=((-44, -130), (-38, -92)), ra=((48, -140), (66, -164)), look=6, mood='flat')
    o += f'<rect x="164" y="242" width="22" height="36" rx="4" fill="{K}"/><rect x="167" y="246" width="16" height="26" rx="2" fill="{W}"/>'
    o += plant(668, 444, .95)
    return o


def updates():
    o = floor(410) + f'<circle cx="190" cy="190" r="130" fill="{SAND}"/>'
    o += person(110, 440, 1.08, 'd', R, K, 'long', '#6B3F22', la=((-44, -130), (-38, -92)), ra=((52, -170), (62, -222)), look=6)
    o += f'<path d="M186 178Q204 112 262 96" stroke="{TAN}" stroke-width="4" fill="none" stroke-dasharray="3 11" stroke-linecap="round"/>'
    o += f'<g transform="translate(290 86) rotate(-18)"><path d="M-30 9L30 -9L-12 -2z" fill="{R}"/><path d="M-12 -2L-7 14L30 -9z" fill="#A30014"/></g>'
    o += f'<rect x="510" y="150" width="170" height="270" rx="6" fill="{K}"/><rect x="538" y="206" width="114" height="70" rx="5" fill="{SAND}"/>'
    o += ''.join(f'<path d="M{500+i*38} 122h38v22a19 19 0 0 1 -38 0z" fill="{R if i%2==0 else W}" stroke="{K}" stroke-width="3"/>' for i in range(5)) + f'<rect x="494" y="114" width="202" height="12" rx="6" fill="{K}"/>'
    o += f'<circle cx="595" cy="62" r="32" fill="{W}" stroke="{K}" stroke-width="7"/><path d="M595 42V62L610 72" stroke="{R}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    for x, s_, sk, sh, pa, hr, hc, md in [(318, .96, 'c', GREY, K, 'beard', K, 'flat'), (452, 1.04, 'a', K, GREY, 'short', '#3A241A', 'worry')]:
        o += person(x, 440, s_, sk, sh, pa, hr, hc, ra=((46, -128), (56, -104)), look=5, mood=md)
        hx, hy = x + 56 * s_, 440 - 104 * s_
        o += f'<rect x="{hx-10}" y="{hy-36}" width="20" height="34" rx="4" fill="{K}"/><rect x="{hx-7}" y="{hy-32}" width="14" height="24" rx="2" fill="{W}"/>'
    return o


def upstairs():
    o = floor(410) + f'<circle cx="150" cy="150" r="110" fill="{SAND}"/>'
    o += f'<path d="M402 132L520 62L638 132" stroke="{TAN}" stroke-width="5" fill="none" stroke-dasharray="12 10" stroke-linecap="round"/><rect x="410" y="134" width="220" height="114" fill="none" stroke="{TAN}" stroke-width="5" stroke-dasharray="12 10"/>'
    o += f'<rect x="400" y="262" width="240" height="158" fill="{W}" stroke="{LINE}" stroke-width="3"/><rect x="388" y="250" width="264" height="16" rx="4" fill="{K}"/>'
    o += f'<rect x="540" y="326" width="62" height="94" rx="4" fill="{R}"/><circle cx="590" cy="376" r="5" fill="{K}"/><rect x="428" y="296" width="82" height="70" rx="5" fill="{SAND}" stroke="{K}" stroke-width="5"/><path d="M469 296v70M428 331h82" stroke="{K}" stroke-width="4"/>'
    o += f'<path d="M286 422L356 150M330 422L400 150" stroke="{K}" stroke-width="7" stroke-linecap="round"/>' + ''.join(f'<path d="M{286+70*t+3} {422-272*t}H{330+70*t-3}" stroke="{K}" stroke-width="6"/>' for t in (.1, .25, .4, .55, .7, .85))
    o += person(352, 314, .78, 'b', R, K, 'short', K, la=((-36, -128), (-2, -120)), ra=((52, -176), (66, -222)), look=6)
    o += f'<rect x="398" y="118" width="86" height="104" rx="4" fill="{R}"/><rect x="424" y="136" width="34" height="60" rx="6" fill="none" stroke="{W}" stroke-width="4"/><circle cx="441" cy="186" r="3" fill="{W}"/>'
    o += person(150, 440, 1.08, 'c', TAN, K, 'bun', '#3A241A', la=((-44, -130), (-38, -92)), ra=((48, -136), (74, -118)), look=6)
    o += paper(214, 296, 54, 44, -6, 2) + plant(684, 440, .9)
    return o


def locksmith():
    o = floor(410) + f'<circle cx="150" cy="120" r="70" fill="{SAND}"/>'
    o += f'<rect x="370" y="60" width="320" height="352" fill="{W}" stroke="{LINE}" stroke-width="3"/><path d="M350 64H710" stroke="{K}" stroke-width="12" stroke-linecap="round"/>'
    o += f'<rect x="440" y="140" width="130" height="272" rx="4" fill="{R}"/><rect x="456" y="160" width="98" height="96" rx="4" fill="none" stroke="#A30014" stroke-width="5"/><rect x="456" y="276" width="98" height="110" rx="4" fill="none" stroke="#A30014" stroke-width="5"/>'
    o += f'<rect x="452" y="268" width="26" height="44" rx="6" fill="{TAN}" stroke="{K}" stroke-width="4"/><circle cx="465" cy="284" r="5" fill="{K}"/><path d="M465 286v12" stroke="{K}" stroke-width="4" stroke-linecap="round"/>'
    o += window(596, 150) if False else f'<rect x="596" y="150" width="70" height="110" rx="6" fill="{SAND}" stroke="{LINE}" stroke-width="5"/><path d="M631 150v110" stroke="{LINE}" stroke-width="5"/>'
    # old lock and old key on the ground
    o += f'<g transform="translate(560 446)"><rect x="-18" y="-14" width="36" height="28" rx="5" fill="{GREY}"/><path d="M-10 -14v-10a10 10 0 0 1 20 0v10" stroke="{GREY}" stroke-width="6" fill="none"/></g>'
    o += f'<g transform="translate(620 452) rotate(14)"><circle r="8" fill="none" stroke="{GREY}" stroke-width="5"/><path d="M8 0H34M28 0v7" stroke="{GREY}" stroke-width="5" stroke-linecap="round"/></g>'
    o += plant(80, 432, .95)
    o += person(330, 440, 1.12, 'b', K, GREY, 'bun', K, la=((-48, -172), (-58, -224)), ra=((60, -150), (106, -142)), look=7)
    # new key held up high, other hand on the lock
    o += f'<g transform="translate(265 186) rotate(-30)"><circle r="13" fill="none" stroke="{R}" stroke-width="8"/><path d="M13 0H56M44 0v11M54 0v9" stroke="{R}" stroke-width="8" stroke-linecap="round"/></g>'
    o += f'<circle cx="449" cy="281" r="10.6" fill="{SKIN["b"]}"/>'
    return o


def noticeboard():
    o = floor(410) + f'<circle cx="600" cy="110" r="60" fill="{SAND}"/>'
    o += f'<path d="M110 300V432M330 300V432" stroke="{K}" stroke-width="12"/><rect x="80" y="86" width="280" height="220" rx="8" fill="{TAN}" stroke="{K}" stroke-width="8"/>'
    o += paper(104, 112, 70, 86, -4, 4) + paper(180, 200, 66, 84, 5, 4) + paper(110, 214, 50, 62, 3, 3)
    o += f'<rect x="300" y="110" width="44" height="10" rx="3" fill="{K}" opacity=".12"/>'
    o += person(420, 444, 1.1, 'a', TAN, K, 'beard', '#6B3F22', la=((-44, -184), (-70, -236)), ra=((44, -130), (38, -92)), look=-6, mood='worry')
    o += f'<g transform="translate(330 190) rotate(-8)"><rect x="-34" y="-46" width="68" height="88" rx="5" fill="{R}"/><path d="M-22 -26h44M-22 -10h32M-22 6h40M-22 22h26" stroke="{W}" stroke-width="5" stroke-linecap="round"/></g>'
    o += f'<circle cx="343" cy="180" r="10.5" fill="{SKIN["a"]}"/>'
    copy = lambda x, y, r: f'<g transform="translate({x} {y}) rotate({r})"><rect x="-17" y="-22" width="34" height="44" rx="3" fill="{R}"/><path d="M-10 -11h20M-10 -2h14M-10 7h18" stroke="{W}" stroke-width="3" stroke-linecap="round"/></g>'
    o += person(556, 436, .94, 'c', GREY, K, 'long', K, la=((-44, -130), (-38, -92)), ra=((50, -132), (78, -112)), look=8)
    o += copy(562, 322, 8) + f'<circle cx="549" cy="330" r="9" fill="{SKIN["c"]}"/>'
    o += person(660, 440, .98, 'd', K, GREY, 'short', '#3A241A', la=((-44, -130), (-38, -92)), ra=((44, -130), (38, -92)), look=8)
    o += copy(668, 318, -6)
    o += ''.join(f'<path d="M{x} {y}h-26" stroke="{TAN}" stroke-width="5" stroke-linecap="round"/>' for x, y in [(508, 250), (500, 272), (612, 240), (604, 262)])
    return o


def footprints():
    o = floor(380) + f'<circle cx="400" cy="100" r="56" fill="{SAND}"/>'
    o += f'<rect x="36" y="110" width="128" height="272" fill="{K}"/><path d="M164 110L222 128V364L164 382z" fill="{R}"/><circle cx="210" cy="250" r="6" fill="{K}"/><rect x="26" y="100" width="148" height="12" rx="6" fill="{K}"/>'
    o += f'<rect x="548" y="150" width="140" height="232" rx="6" fill="{K}"/><rect x="560" y="164" width="116" height="60" rx="4" fill="{GREY}"/><path d="M548 270H688" stroke="{GREY}" stroke-width="5"/>'
    o += f'<path d="M540 272H684L670 290H526z" fill="#A30014"/><rect x="526" y="290" width="144" height="54" rx="4" fill="{R}"/><rect x="578" y="310" width="40" height="9" rx="4" fill="{K}"/>' + paper(590, 254, 40, 34, -12, 2) + paper(552, 360, 46, 34, 16, 2)
    for i, (x, y, r) in enumerate([(206, 400), (246, 424), (288, 444), (334, 458), (384, 462), (436, 454), (484, 436), (526, 412)][::1] and [(206, 400, 30), (246, 424, 24), (288, 444, 16), (334, 458, 6), (384, 462, -4), (436, 454, -14), (484, 436, -24), (526, 410, -32)]):
        dy = -8 if i % 2 else 8
        o += f'<g transform="translate({x} {y + dy}) rotate({r + 90})"><ellipse rx="11" ry="7" fill="{TAN}"/><ellipse cx="-17" rx="6" ry="6" fill="{TAN}"/></g>'
    o += person(380, 400, .98, 'c', R, K, 'short', K, la=((-44, -130), (-38, -92)), ra=((56, -128), (84, -100)), look=-6)
    o += f'<path d="M462 302L474 326" stroke="{K}" stroke-width="9" stroke-linecap="round"/><circle cx="484" cy="350" r="24" fill="{W}" fill-opacity=".6" stroke="{K}" stroke-width="7"/><circle cx="462" cy="302" r="9.3" fill="{SKIN["c"]}"/>'
    o += plant(704, 392, .7)
    return o


def inspector():
    """Code audit: a house looks tidy from the front, but the cut away wall shows tangled wiring."""
    o = floor(410) + f'<circle cx="170" cy="150" r="110" fill="{SAND}"/>'
    o += f'<path d="M356 206L530 96L704 206z" fill="{K}"/><rect x="378" y="204" width="304" height="206" fill="{W}" stroke="{LINE}" stroke-width="3"/>'
    o += window(398, 238)
    # the cut away part of the wall, with tangled wiring inside
    o += f'<path d="M528 214L548 232L536 262L552 300L534 340L550 372L532 400H672V214z" fill="{K}"/>'
    for d, c in [('M560 236q60 10 30 50t50 30q40 30 -10 54', R), ('M660 230q-80 20 -40 60t-50 40q-20 40 40 50', TAN), ('M572 300q40 -50 70 -20t-20 60q-30 30 30 40', R), ('M590 226q10 40 50 30q30 0 10 40', W)]:
        o += f'<path d="{d}" stroke="{c}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    # torch beam from the inspector's hand
    o += f'<path d="M318 238L548 222L560 396L318 252z" fill="{R}" opacity=".10"/>'
    o += person(206, 440, 1.15, 'b', TAN, K, 'short', K, la=((-44, -130), (-38, -92)), ra=((54, -150), (92, -170)), look=7)
    o += f'<g transform="translate(312 245) rotate(-4)"><rect x="-10" y="-8" width="26" height="16" rx="3" fill="{K}"/><rect x="14" y="-11" width="8" height="22" rx="2" fill="{R}"/></g>'
    o += plant(60, 430, .9)
    return o


def handover():
    """Inheriting an app: the old developer walks out the door, the owner is left holding a box of keys and cables."""
    o = floor(402) + f'<circle cx="250" cy="170" r="130" fill="{SAND}"/>'
    o += f'<rect x="508" y="96" width="140" height="306" fill="{K}"/><rect x="520" y="108" width="116" height="294" fill="#2A2927"/>'
    o += person(586, 404, .9, 'c', TAN, K, 'beard', K, la=((-52, -170), (-66, -222)), ra=((40, -130), (36, -92)), look=8)
    o += f'<path d="M636 108L700 88V420L636 402z" fill="{R}"/><circle cx="648" cy="262" r="5" fill="{W}"/>'
    cable = ''.join(f'<path d="{d}" stroke="{c}" stroke-width="5" fill="none" stroke-linecap="round"/>' for d, c in [('M-30 -150q-30 -40 0 -50t10 30q-10 30 30 10', K), ('M10 -150q20 -50 40 -30t-20 30', K), ('M30 -150q30 -10 40 20', TAN)])
    key = f'<g transform="translate(-6 -176)"><circle r="11" fill="none" stroke="{K}" stroke-width="5"/><path d="M8 8l22 22M22 22l-6 6M28 28l-6 6" stroke="{K}" stroke-width="5" stroke-linecap="round"/></g>'
    box = cable + key + f'<path d="M-58 -152H58L52 -74H-52z" fill="{TAN}" stroke="{K}" stroke-width="4" stroke-linejoin="round"/><path d="M-58 -152L-70 -132H-46zM58 -152L70 -132H46z" fill="{TAN}" stroke="{K}" stroke-width="3"/>'
    box += f'<g transform="rotate(-5 0 -112)"><rect x="-40" y="-130" width="80" height="36" rx="3" fill="{W}"/>' + txt(0, -104, 'Logins?', 19, R) + '</g>'
    o += person(250, 440, 1.18, 'd', R, GREY, 'long', '#6B3F22', la=((-44, -138), (-52, -112)), ra=((44, -138), (52, -112)), look=5, mood='worry', front=box)
    o += plant(70, 430, .9)
    return o


def sorting():
    """Audit findings sorted by urgency: one person drops a page into Now, Soon and Later crates."""
    o = floor(410) + f'<circle cx="190" cy="160" r="120" fill="{SAND}"/>'
    bins = [(330, R, W, 'Now'), (464, TAN, K, 'Soon'), (598, K, W, 'Later')]
    for i, (x, c, tc, t) in enumerate(bins):
        for j in range(3 - i):
            o += paper(x + 18 + j * 26, 268 - j * 4, 40, 52, [-10, 6, -4][j], 2)
    for x, c, tc, t in bins:
        o += f'<path d="M{x-4} 300H{x+114}L{x+106} 420H{x+4}z" fill="{c}"/><path d="M{x-4} 300H{x+114}" stroke="{K}" stroke-width="6" stroke-linecap="round"/>' + txt(x + 55, 374, t, 28, tc)
    o += person(180, 440, 1.16, 'a', R, K, 'bun', '#3A241A', la=((-44, -130), (-38, -92)), ra=((56, -156), (98, -150)), look=7)
    o += paper(286, 236, 44, 56, 14, 2, f'<circle cx="34" cy="10" r="7" fill="{R}"/>')
    o += f'<circle cx="294" cy="268" r="11" fill="{SKIN["a"]}"/>'
    return o


def onepage():
    """App brief: a tower of paper tips over while the owner hands the developer one clear page."""
    o = floor(410) + f'<circle cx="470" cy="150" r="120" fill="{SAND}"/>'
    import random
    rnd = random.Random(7)
    y = 414
    for i in range(30):
        rot = rnd.uniform(-3, 3) + (i - 18) * 0.9 if i > 18 else rnd.uniform(-2.5, 2.5)
        dx = (i - 18) * 4 if i > 18 else rnd.uniform(-4, 4)
        o += f'<g transform="translate({120 + dx} {y}) rotate({rot:.1f})"><rect x="-58" y="-10" width="116" height="10" rx="2" fill="{W}" stroke="{LINE}" stroke-width="2"/></g>'
        y -= 10.5
    o += person(300, 440, 1.1, 'c', R, K, 'short', K, la=((-44, -130), (-38, -92)), ra=((56, -150), (98, -150)), look=6)
    o += person(560, 440, 1.1, 'b', TAN, K, 'bun', K, la=((-56, -150), (-98, -150)), ra=((40, -130), (36, -92)), look=-6)
    o += paper(392, 238, 48, 62, -4, 3, ic(TICK, 34, 50, .7, R, 4))
    o += f'<circle cx="408" cy="275" r="10.5" fill="{SKIN["c"]}"/><circle cx="452" cy="275" r="10.5" fill="{SKIN["b"]}"/>'
    o += plant(670, 432, .85)
    return o


def river():
    """Describe the problem: the owner points to a customer across the river; the developer holds the planks and picks the bridge."""
    o = f'<circle cx="620" cy="90" r="40" fill="{SAND}"/>'
    o += f'<path d="M0 300H300Q330 390 290 480H0z" fill="{SAND}"/><path d="M450 300H720V480H420Q470 390 450 300z" fill="{SAND}"/>'
    o += f'<path d="M300 300H450Q470 390 420 480H290Q330 390 300 300z" fill="{W}"/>'
    o += ''.join(f'<path d="M{x} {y}q12 -8 24 0t24 0" stroke="{TAN}" stroke-width="4" fill="none" stroke-linecap="round"/>' for x, y in [(330, 340), (350, 390), (320, 440), (370, 460)])
    o += person(196, 448, 1.04, 'd', R, K, 'long', '#6B3F22', la=((-44, -130), (-38, -92)), ra=((54, -166), (98, -196)), look=6)
    plank = f'<g transform="rotate(-8 0 -128)"><rect x="-74" y="-140" width="148" height="22" rx="4" fill="{TAN}" stroke="{K}" stroke-width="3"/><path d="M-50 -129h20M10 -129h26" stroke="{K}" stroke-width="2" opacity=".35"/></g>'
    o += person(82, 456, 1.04, 'a', GREY, K, 'beard', '#3A241A', la=((-40, -128), (-52, -124)), ra=((40, -132), (52, -138)), look=4, front=plank)
    o += person(580, 380, .8, 'b', K, GREY, 'short', K, la=((-40, -135), (-36, -92)), ra=((44, -176), (54, -222)), look=-5)
    o += plant(684, 420, .7)
    return o


def modelhouse():
    """A working prototype is the best brief: the owner shows a small model house, the developer takes notes."""
    o = floor(410) + window(210, 64)
    o += table(200, 330, 320, 88)
    o += f'<path d="M318 256L362 220L406 256z" fill="{K}"/><rect x="326" y="254" width="72" height="66" fill="{W}" stroke="{LINE}" stroke-width="3"/><rect x="354" y="282" width="18" height="38" fill="{R}"/><rect x="334" y="266" width="14" height="14" fill="{SAND}"/><rect x="378" y="266" width="14" height="14" fill="{SAND}"/>'
    o += f'<ellipse cx="362" cy="322" rx="54" ry="5" fill="{K}" opacity=".12"/>'
    o += person(128, 440, 1.12, 'b', R, K, 'long', K, la=((-44, -130), (-38, -92)), ra=((56, -156), (100, -166)), look=7)
    pad = f'<g transform="rotate(-6 0 -120)"><rect x="-36" y="-150" width="50" height="62" rx="4" fill="{W}" stroke="{LINE}" stroke-width="2"/><path d="M-28 -136h32M-28 -124h24M-28 -112h30" stroke="{TAN}" stroke-width="4" stroke-linecap="round"/></g>'
    o += person(596, 440, 1.12, 'd', TAN, K, 'short', '#6B3F22', la=((-40, -128), (-30, -112)), ra=((40, -128), (14, -136)), look=-6, front=pad)
    o += plant(684, 432, .85)
    return o


SCENES = {'who-pays-long-software-bill': bill, 'build-software-in-stages': steps, 'hidden-work-in-software-scope': iceberg,
          'where-app-data-goes': dataout, 'automated-decision-yes-or-no': machine, 'privacy-policy-not-matching-app': cupboard,
          'lovable-stripe-paid-but-locked-out': locked, 'stripe-webhook-message-delivery': postie, 'be-your-own-first-customer': selfserve,
          'cursor-app-ready-for-real-customers': crowd, 'secret-key-left-under-the-mat': doormat, 'app-needs-care-after-launch': gardener,
          'leaked-api-key-change-the-locks': locksmith, 'deleted-commit-copies-already-taken': noticeboard, 'check-logs-for-who-used-the-key': footprints,
          'web-app-or-mobile-app-crossroads': crossroads, 'web-update-live-app-store-wait': updates, 'add-mobile-app-later': upstairs,
          'code-audit-looking-behind-the-wall': inspector, 'inheriting-an-app-from-old-developer': handover, 'code-audit-findings-now-soon-later': sorting,
          'one-page-app-brief-not-a-stack': onepage, 'app-brief-describe-the-problem': river, 'prototype-as-app-brief': modelhouse}

if __name__ == '__main__':
    from playwright.sync_api import sync_playwright
    from PIL import Image
    mods, out, only = sys.argv[1], sys.argv[2], sys.argv[3:]
    b64 = lambda w: base64.b64encode(open(f'{mods}/@fontsource/montserrat/files/montserrat-latin-{w}-normal.woff2', 'rb').read()).decode()
    css = ''.join('@font-face{font-family:M;font-weight:%d;src:url(data:font/woff2;base64,%s)}' % (w, b64(w)) for w in (600, 700))
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 720, 'height': 480}, device_scale_factor=2)
        for n, f in SCENES.items():
            if only and n not in only: continue
            pg.set_content(f'<meta charset="utf-8"><style>{css}body{{margin:0}}svg{{display:block;background:{BG};font-family:M}}</style><svg width="720" height="480" viewBox="0 0 720 480">{f()}</svg>')
            pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(150)
            Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'{out}/{n}.webp', quality=88); print(n)
