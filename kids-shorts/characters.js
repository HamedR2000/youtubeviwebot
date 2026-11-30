// Doodle Pals character art (SVG strings). Each character stands with its base at (0,0), about 450-490px tall.
// Used by the channel branding and by scenes. Options: { blink: 0..1, wave: -1..1 (arms move while talking/dancing),
// color (Coco) }. Style (2026-12 redesign, after the owner's reference channel): thick dark outlines, big glossy eyes
// with two highlights and eyebrows, rosy cheeks, thin arms with round hands, little legs with shoes.
(function () {
  const INK = '#3B2B4F';
  const OL = `stroke="${INK}" stroke-width="8" stroke-linejoin="round"`;
  // big cartoon eyes: white, a large dark pupil looking slightly up, two highlights, eyebrows; blink squashes them
  const face = (y, s = 1, blink = 1) => {
    const b = Math.max(0.08, blink);
    const eye = x => `<g transform="translate(${x} 0) scale(1 ${b})">
        <ellipse rx="19" ry="23" fill="#FFFFFF" stroke="${INK}" stroke-width="5"/>
        <ellipse cx="2" cy="-1" rx="13" ry="16" fill="#2E86DE"/><ellipse cx="2" cy="0" rx="8" ry="10" fill="${INK}"/><circle cx="7" cy="-7" r="5" fill="#FFFFFF"/><circle cx="-3" cy="6" r="2.4" fill="#FFFFFF"/></g>`;
    return `<g transform="translate(0 ${y}) scale(${s})">
      ${eye(-22)}${eye(22)}
      <path d="M -36 -32 Q -24 -40 -12 -33 M 12 -33 Q 24 -40 36 -32" fill="none" stroke="${INK}" stroke-width="5" stroke-linecap="round"/>
      <path d="M -12 30 Q 0 44 12 30 Z" fill="#E63946" stroke="${INK}" stroke-width="5" stroke-linejoin="round"/>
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
      ${face(-282, 0.95, o.blink ?? 1)}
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
        ${face(-182, 1.05, o.blink ?? 1)}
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
        ${face(-205, 0.95, o.blink ?? 1)}
        <text x="0" y="-110" text-anchor="middle" font-size="26" font-weight="700" fill="${c}" font-family="Fredoka, sans-serif">COCO</text>
      </g>
    </g>`;
  };

  const C = { penny, ellie, coco };
  if (typeof module !== 'undefined') module.exports = C; else window.CHARACTERS = C;
})();
