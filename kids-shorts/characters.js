// Doodle Pals character art (SVG strings). Each character stands with its base at (0,0), about 450-490px tall.
// Used by the channel branding and by scenes. Options: { blink: 0..1, wave: -1..1 (arms move while talking/dancing),
// color (Coco) }. Style (2026-12 redesign, after the owner's reference channel): thick dark outlines, big glossy eyes
// with two highlights and eyebrows, rosy cheeks, thin arms with round hands, little legs with shoes.
(function () {
  const INK = '#3B2B4F';
  const OL = `stroke="${INK}" stroke-width="8" stroke-linejoin="round"`;
  // expressions for the series: brows + mouth per mood (eyes stay big and friendly in every mood)
  const BROWS = {
    happy: 'M -36 -32 Q -24 -40 -12 -33 M 12 -33 Q 24 -40 36 -32',
    joy: 'M -36 -36 Q -24 -46 -12 -38 M 12 -38 Q 24 -46 36 -36',
    sad: 'M -36 -30 Q -24 -32 -12 -42 M 12 -42 Q 24 -32 36 -30',
    surprised: 'M -36 -44 Q -24 -54 -12 -46 M 12 -46 Q 24 -54 36 -44',
    cheeky: 'M -36 -40 Q -24 -36 -12 -32 M 12 -36 Q 24 -46 36 -40',
    worried: 'M -36 -32 Q -24 -34 -12 -42 M 12 -42 Q 24 -34 36 -32',
    angry: 'M -38 -46 Q -24 -40 -10 -32 M 10 -32 Q 24 -40 38 -46',
  };
  const M_ = (d, fill = '#E63946') => `<path d="${d}" fill="${fill}" stroke="${INK}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>`;
  const MOUTHS = {
    happy: M_('M -12 30 Q 0 44 12 30 Z'),
    joy: M_('M -20 26 Q 0 58 20 26 Z') + '<path d="M -10 44 Q 0 52 10 44" fill="#FF8FA3"/>',
    sad: M_('M -12 40 Q 0 28 12 40', 'none'),
    surprised: '<ellipse cx="0" cy="36" rx="10" ry="13" fill="#E63946" stroke="#3B2B4F" stroke-width="5"/>',
    cheeky: M_('M -14 32 Q 4 46 18 26', 'none'),
    worried: M_('M -12 38 Q -6 32 0 38 Q 6 44 12 38', 'none'),
    angry: M_('M -16 40 Q 0 30 16 40', 'none'),
  };
  // big cartoon eyes: white, a large dark pupil looking slightly up, two highlights, eyebrows; blink squashes them
  const face = (y, s = 1, blink = 1, mood = 'happy') => {
    const b = Math.max(0.08, blink);
    const eye = x => `<g transform="translate(${x} 0) scale(1 ${b})">
        <ellipse rx="19" ry="23" fill="#FFFFFF" stroke="${INK}" stroke-width="5"/>
        <ellipse cx="2" cy="-1" rx="13" ry="16" fill="#2E86DE"/><ellipse cx="2" cy="0" rx="8" ry="10" fill="${INK}"/><circle cx="7" cy="-7" r="5" fill="#FFFFFF"/><circle cx="-3" cy="6" r="2.4" fill="#FFFFFF"/></g>`;
    return `<g transform="translate(0 ${y}) scale(${s})">
      ${eye(-22)}${eye(22)}
      <path d="${BROWS[mood] || BROWS.happy}" fill="none" stroke="${INK}" stroke-width="5" stroke-linecap="round"/>
      ${(MOUTHS[mood] || MOUTHS.happy)}
      <ellipse cx="-38" cy="24" rx="10" ry="6.5" fill="#FF8FA3" opacity="0.85"/><ellipse cx="38" cy="24" rx="10" ry="6.5" fill="#FF8FA3" opacity="0.85"/>
    </g>`;
  };
  // an arm from the shoulder: a thin dark limb and a round white hand; wave lifts it
  const arm = (x, y, side, wave = 0) => {
    const a = (side < 0 ? 1 : -1) * (25 + 35 * Math.max(0, wave)) - side * 10 * Math.min(0, wave);
    const len = 95, rad = (90 + a) * Math.PI / 180;
    const ex = x + side * Math.abs(Math.cos(rad)) * len, ey = y + Math.sin(rad) * len * (wave > 0.3 ? -0.6 : 1);
    return `<path d="M ${x} ${y} Q ${(x + ex) / 2 + side * 14} ${(y + ey) / 2 - 10} ${ex} ${ey}" fill="none" stroke="${INK}" stroke-width="10" stroke-linecap="round"/>
      <circle cx="${ex}" cy="${ey}" r="15" fill="#FFFFFF" stroke="${INK}" stroke-width="6"/>`;
  };
  const legs = (top, gap = 30) => [-1, 1].map(sd => `<path d="M ${sd * gap} ${top} V -16" stroke="${INK}" stroke-width="10" stroke-linecap="round"/>
      <path d="M ${sd * gap - 22} -2 Q ${sd * gap - 22} -24 ${sd * gap + 4} -24 Q ${sd * gap + 26} -24 ${sd * gap + 26} -2 Z" fill="#FF6B6B" stroke="${INK}" stroke-width="6" stroke-linejoin="round"/>`).join('');

  // Penny the Pencil — the host (stands on her tip)
  const penny = (o = {}) => {
    const w = o.wave || 0;
    return `
    <g>
      ${arm(-40, -230, -1, w)}${arm(40, -230, 1, -w)}
      <path d="M 0 0 L -38 -100 L 38 -100 Z" fill="#F7D2A6" ${OL}/><path d="M 0 0 L -13 -34 L 13 -34 Z" fill="${INK}"/>
      <rect x="-40" y="-380" width="80" height="284" rx="9" fill="#FFC93C" ${OL}/><rect x="-36" y="-376" width="22" height="276" fill="#FFB020" opacity="0.6"/>
      <rect x="10" y="-370" width="10" height="250" rx="5" fill="#FFFFFF" opacity="0.35"/>
      <rect x="-42" y="-412" width="84" height="36" rx="7" fill="#C9CED6" ${OL}/><rect x="-42" y="-466" width="84" height="60" rx="24" fill="#FF8FA3" ${OL}/>
      ${face(-282, 0.95, o.blink ?? 1, o.mood)}
    </g>`;
  };

  // Ellie the Eraser — playful helper (pink with a blue sleeve)
  const ellie = (o = {}) => {
    const w = o.wave || 0;
    return `
    <g>
      ${legs(-60, 42)}
      ${arm(-96, -150, -1, -w)}${arm(96, -150, 1, w)}
      <g transform="translate(0 -40)">
        <path d="M -60 -232 Q -40 -276 -20 -232" fill="#FF8FB1" ${OL}/>
        <rect x="-95" y="-230" width="190" height="230" rx="46" fill="#FF8FB1" ${OL}/>
        <path d="M -91 -160 Q -91 -226 -40 -226 H 40 Q 91 -226 91 -160 Z" fill="#FFB3C8"/>
        <rect x="-99" y="-120" width="198" height="78" rx="12" fill="#4D96FF" ${OL}/>
        <rect x="-95" y="-116" width="190" height="16" fill="#7AB2FF"/>
        <text x="0" y="-66" text-anchor="middle" font-size="34" font-weight="700" fill="#fff" font-family="Fredoka, sans-serif">ELLIE</text>
        ${face(-182, 1.05, o.blink ?? 1, o.mood)}
      </g>
    </g>`;
  };

  // Coco the Crayon — colour teacher (purple wrapper, pointy tip at the top)
  const coco = (o = {}) => {
    const c = o.color || '#9B5DE5', w = o.wave || 0;
    return `
    <g>
      ${legs(-60, 34)}
      ${arm(-45, -260, -1, w)}${arm(45, -260, 1, -w)}
      <g transform="translate(0 -40)">
        <path d="M -45 -360 L 0 -450 L 45 -360 Z" fill="${c}" ${OL}/>
        <rect x="-45" y="-362" width="90" height="362" rx="16" fill="${c}" ${OL}/>
        <rect x="-41" y="-300" width="82" height="230" fill="#FFF3D6"/>
        <rect x="-41" y="-300" width="82" height="14" fill="${c}" opacity="0.6"/><rect x="-41" y="-84" width="82" height="14" fill="${c}" opacity="0.6"/>
        <path d="M -41 -250 Q 0 -230 41 -250" fill="none" stroke="${c}" stroke-width="6" opacity="0.5"/>
        <rect x="18" y="-350" width="9" height="330" rx="4" fill="#FFFFFF" opacity="0.3"/>
        ${face(-205, 0.95, o.blink ?? 1, o.mood)}
        <text x="0" y="-110" text-anchor="middle" font-size="26" font-weight="700" fill="${c}" font-family="Fredoka, sans-serif">COCO</text>
      </g>
    </g>`;
  };


  // ---- Doodle Town friends (2026-12) ----
  // Rory the Ruler — tall and exact, a little bossy but kind (big/small, long/short)
  const rory = (o = {}) => {
    const w = o.wave || 0;
    const ticks = Array.from({ length: 15 }, (_, i) => `<path d="M -48 ${-430 + i * 26} h ${i % 2 ? 16 : 28}" stroke="${INK}" stroke-width="4" stroke-linecap="round"/>`).join('');
    return `
    <g>
      ${legs(-60, 30)}
      ${arm(-52, -250, -1, w)}${arm(52, -250, 1, -w)}
      <g transform="translate(0 -40)">
        <rect x="-52" y="-440" width="104" height="440" rx="12" fill="#F4A259" ${OL}/>
        <rect x="-48" y="-436" width="22" height="432" fill="#F7B977" opacity="0.8"/>
        ${ticks}
        <rect x="26" y="-430" width="10" height="420" rx="5" fill="#FFFFFF" opacity="0.3"/>
        ${face(-330, 0.95, o.blink ?? 1, o.mood)}
        <text x="6" y="-120" text-anchor="middle" font-size="28" font-weight="700" fill="${INK}" font-family="Fredoka, sans-serif" transform="rotate(-90 6 -120)">RORY</text>
      </g>
    </g>`;
  };

  // Gigi the Glue — calm and kind, she fixes things (friendship, teamwork)
  const gigi = (o = {}) => {
    const w = o.wave || 0;
    return `
    <g>
      ${legs(-60, 44)}
      ${arm(-88, -170, -1, w)}${arm(88, -170, 1, -w)}
      <g transform="translate(0 -40)">
        <path d="M -14 -380 L 0 -420 L 14 -380 Z" fill="#FF9F1C" ${OL}/>
        <rect x="-44" y="-384" width="88" height="62" rx="16" fill="#FF9F1C" ${OL}/>
        <rect x="-36" y="-376" width="16" height="46" rx="6" fill="#FFBF69" opacity="0.9"/>
        <path d="M -90 -280 Q -90 -322 -50 -322 H 50 Q 90 -322 90 -280 V -24 Q 90 0 66 0 H -66 Q -90 0 -90 -24 Z" fill="#F1F7FF" ${OL}/>
        <path d="M -84 -270 Q -84 -314 -50 -314 H -20 V -10 H -60 Q -84 -10 -84 -30 Z" fill="#DCEBFF"/>
        <rect x="-92" y="-130" width="184" height="74" rx="10" fill="#2EC4B6" ${OL}/>
        <text x="0" y="-80" text-anchor="middle" font-size="34" font-weight="700" fill="#fff" font-family="Fredoka, sans-serif">GIGI</text>
        <path d="M 54 -310 q 8 30 0 46 q -8 -16 0 -46" fill="#FFFFFF" opacity="0.7"/>
        ${face(-222, 1.05, o.blink ?? 1, o.mood)}
      </g>
    </g>`;
  };

  // Pip the Paintbrush — bouncy artist, splashes colour everywhere (colours, mixing)
  const pip = (o = {}) => {
    const c = o.color || '#3A86FF', w = o.wave || 0;
    return `
    <g>
      ${legs(-60, 30)}
      ${arm(-50, -230, -1, w)}${arm(50, -230, 1, -w)}
      <g transform="translate(0 -40)">
        <path d="M -44 -400 Q -60 -470 -20 -500 Q -4 -460 0 -520 Q 12 -460 26 -505 Q 64 -470 44 -400 Z" fill="#C68B59" ${OL}/>
        <path d="M -40 -420 Q -50 -470 -18 -488 Q -2 -452 2 -500 Q 14 -452 24 -490 Q 54 -464 40 -420 Q 0 -404 -40 -420 Z" fill="${c}"/>
        <rect x="-48" y="-410" width="96" height="70" rx="10" fill="#C9CED6" ${OL}/>
        <path d="M -44 -380 H 44" stroke="${INK}" stroke-width="4" opacity="0.5"/>
        <rect x="-46" y="-344" width="92" height="344" rx="34" fill="#E63946" ${OL}/>
        <rect x="-38" y="-336" width="18" height="320" rx="9" fill="#FF6B6B" opacity="0.8"/>
        <circle cx="22" cy="-60" r="7" fill="${c}"/><circle cx="-14" cy="-120" r="5" fill="#FFC93C"/>
        ${face(-270, 0.95, o.blink ?? 1, o.mood)}
      </g>
    </g>`;
  };

  // Tiny — the littlest crayon, still learning (the 2-3 year olds see themselves in him)
  const tiny = (o = {}) => {
    const c = o.color || '#FF8C42', w = o.wave || 0;
    return `
    <g>
      ${legs(-46, 24)}
      ${arm(-46, -130, -1, w)}${arm(46, -130, 1, -w)}
      <g transform="translate(0 -30)">
        <path d="M -46 -180 L 0 -240 L 46 -180 Z" fill="${c}" ${OL}/>
        <rect x="-48" y="-184" width="96" height="184" rx="18" fill="${c}" ${OL}/>
        <rect x="-44" y="-64" width="88" height="50" fill="#FFF3D6"/>
        <rect x="-44" y="-64" width="88" height="10" fill="${c}" opacity="0.6"/>
        <text x="0" y="-26" text-anchor="middle" font-size="22" font-weight="700" fill="${c}" font-family="Fredoka, sans-serif">TINY</text>
        <rect x="20" y="-176" width="8" height="150" rx="4" fill="#FFFFFF" opacity="0.3"/>
        ${face(-120, 0.9, o.blink ?? 1, o.mood)}
      </g>
    </g>`;
  };

  // Smudge — a cheeky ink blot (never scary: soft blue, big friendly eyes); messes things up, then says sorry
  const smudge = (o = {}) => {
    const w = o.wave || 0, t = o.t || 0, wob = Math.sin(t * 3) * 6;
    return `
    <g>
      ${arm(-96, -120, -1, w)}${arm(96, -120, 1, -w)}
      <path d="M -100 -10 Q -130 -60 -104 -130 Q -120 -200 -60 -230 Q ${-10 + wob} -270 50 -232 Q 120 -210 108 -140 Q 136 -70 100 -14 Q 70 8 40 -4 Q 0 14 -40 -2 Q -76 10 -100 -10 Z" fill="#4361EE" ${OL}/>
      <path d="M -80 -150 Q -90 -200 -50 -214 Q -20 -224 0 -214 Q -50 -196 -60 -150 Z" fill="#6C8BFF" opacity="0.9"/>
      <path d="M 70 -8 q 8 30 0 40 q -8 -10 0 -40 M -60 -4 q 6 22 0 30 q -6 -8 0 -30" fill="#4361EE" stroke="${INK}" stroke-width="5"/>
      ${face(-120, 1.1, o.blink ?? 1, o.mood || 'cheeky')}
    </g>`;
  };

  // Mama Marker — a warm, patient mum (a big raspberry marker with a bow); she shows Milo the home and the world
  const mama = (o = {}) => {
    const c = o.color || '#E0457B', w = o.wave || 0;
    return `
    <g>
      ${legs(-60, 40)}
      ${arm(-62, -270, -1, w)}${arm(62, -270, 1, -w)}
      <g transform="translate(0 -40)">
        <rect x="-62" y="-400" width="124" height="400" rx="40" fill="#FFF8EE" ${OL}/>
        <rect x="-58" y="-396" width="26" height="388" rx="13" fill="#F2E6D6" opacity="0.8"/>
        <path d="M -70 -360 Q -78 -470 0 -476 Q 78 -470 70 -360 Q 0 -340 -70 -360 Z" fill="${c}" ${OL}/>
        ${[-1, 1].map(sd => `<circle cx="${sd * 70}" cy="-372" r="26" fill="${c}" ${OL}/><circle cx="${sd * 64}" cy="-338" r="20" fill="${c}" ${OL}/>`).join('')}
        <path d="M -20 -470 Q -70 -510 -64 -470 Q -66 -440 -20 -462 Z M 20 -470 Q 70 -510 64 -470 Q 66 -440 20 -462 Z" fill="#FFD23F" stroke="${INK}" stroke-width="6" stroke-linejoin="round"/>
        <circle cx="0" cy="-466" r="12" fill="#FFD23F" stroke="${INK}" stroke-width="6"/>
        <path d="M -40 -420 Q -30 -450 0 -454" fill="none" stroke="#FFFFFF" stroke-width="10" stroke-linecap="round" opacity="0.5"/>
        <rect x="-66" y="-150" width="132" height="70" rx="12" fill="${c}" ${OL}/>
        <text x="0" y="-102" text-anchor="middle" font-size="32" font-weight="700" fill="#fff" font-family="Fredoka, sans-serif">MAMA</text>
        <path d="M -40 -40 Q 0 -20 40 -40" fill="none" stroke="${c}" stroke-width="8" opacity="0.4"/>
        ${face(-265, 1.0, o.blink ?? 1, o.mood)}
        <path d="M -48 -300 Q -40 -316 -28 -306 M 28 -306 Q 40 -316 48 -300" fill="none" stroke="${INK}" stroke-width="4" stroke-linecap="round"/>
      </g>
    </g>`;
  };

  // Milo — Mama's little marker (teal cap): curious, asks "What is this?", learns with the child watching
  const milo = (o = {}) => {
    const c = o.color || '#12A4B8', w = o.wave || 0;
    return `
    <g>
      ${legs(-46, 26)}
      ${arm(-48, -150, -1, w)}${arm(48, -150, 1, -w)}
      <g transform="translate(0 -30)">
        <rect x="-48" y="-200" width="96" height="200" rx="30" fill="#FFF8EE" ${OL}/>
        <path d="M -54 -180 Q -60 -262 0 -266 Q 60 -262 54 -180 Q 0 -166 -54 -180 Z" fill="${c}" ${OL}/>
        <circle cx="0" cy="-270" r="18" fill="#FFD23F" ${OL}/>
        <path d="M -30 -236 Q -22 -256 0 -258" fill="none" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round" opacity="0.5"/>
        <rect x="-52" y="-70" width="104" height="48" rx="10" fill="${c}" ${OL}/>
        <text x="0" y="-36" text-anchor="middle" font-size="24" font-weight="700" fill="#fff" font-family="Fredoka, sans-serif">MILO</text>
        ${face(-125, 0.9, o.blink ?? 1, o.mood)}
      </g>
    </g>`;
  };

  const C = { penny, ellie, coco, rory, gigi, pip, tiny, smudge, mama, milo };
  if (typeof module !== 'undefined') module.exports = C; else window.CHARACTERS = C;
})();
