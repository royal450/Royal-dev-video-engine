// Larry prop preview: cricket bat in right hand (temporary preview variant).
export default {
  id: 'larryprop2',
  base: 'larry',
  define: (base) => ({
    ...base,
    name: 'Larry',
    heldItemR: (p, c) => `
      <g transform="translate(0 10) rotate(172) scale(1.25)">
        <rect x="-3" y="-34" width="6" height="30" rx="3" fill="#7a4a2b"/>
        <path d="M -8 -4 h 16 v 44 q 0 6 -6 6 h -4 q -6 0 -6 -6 Z" fill="#e8c98a" stroke="#b9834f" stroke-width="1.6"/>
        <path d="M 0 0 v 42" stroke="#b9834f" stroke-width="1.6"/>
      </g>`,
    restPose: { ...base.restPose, handR: 'fist', upperArmR: 16, forearmR: -108 },
  }),
};
