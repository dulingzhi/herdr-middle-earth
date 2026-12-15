// A random pick among the least-cast characters.
export function pickHero(pool, heroes, random = Math.random) {
  const uses = (hero) => heroes.filter((h) => h === hero).length;
  const fewest = Math.min(...pool.map(uses));
  const choices = pool.filter((hero) => uses(hero) === fewest);
  return choices[Math.floor(random() * choices.length)];
}

export const RARE_CHANCE = 0.1;
export const ARCANE_CHANCE = 0.01;
const ARCANE_HERO = "jaina";

export function drawEdition(hero, random = Math.random) {
  if (hero === ARCANE_HERO && random() < ARCANE_CHANCE) return "arcane";
  return random() < RARE_CHANCE ? "rare" : null;
}
