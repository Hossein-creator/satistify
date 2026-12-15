// Figuren der Serie "The Harpers" als SVG – GANZER KOERPER (flach, Vektor, immer gleich).
// person(name, {mood, L:[x,y], R:[x,y]}) -> SVG-String. Hand-Ziele in SVG-Koordinaten (Breite 400).
// Arme: 2 Glieder mit einfacher IK (setArm). Kopf: Gruppe .hd (drehbar um den Hals, svgOrigin "200 385").
// Mund: .m-closed / .m-open. Augen: .eyes.
const CAST = {
  liam: { skin: "#f1c3a0", shirt: "#18c3b0", coat: true, glasses: true, hair: "liam", hairCol: "#3b2a20", pants: "#139e90", shoes: "#2a2a2a", kind: "adult" },
  zoe:  { skin: "#f6d0b1", shirt: "#ffcf2e", hair: "zoe", hairCol: "#e8662f", freckles: true, pants: "#ff7fae", shoes: "#ffffff", kind: "kid" },
  max:  { skin: "#9a6440", shirt: "#3d7bff", hair: "max", hairCol: "#1b1b1b", cap: "#e83b3b", pants: "#33507f", shoes: "#e83b3b", kind: "teen" },
  dad:  { skin: "#eab896", shirt: "#c0392b", hair: "dad", hairCol: "#7a5230", beard: true, plaid: true, pants: "#3b5b8c", shoes: "#6b3d1c", kind: "adult" },
  mom:  { skin: "#f3c9a8", shirt: "#8e5bd6", hair: "mom", hairCol: "#f0c14b", pants: "#2f3d63", shoes: "#8e5bd6", kind: "adult" },
};
// Koerpermasse je Typ
const BODY = {
  adult: { hip: 760, foot: 1060, H: 1100, l1: 175, l2: 165, sh: 112 },
  teen:  { hip: 700, foot: 960,  H: 1000, l1: 155, l2: 145, sh: 104 },
  kid:   { hip: 650, foot: 850,  H: 890,  l1: 130, l2: 122, sh: 96 },
};
function charH(name) { return BODY[CAST[name].kind].H; }

function hairBack(c) {
  if (c.hair === "zoe") return `<circle cx="70" cy="170" r="62" fill="${c.hairCol}"/><circle cx="330" cy="170" r="62" fill="${c.hairCol}"/>`;
  if (c.hair === "mom") return `<path d="M300 150 Q390 230 350 380 Q330 300 290 260 Z" fill="${c.hairCol}"/>`;
  return "";
}
function hairFront(c) {
  const h = c.hairCol;
  switch (c.hair) {
    case "liam":
      return `<path d="M72 190 Q70 70 200 62 Q330 70 328 190 Q300 120 240 118 Q250 95 225 82 Q200 120 120 125 Q85 140 72 190Z" fill="${h}"/>`;
    case "zoe":
      return `<path d="M68 200 Q60 70 200 60 Q340 70 332 200 Q310 130 260 120 Q230 150 200 120 Q170 150 140 122 Q95 135 68 200Z" fill="${h}"/>
              <circle cx="120" cy="92" r="30" fill="${h}"/><circle cx="200" cy="72" r="34" fill="${h}"/><circle cx="280" cy="92" r="30" fill="${h}"/>`;
    case "max":
      return `<path d="M70 175 Q70 70 200 62 Q330 70 330 175 Q300 120 200 116 Q100 120 70 175Z" fill="${h}"/>
              <path d="M62 150 Q70 40 200 38 Q330 40 338 150 Z" fill="${c.cap}"/><rect x="40" y="138" width="200" height="26" rx="13" fill="${c.cap}" transform="rotate(-6 140 150)"/>
              <circle cx="200" cy="44" r="10" fill="#fff"/>`;
    case "dad":
      return `<path d="M72 180 Q72 64 200 60 Q328 64 328 180 Q300 110 210 108 Q190 130 150 112 Q95 120 72 180Z" fill="${h}"/>`;
    case "mom":
      return `<path d="M66 220 Q60 64 200 58 Q340 64 334 220 Q320 120 250 110 Q200 150 120 130 Q80 160 66 220Z" fill="${h}"/>`;
  }
  return "";
}

