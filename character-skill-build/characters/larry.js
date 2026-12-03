// Larry — locked character (2026-12-03), natural hands/feet update sample.
// Based on 'boy': same face, hair and hoodie; bigger hands/feet and a
// sneaker-style front shoe with toe cap, laces and sole.
export default {
  id: 'larry',
  base: 'boy',
  define: (base, kit) => ({
    ...base,
    name: 'Larry',
    handSize: 1.2,
    footSize: 1.05,
    torsoWidth: 1.15,
    legThickness: 1.1,
    armThickness: 1.05,
    shoes: (p, side, c, ankleY) => `
      <g id="${p}-ban${side}">
        <path d="M -12.5 ${ankleY - 7} h 25 v 10 q 0 8 -8 8 h -9 q -8 0 -8 -8 z" fill="${c.shoes}"/>
        <path d="M -12.5 ${ankleY + 4} q 12.5 3 25 0 v 3 q 0 4 -4 4 h -17 q -4 0 -4 -4 z" fill="#58a66a"/>
        <path d="M -8 ${ankleY - 2} h 16 M -8 ${ankleY + 1.5} h 16" stroke="#9aa5b1" stroke-width="1.6" stroke-linecap="round"/>
        <path d="M -12.5 ${ankleY + 8.5} h 25" stroke="#3f8452" stroke-width="1.8"/>
      </g>`,
    restPose: { ...base.restPose, forearmL: -18, forearmR: -18, handL: 'relaxed', handR: 'relaxed' },
  }),
};
