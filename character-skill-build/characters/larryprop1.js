// Larry prop preview: sunglasses (temporary preview variant).
export default {
  id: 'larryprop1',
  base: 'larry',
  define: (base) => ({
    ...base,
    name: 'Larry',
    heldItemR: (p, c) => `
      <g transform="translate(0 8) rotate(100)">
        <path d="M -16 -4 h 13 l -1 8 q -1 4 -6 4 q -5 0 -6 -4 Z" fill="#14181f"/>
        <path d="M 3 -4 h 13 l -1 8 q -1 4 -6 4 q -5 0 -6 -4 Z" fill="#14181f"/>
        <path d="M -3 -3 Q 0 -5 3 -3" stroke="#14181f" stroke-width="2.4" fill="none"/>
      </g>`,
    restPose: { ...base.restPose, handR: 'fist' },
    faceExtras: (p, c) => `
      <g id="${p}-sunglasses">
        <defs><linearGradient id="${p}-lens" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stop-color="#3a4a5f"/><stop offset="1" stop-color="#10141c"/>
        </linearGradient></defs>
        <path d="M -40 -7 L -48 -11 M 40 -7 L 48 -11" stroke="#14181f" stroke-width="3" stroke-linecap="round"/>
        <path d="M -40 -9 Q -20 -13 -4 -9 L -6 6 Q -7 13 -16 13 Q -34 13 -38 3 Q -41 -3 -40 -9 Z" fill="url(#${p}-lens)"/>
        <path d="M 40 -9 Q 20 -13 4 -9 L 6 6 Q 7 13 16 13 Q 34 13 38 3 Q 41 -3 40 -9 Z" fill="url(#${p}-lens)"/>
        <path d="M -4 -8 Q 0 -10 4 -8" stroke="#14181f" stroke-width="3" fill="none" stroke-linecap="round"/>
        <path d="M -34 -6 l 10 12 M 8 -6 l 10 12" stroke="#ffffff" stroke-width="2.6" stroke-linecap="round" opacity=".6"/>
        <path d="M -40 -9 Q -20 -13 -4 -9 M 4 -9 Q 20 -13 40 -9" stroke="#f2b33d" stroke-width="1.8" fill="none" stroke-linecap="round"/>
      </g>`,
  }),
};
