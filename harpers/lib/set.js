// Fester Schauplatz der Serie: Kueche der Harpers (breiter als das Bild, damit die Kamera schwenken kann).
function kitchenSVG() {
  const tiles = []; for (let x = 0; x < 1500; x += 75) for (let y = 1130; y < 1380; y += 75)
    tiles.push(`<rect x="${x + 3}" y="${y + 3}" width="69" height="69" rx="6" fill="${(x / 75 + y / 75) % 2 ? '#e6f3f1' : '#d8ece9'}"/>`);
  const planks = []; for (let y = 1680; y < 2200; y += 70) planks.push(`<rect x="0" y="${y}" width="1500" height="66" fill="${(y / 70) % 2 ? '#b98552' : '#ad7a49'}"/>`);
  return `<svg viewBox="0 0 1500 2200" width="1500" height="2200" xmlns="http://www.w3.org/2000/svg">
  <rect width="1500" height="2200" fill="#f6e2c2"/>
  <rect x="0" y="0" width="1500" height="60" fill="#e9cfa6"/>
  ${tiles.join('')}
  <!-- Fenster -->
  <rect x="560" y="400" width="420" height="520" rx="14" fill="#fff"/>
  <defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fd0ff"/><stop offset="1" stop-color="#d9f3ff"/></linearGradient></defs>
  <rect x="584" y="424" width="372" height="472" fill="url(#sky)"/>
  <circle cx="880" cy="520" r="55" fill="#ffd84a"/>
  <path d="M584 820 Q680 740 780 800 Q860 760 956 810 L956 896 L584 896Z" fill="#8fd48a"/>
  <rect x="764" y="424" width="12" height="472" fill="#fff"/><rect x="584" y="654" width="372" height="12" fill="#fff"/>
  <path d="M540 380 Q600 640 560 940 L500 940 Q520 640 470 380Z" fill="#ff8a7a"/><path d="M1000 380 Q940 640 980 940 L1040 940 Q1020 640 1070 380Z" fill="#ff8a7a"/>
  <rect x="460" y="370" width="620" height="18" rx="9" fill="#8a5a33"/>
  <rect x="560" y="910" width="420" height="22" fill="#e9e2d6"/>
  <!-- Pflanze -->
  <rect x="610" y="850" width="70" height="62" rx="8" fill="#e8662f"/><path d="M645 850 Q600 790 620 760 Q650 800 645 850 Q660 780 700 770 Q690 820 645 850" fill="#2f9e57"/>
  <!-- Oberschraenke -->
  <rect x="60" y="300" width="380" height="460" rx="12" fill="#7fb59b"/><rect x="80" y="320" width="165" height="420" rx="8" fill="#8dc4a9"/><rect x="255" y="320" width="165" height="420" rx="8" fill="#8dc4a9"/>
  <rect x="225" y="640" width="12" height="70" rx="6" fill="#f5f5f5"/><rect x="263" y="640" width="12" height="70" rx="6" fill="#f5f5f5"/>
  <!-- Uhr -->
  <circle cx="1240" cy="420" r="90" fill="#fff" stroke="#3b2a20" stroke-width="12"/><line x1="1240" y1="420" x2="1240" y2="360" stroke="#3b2a20" stroke-width="10" stroke-linecap="round"/><line x1="1240" y1="420" x2="1285" y2="420" stroke="#3b2a20" stroke-width="8" stroke-linecap="round"/>
  <!-- Lampe -->
  <line x1="770" y1="0" x2="770" y2="170" stroke="#3b2a20" stroke-width="6"/><path d="M690 230 Q770 140 850 230Z" fill="#ffcf2e"/><ellipse cx="770" cy="232" rx="80" ry="12" fill="#fff3b0"/>
  <!-- Kuehlschrank -->
  <rect x="1160" y="700" width="300" height="980" rx="24" fill="#f2f4f6" stroke="#c9d1d8" stroke-width="6"/><line x1="1160" y1="1060" x2="1460" y2="1060" stroke="#c9d1d8" stroke-width="6"/>
  <rect x="1190" y="880" width="16" height="140" rx="8" fill="#9aa7b5"/><rect x="1190" y="1100" width="16" height="180" rx="8" fill="#9aa7b5"/>
  <rect x="1300" y="780" width="70" height="90" fill="#ffd23a" transform="rotate(6 1335 825)"/><circle cx="1335" cy="790" r="9" fill="#e83b3b"/>
  <!-- Arbeitsplatte + Unterschraenke -->
  <rect x="0" y="1380" width="1140" height="40" fill="#e9e2d6"/><rect x="0" y="1420" width="1140" height="260" fill="#7fb59b"/>
  ${[0, 285, 570, 855].map(x => `<rect x="${x + 15}" y="1440" width="255" height="220" rx="10" fill="#8dc4a9"/><rect x="${x + 110}" y="1470" width="70" height="12" rx="6" fill="#f5f5f5"/>`).join('')}
  <!-- Herd mit Topf + Wasserkocher -->
  <rect x="250" y="1360" width="300" height="24" rx="6" fill="#3a3a3a"/><rect x="290" y="1250" width="200" height="110" rx="14" fill="#e83b3b"/><rect x="270" y="1240" width="240" height="20" rx="10" fill="#c0392b"/>
  <path d="M880 1380 L880 1270 Q880 1230 930 1230 L990 1230 Q1040 1230 1040 1270 L1040 1380Z" fill="#3d7bff"/><path d="M1040 1270 Q1090 1270 1080 1330" stroke="#3d7bff" stroke-width="16" fill="none"/>
  ${planks.join('')}
  <rect x="0" y="1680" width="1500" height="14" fill="#7a4a25"/>
</svg>`;
}
