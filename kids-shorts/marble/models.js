// Marble race models: each one is a different board built from one family of shapes.
// layout: list of sections top-to-bottom ('plinko', 'zigzag', 'spinners'); shapes: used row by row.
window.MARBLE_MODELS = [
  { id: 'marble-01-triangles', title: 'Triangle Run', shapes: ['triangle'], layout: ['plinko'] },
  { id: 'marble-02-circles', title: 'Circle Run', shapes: ['circle'], layout: ['plinko'] },
  { id: 'marble-03-squares', title: 'Square Slides', shapes: ['square'], layout: ['zigzag', 'plinko'] },
  { id: 'marble-04-stars', title: 'Star Run', shapes: ['star', 'circle'], layout: ['plinko'] },
  { id: 'marble-05-hexagons', title: 'Hexagon Spinners', shapes: ['hexagon'], layout: ['spinners'] },
  { id: 'marble-06-hearts', title: 'Heart Run', shapes: ['heart'], layout: ['zigzag', 'plinko'] },
  { id: 'marble-07-rainbow', title: 'All the Shapes!', shapes: ['triangle', 'circle', 'square', 'star', 'hexagon', 'heart'], layout: ['plinko'] },
  { id: 'marble-08-diamonds', title: 'Diamond Run', shapes: ['diamond'], layout: ['spinners'] },
];