function face(c, mood) {
  const brow = { happy: [4, -4], proud: [2, -6], worried: [14, -14], pain: [18, -18], shock: [-26, -26] }[mood] || [0, 0];
  let eyes;
  if (mood === "pain") {
    eyes = `<path d="M128 196 L160 210 L128 224" stroke="#222" stroke-width="9" fill="none" stroke-linecap="round"/>
            <path d="M272 196 L240 210 L272 224" stroke="#222" stroke-width="9" fill="none" stroke-linecap="round"/>`;
  } else {
    const r = mood === "shock" ? 30 : 24, pr = mood === "shock" ? 9 : 13;
    eyes = `<g class="eyes"><ellipse cx="145" cy="210" rx="${r}" ry="${r + 4}" fill="#fff"/><ellipse cx="255" cy="210" rx="${r}" ry="${r + 4}" fill="#fff"/>
            <circle cx="148" cy="214" r="${pr}" fill="#1d1d1d"/><circle cx="252" cy="214" r="${pr}" fill="#1d1d1d"/>
            <circle cx="153" cy="207" r="4" fill="#fff"/><circle cx="257" cy="207" r="4" fill="#fff"/></g>`;
  }
  const brows = `<line x1="118" y1="${168 + brow[0]}" x2="172" y2="${168 + brow[1]}" stroke="#2a1d16" stroke-width="10" stroke-linecap="round"/>
                 <line x1="228" y1="${168 + brow[1]}" x2="282" y2="${168 + brow[0]}" stroke="#2a1d16" stroke-width="10" stroke-linecap="round"/>`;
  const closed = {
    happy: `<path d="M160 272 Q200 306 240 272" stroke="#5a2318" stroke-width="9" fill="none" stroke-linecap="round"/>`,
    proud: `<path d="M150 266 Q200 320 250 266 Z" fill="#5a2318"/><path d="M162 268 L238 268 L232 280 L168 280Z" fill="#fff"/>`,
    worried: `<path d="M168 290 Q200 270 232 290" stroke="#5a2318" stroke-width="9" fill="none" stroke-linecap="round"/>`,
    pain: `<rect x="160" y="270" width="80" height="30" rx="12" fill="#5a2318"/><line x1="162" y1="285" x2="238" y2="285" stroke="#fff" stroke-width="10"/>`,
    shock: `<ellipse cx="200" cy="286" rx="20" ry="26" fill="#5a2318"/>`,
  }[mood] || "";
  const open = `<path d="M158 268 Q200 330 242 268 Z" fill="#5a2318"/><ellipse cx="200" cy="300" rx="22" ry="10" fill="#e86a6a"/>`;
  let extra = "";
  if (c.freckles) extra += [130, 148, 252, 270].map((x, i) => `<circle cx="${x}" cy="${250 + (i % 2) * 8}" r="4" fill="#c97a4a"/>`).join("");
  if (c.glasses) extra += `<g fill="none" stroke="#1f2b3a" stroke-width="7"><circle cx="145" cy="212" r="40"/><circle cx="255" cy="212" r="40"/><line x1="185" y1="210" x2="215" y2="210"/></g>`;
  if (c.beard) extra += `<path d="M78 220 Q90 350 200 360 Q310 350 322 220 Q300 300 250 292 Q200 330 150 292 Q100 300 78 220Z" fill="${c.hairCol}"/>`;
  return `${eyes}${brows}<ellipse cx="200" cy="244" rx="15" ry="11" fill="#e3a07c"/>
          <g class="m-closed">${closed}</g><g class="m-open" style="opacity:0">${open}</g>${extra}
          <ellipse cx="112" cy="258" rx="20" ry="11" fill="#ff8f8f" opacity=".45"/><ellipse cx="288" cy="258" rx="20" ry="11" fill="#ff8f8f" opacity=".45"/>`;
}


// Beine + Rumpf
function torso(c) {
  const B = BODY[c.kind], hip = B.hip, ft = B.foot, w = B.sh;
  const lw = c.kind === "kid" ? 70 : 78;
  let s = `<rect x="${200 - lw - 6}" y="${hip - 30}" width="${lw}" height="${ft - hip + 30}" rx="30" fill="${c.pants}"/>
           <rect x="206" y="${hip - 30}" width="${lw}" height="${ft - hip + 30}" rx="30" fill="${c.pants}"/>
           <ellipse cx="${200 - lw / 2 - 16}" cy="${ft + 8}" rx="${lw / 2 + 16}" ry="28" fill="${c.shoes}" stroke="#0003" stroke-width="4"/>
           <ellipse cx="${200 + lw / 2 + 16}" cy="${ft + 8}" rx="${lw / 2 + 16}" ry="28" fill="${c.shoes}" stroke="#0003" stroke-width="4"/>`;
  const tp = `M${200 - w} ${hip + 10} L${200 - w + 6} 470 Q${200 - w} 400 200 392 Q${200 + w} 400 ${200 + w - 6} 470 L${200 + w} ${hip + 10} Z`;
  s += `<path d="${tp}" fill="${c.shirt}"/>`;
  if (c.plaid) { const id = "pl" + Math.floor(Math.random() * 1e9);
    s += `<clipPath id="${id}"><path d="${tp}"/></clipPath><g clip-path="url(#${id})">` +
      [130, 175, 220, 265].map(x => `<rect x="${x}" y="380" width="10" height="${hip - 360}" fill="#0003"/>`).join("") +
      [470, 550, 630, 710].map(y => `<rect x="60" y="${y}" width="280" height="10" fill="#0003"/>`).join("") + `</g>`; }
  if (c.kind === "kid") s += `<path d="M150 392 Q200 440 250 392" stroke="#e0b21f" stroke-width="10" fill="none"/><rect x="150" y="${hip - 90}" width="100" height="50" rx="16" fill="#e0b21f"/>`;
  if (c.coat) s += `<path d="M${200 - w - 14} 940 L${200 - w - 6} 470 Q${200 - w - 12} 402 160 394 L200 540 L240 394 Q${200 + w + 12} 402 ${200 + w + 6} 470 L${200 + w + 14} 940 L232 940 L224 600 L200 640 L176 600 L168 940Z" fill="#f5f7fa" stroke="#d9dee4" stroke-width="4"/>
     <path d="M150 400 Q125 500 170 560" stroke="#2f3d4f" stroke-width="8" fill="none"/><circle cx="172" cy="566" r="13" fill="#9aa7b5"/>
     <rect x="250" y="520" width="56" height="12" rx="6" fill="#18c3b0"/><rect x="236" y="560" width="70" height="80" rx="8" fill="#e6eaef"/>`;
  return s;
}

