// Larry prop preview: cartoon blaster gun in right hand (temporary preview variant).
export default {
  id: 'larryprop4',
  base: 'larry',
  define: (base) => ({
    ...base,
    name: 'Larry',
    heldItemR: (p, c) => `
      <g transform="translate(0 10) rotate(96) scale(1.2)">
        <path d="M -6 -4 h 34 v 9 h -22 l -3 12 h -9 l 2 -12 h -4 Z" fill="#4a90d9" stroke="#2f6db3" stroke-width="1.6" stroke-linejoin="round"/>
        <rect x="24" y="-2.4" width="9" height="5.6" rx="2" fill="#f2b33d"/>
        <circle cx="4" cy="0.5" r="2.4" fill="#f2b33d"/>
      </g>`,
    restPose: { ...base.restPose, handR: 'fist', upperArmR: 18, forearmR: -92 },
  }),
};
