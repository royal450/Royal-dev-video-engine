// Guide Uncle — fresh design from zero (2026-12-03, replaces rejected v4 sample).
// Mature professor-explorer: natural proportions, shaped white beard, safari hat,
// khaki shirt, full brown vest with pockets, red scarf, backpack straps, olive trousers.
export default {
  id: 'guideuncle',
  base: 'grandpa',
  define: (base, kit) => ({
    ...base,
    ...kit.outfits.shirt,
    name: 'Guide Uncle',
    stoop: 0.15,
    headSize: 1.02,
    torsoWidth: 1.2,
    legThickness: 1.1,
    armThickness: 1.05,
    handSize: 1.05,
    faceShape: { halfWidth: 50, crownHeight: 54, chinLength: 56, widestY: -2, foreheadSquareness: 0.04, jawSquareness: 0.04, foreheadWidth: 1.03, chinWidth: 1.12 },
    brows: { halfLength: 11, thickness: 3.6, arch: 2.4, taper: 0.4, slant: 0 },
    colors: {
      ...base.colors,
      hair: '#f4f1e8', hairHighlight: '#ffffff', brows: '#e3ded2',
      top: '#d9c48f', topShadow: '#bda26a', lineStroke: '#8a6f42', innerShirt: '#fbfbf8',
      trousers: '#7a7a52', shoes: '#5f4028', accent: '#6b4a2a',
    },
    hair: (p, c) => `
      <g id="${p}-hair-front" fill="${c.hair}" stroke="#c9c2b2" stroke-width="0.8">
        <path d="M -49 -26 Q -60 -12 -58 10 Q -56 26 -47 30 Q -44 12 -45 -6 Q -45 -18 -49 -26 Z"/>
        <path d="M 49 -26 Q 60 -12 58 10 Q 56 26 47 30 Q 44 12 45 -6 Q 45 -18 49 -26 Z"/>
      </g>`,
    hat: (p, c) => `
      <g id="${p}-hat">
        <path d="M -33 -40 Q -30 -64 0 -66 Q 30 -64 33 -40 Z" fill="#9a6b3f" stroke="#6e4a28" stroke-width="2"/>
        <path d="M -33 -46 H 33 L 33 -38 H -33 Z" fill="#6e4a28"/>
        <ellipse cx="0" cy="-37" rx="60" ry="10" fill="#b07f4a" stroke="#6e4a28" stroke-width="2"/>
      </g>`,
    faceExtras: (p, c) => `${kit.parts.wrinkles(c)}${kit.parts.roundGlasses(c, { r: 13 })}`,
    beard: (p, c) => `
      <g id="${p}-beard">
        <path d="M -45 2 Q -47 34 -26 48 Q 0 60 26 48 Q 47 34 45 2 Q 34 22 14 30 Q 0 35 -14 30 Q -34 22 -45 2 Z" fill="#f4f1e8" stroke="#c9c2b2" stroke-width="1.2"/>
        ${kit.parts.moustache(c, { color: '#f4f1e8', width: 20 })}
      </g>`,
    accessories: (p, c) => `
      <g id="${p}-accessories">
        <path d="M -13 -64 L 0 -40 L 13 -64 L 7 -68 H -7 Z" fill="#b03a2e" stroke="#7e281e" stroke-width="1.2"/>
        <path d="M -32 -58 H -10 V 34 H -32 Z M 10 -58 H 32 V 34 H 10 Z" fill="#8a5a33"/>
        <path d="M -28 -24 H -14 V -8 H -28 Z M 14 -24 H 28 V -8 H 14 Z M -28 2 H -14 V 18 H -28 Z M 14 2 H 28 V 18 H 14 Z" fill="#7a4e2a" stroke="#5f3d20" stroke-width="1.2"/>
        <path d="M -32 34 H 32 V 42 H -32 Z" fill="#5f4028"/>
        <rect x="-6" y="35" width="12" height="6" fill="#d9b23c"/>
      </g>`,
    shoulderAccessories: (p, c) => `
      <g id="${p}-straps">
        <path d="M -38 -58 L -26 -58 L -24 -20 L -36 -20 Z M 26 -58 L 38 -58 L 36 -20 L 24 -20 Z" fill="#6e4a28"/>
      </g>`,
    restPose: { ...base.restPose, upperArmL: 8, upperArmR: 8, forearmL: -8, forearmR: -8, smile: 0.65, mouthOpen: 0.12 },
  }),
};
