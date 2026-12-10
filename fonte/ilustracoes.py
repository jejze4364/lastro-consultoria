"""Ilustrações em SVG da Lastro (desenhos próprios)."""

V, B, M, N = "#1E3A34", "#A8895C", "#F5F1EA", "#D9D6D0"

# Ilustração do topo: o pedestal da marca sustentando um painel de caixa com linha de tendência.
HERO = f"""<svg class="hero-art" viewBox="0 0 520 460" role="img" aria-label="Ilustração: painel de indicadores financeiros apoiado sobre o pedestal da marca">
  <defs>
    <linearGradient id="lh-area" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{B}" stop-opacity=".28"/><stop offset="1" stop-color="{B}" stop-opacity="0"/></linearGradient>
    <linearGradient id="lh-sombra" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{V}" stop-opacity=".18"/><stop offset="1" stop-color="{V}" stop-opacity="0"/></linearGradient>
  </defs>
  <rect x="200" y="330" width="120" height="22" rx="3" fill="{V}"/>
  <rect x="150" y="360" width="220" height="22" rx="3" fill="{V}"/>
  <rect x="90" y="390" width="340" height="26" rx="3" fill="{B}"/>
  <ellipse cx="260" cy="424" rx="190" ry="9" fill="url(#lh-sombra)"/>
  <g transform="translate(70 40)">
    <rect width="380" height="270" rx="6" fill="#ffffff" stroke="{N}"/>
    <rect width="380" height="44" rx="6" fill="{V}"/>
    <rect y="38" width="380" height="6" fill="{V}"/>
    <circle cx="24" cy="22" r="5" fill="{B}"/><rect x="40" y="18" width="110" height="8" rx="4" fill="{M}" fill-opacity=".5"/>
    <g stroke="{N}" stroke-width="1"><path d="M30 110 H350"/><path d="M30 160 H350"/><path d="M30 210 H350"/></g>
    <path d="M30 220 L80 200 L130 206 L180 170 L230 176 L280 132 L350 96 V240 H30 Z" fill="url(#lh-area)"/>
    <path d="M30 220 L80 200 L130 206 L180 170 L230 176 L280 132 L350 96" fill="none" stroke="{V}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
    <g fill="#ffffff" stroke="{V}" stroke-width="3"><circle cx="180" cy="170" r="6"/><circle cx="280" cy="132" r="6"/><circle cx="350" cy="96" r="7" fill="{B}" stroke="{B}"/></g>
    <g fill="{V}" fill-opacity=".14"><rect x="44" y="232" width="18" height="18"/><rect x="94" y="226" width="18" height="24"/><rect x="144" y="236" width="18" height="14"/></g>
    <rect x="236" y="60" width="114" height="26" rx="13" fill="{M}"/>
    <text x="293" y="78" text-anchor="middle" font-family="Inter, Arial, sans-serif" font-size="13" fill="{V}">Caixa 13 semanas</text>
  </g>
</svg>"""

_I = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{}</svg>'
ICONES = {
    "diagnostico-financeiro": _I.format('<circle cx="10.5" cy="10.5" r="6"/><path d="m15 15 5 5"/><path d="M7.5 12.5v-2M10.5 12.5v-4M13.5 12.5v-3"/>'),
    "reestruturacao-de-dividas": _I.format('<path d="M4 20h16"/><path d="M6 20V9M10 20v-7M14 20V13M18 20v-4"/><path d="M5 5h14M15 2l4 3-4 3"/>'),
    "diretoria-financeira-compartilhada": _I.format('<path d="M4 15a8 8 0 0 1 16 0"/><path d="m12 15 4-4"/><path d="M3 19h18"/>'),
    "organizacao-patrimonial": _I.format('<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M9 14h6M9 17h6"/>'),
}

MONOGRAMA = f"""<svg class="retrato" viewBox="0 0 400 500" role="img" aria-label="Símbolo da Lastro">
  <rect width="400" height="500" fill="{V}"/>
  <rect x="150" y="170" width="100" height="34" rx="4" fill="{M}" fill-opacity=".9"/>
  <rect x="115" y="218" width="170" height="34" rx="4" fill="{M}" fill-opacity=".9"/>
  <rect x="70" y="266" width="260" height="40" rx="4" fill="{B}"/>
</svg>"""
