type Card = { id: number; symbol: string; matched: boolean };
export function makeDeck(symbols: string[], random: () => number = Math.random): Card[] {
  const cards = symbols.flatMap((symbol, pair) => [{ id: pair * 2, symbol, matched: false }, { id: pair * 2 + 1, symbol, matched: false }]);
  for (let i = cards.length - 1; i > 0; i--) { const j = Math.floor(random() * (i + 1)); [cards[i], cards[j]] = [cards[j], cards[i]]; }
  return cards;
}
