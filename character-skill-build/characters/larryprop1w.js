// Larry sunglasses wear variant: glasses start in hand, not on face.
export default {
  id: 'larryprop1w',
  base: 'larryprop1',
  define: (base) => ({
    ...base,
    name: 'Larry',
    nghi: { ...(base.nghi || {}), sun: 0 },
  }),
};
