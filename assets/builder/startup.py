"""The startup card: the StarScale brand (symbol, blue field, lettering) inside the frame of the profile."""
import json

from .render import COLORS, ROOT, WIDTH, document, frame

PAPER, SKY = "#F3F1EB", "#71B9FF"
SYMBOL = "M348 55 L213 171 C205 178 194 179 183 174 L100 124 L154 208 C160 218 160 229 153 240 L60 384 L194 274 C205 265 216 264 229 271 L318 324 L257 234 C250 225 250 215 256 205 Z"
DEFS = """<defs>
<linearGradient id="field" x1="0" y1="1" x2="1" y2="0"><stop stop-color="#1230C4"/><stop offset=".45" stop-color="#2047FD"/><stop offset="1" stop-color="#1A38DA"/></linearGradient>
<linearGradient id="mark" gradientUnits="userSpaceOnUse" x1="87" y1="351" x2="320" y2="84"><stop stop-color="#142CB3"/><stop offset=".44" stop-color="#2047FD"/><stop offset=".72" stop-color="#3064FF"/><stop offset="1" stop-color="#71B9FF"/></linearGradient>
<filter id="soft" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur stdDeviation="13"/></filter>
<filter id="core" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur stdDeviation="3"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="3" seed="12"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="linear" slope="0" intercept=".34"/></feComponentTransfer></filter>
</defs>"""
STYLE = ".beam{animation:beam 9s ease-in-out infinite alternate}@keyframes beam{from{transform:translate(-14px,9px)}to{transform:translate(14px,-9px)}}@media(prefers-reduced-motion:reduce){*{animation:none!important}}"


def _field() -> str:
    """The blue field of StarScale: a beam of light through a stepped grid, with its grain."""
    shape = "M558 44H708V94H758V194H608V144H558Z"
    grid = "M608 44V194M658 44V194M708 44V194M558 94H758M558 144H758"
    beam, shade = "M538 197 C628 179 668 119 778 29", "M538 107 C598 74 618 36.5 668 14"
    return f"""<clipPath id="field-shape"><path d="{shape}"/></clipPath><g clip-path="url(#field-shape)"><path d="{shape}" fill="url(#field)"/>
    <g class="beam" fill="none"><path d="{beam}" stroke="{SKY}" stroke-width="45" opacity=".6" filter="url(#soft)"/><path d="{beam}" stroke="#A5D6FF" stroke-width="8" opacity=".85" filter="url(#core)"/><path d="{shade}" stroke="#0F2AAE" stroke-width="45" opacity=".7" filter="url(#soft)"/></g>
    <path d="{shape}" filter="url(#grain)" style="mix-blend-mode:soft-light"/><path d="{grid}" stroke="{PAPER}" stroke-opacity=".28" stroke-width=".8" fill="none"/></g>"""


def startup() -> str:
    # The words are outlines (Inter Bold and Instrument Serif Italic, OFL): an image cannot load a font.
    words = json.loads((ROOT / "source" / "startup-lettering.json").read_text(encoding="utf-8"))
    body = frame(230, "STARSCALE://FOUNDER", "🚀 STARTUP") + DEFS + f"""
    <rect x="22" y="44" width="736" height="150" fill="#050A13"/>
    <g transform="translate(40 66) scale(.29) translate(-20 -36)"><path d="{SYMBOL}" fill="url(#mark)"/></g>
    <path transform="translate(174 96)" d="{words['founder']}" fill="{PAPER}"/>
    <path transform="translate(172 144)" d="{words['starscale']}" fill="{SKY}"/>
    <text x="175" y="173" class="sans" font-size="13" fill="#A9B6CC">The workspace for independent Etsy sellers.</text>
    <g transform="translate(583 59) scale(.8) translate(-558 -44)">{_field()}</g>
    <text x="22" y="217" class="micro muted">— ZIBRIAN CADINOT —</text>
    <text x="758" y="217" text-anchor="end" class="micro" fill="{COLORS['cyan']}">OPEN STARSCALE.APP ↗</text>
    """
    return document(WIDTH, 230, body, STYLE)