// IK: Schulter -> Ziel, Ellbogen nach aussen
function armPts(c, side, target) {
  const B = BODY[c.kind]; const sx = side === "L" ? 200 - B.sh + 18 : 200 + B.sh - 18, sy = 430;
  let [tx, ty] = target || [side === "L" ? sx - 34 : sx + 34, sy + B.l1 + B.l2 - 24];
  let dx = tx - sx, dy = ty - sy, d = Math.hypot(dx, dy) || 1;
  const dmax = B.l1 + B.l2 - 2, dmin = Math.abs(B.l1 - B.l2) + 30;
  if (d > dmax) { tx = sx + dx / d * dmax; ty = sy + dy / d * dmax; d = dmax; }
  if (d < dmin) { tx = sx + dx / d * dmin; ty = sy + dy / d * dmin; d = dmin; }
  const a = Math.atan2(ty - sy, tx - sx), b = Math.acos(Math.min(1, (B.l1 * B.l1 + d * d - B.l2 * B.l2) / (2 * B.l1 * d)));
  // beide Loesungen, die mit dem Ellbogen weiter aussen/unten nehmen
  const e1 = [sx + B.l1 * Math.cos(a + b), sy + B.l1 * Math.sin(a + b)], e2 = [sx + B.l1 * Math.cos(a - b), sy + B.l1 * Math.sin(a - b)];
  const sc = e => (side === "L" ? -e[0] : e[0]) + 0.3 * e[1];
  const [ex, ey] = sc(e1) >= sc(e2) ? e1 : e2;
  return { sx, sy, ex, ey, tx, ty };
}
function armSVG(c, side, target) {
  const p = armPts(c, side, target), sleeve = c.coat ? "#f5f7fa" : c.shirt, w = c.kind === "kid" ? 46 : 54;
  return `<g class="arm arm${side}">
    <line class="up" x1="${p.sx}" y1="${p.sy}" x2="${p.ex}" y2="${p.ey}" stroke="${sleeve}" stroke-width="${w}" stroke-linecap="round"/>
    <line class="lo" x1="${p.ex}" y1="${p.ey}" x2="${p.tx}" y2="${p.ty}" stroke="${sleeve}" stroke-width="${w - 6}" stroke-linecap="round"/>
    <circle class="hand" cx="${p.tx}" cy="${p.ty}" r="${w / 2 + 4}" fill="${c.skin}"/></g>`;
}
function setArm(svg, name, side, target) {
  const c = CAST[name], p = armPts(c, side, target), g = svg.querySelector('.arm' + side);
  const up = g.querySelector('.up'), lo = g.querySelector('.lo'), h = g.querySelector('.hand');
  up.setAttribute('x2', p.ex); up.setAttribute('y2', p.ey);
  lo.setAttribute('x1', p.ex); lo.setAttribute('y1', p.ey); lo.setAttribute('x2', p.tx); lo.setAttribute('y2', p.ty);
  h.setAttribute('cx', p.tx); h.setAttribute('cy', p.ty);
}

function person(name, o = {}) {
  const c = CAST[name], mood = o.mood || "happy", H = BODY[c.kind].H;
  return `<svg viewBox="0 0 400 ${H}" xmlns="http://www.w3.org/2000/svg" class="person ${name}" overflow="visible">
    ${torso(c)}<rect x="168" y="340" width="64" height="70" fill="${c.skin}"/>
    <g class="hd">${hairBack(c)}
    <ellipse cx="200" cy="212" rx="135" ry="150" fill="${c.skin}"/>
    <ellipse cx="66" cy="222" rx="20" ry="30" fill="${c.skin}"/><ellipse cx="334" cy="222" rx="20" ry="30" fill="${c.skin}"/>
    ${hairFront(c)}${face(c, mood)}</g>
    ${armSVG(c, "L", o.L)}${armSVG(c, "R", o.R)}
  </svg>`;
}
