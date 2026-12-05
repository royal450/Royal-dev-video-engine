// Larry prop preview: singing mic in right hand (temporary preview variant).
export default {
  id: 'larryprop3',
  base: 'larry',
  define: (base) => ({
    ...base,
    name: 'Larry',
    heldItemR: (p, c) => `
      <g transform="translate(0 10) rotate(90) translate(0 -15.5) scale(1.2)">
        <rect x="-4.8" y="-4" width="9.6" height="8" rx="4" fill="#33363d"/>
        <rect x="-4.8" y="4" width="9.6" height="18" rx="4" fill="${c.skin}"/>
        <rect x="-4.8" y="20" width="9.6" height="13" rx="1" fill="#33363d"/>
        <circle cx="0" cy="-13" r="11" fill="#565d68"/>
        <path d="M -9 -17 h 18 M -10 -12 h 20 M -9 -7 h 18" stroke="#2c3037" stroke-width="1.7"/>
        <rect x="-5.6" y="-5" width="11.2" height="4.5" rx="2" fill="#c8643c"/>
      </g>`,
    restPose: { ...base.restPose, handR: 'fist', upperArmR: 20, forearmR: -122 },
  }),
};
