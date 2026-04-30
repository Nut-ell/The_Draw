import en from "../locales/en.json";
import ja from "../locales/ja.json";

const cardKeys = [
  "fool",
  "the_magician",
  "the_high_priestess",
  "the_empress",
  "the_emperor",
  "the_hierophant",
  "the_lovers",
  "the_chariot",
  "strength",
  "the_hermit",
  "wheel_of_fortune",
  "justice",
  "the_hanged_man",
  "death",
  "temperance",
  "the_devil",
  "the_tower",
  "the_star",
  "the_moon",
  "the_sun",
  "judgment",
  "the_world"
];

const cardImages = [
  "card_00_fool.webp",
  "card_01_magician.webp",
  "card_02_high_priestess.webp",
  "card_03_empress.webp",
  "card_04_emperor.webp",
  "card_05_hierophant.webp",
  "card_06_lovers.webp",
  "card_07_chariot.webp",
  "card_08_strength.webp",
  "card_09_hermit.webp",
  "card_10_wheel_of_fortune.webp",
  "card_11_justice.webp",
  "card_12_hanged_man.webp",
  "card_13_death.webp",
  "card_14_temperance.webp",
  "card_15_devil.webp",
  "card_16_tower.webp",
  "card_17_star.webp",
  "card_18_moon.webp",
  "card_19_sun.webp",
  "card_20_judgment.webp",
  "card_21_world.webp"
];

const cardImageUrls = {
  "card_00_fool.webp": new URL("../assets/cards/card_00_fool.webp", import.meta.url).href,
  "card_01_magician.webp": new URL("../assets/cards/card_01_magician.webp", import.meta.url).href,
  "card_02_high_priestess.webp": new URL("../assets/cards/card_02_high_priestess.webp", import.meta.url).href,
  "card_03_empress.webp": new URL("../assets/cards/card_03_empress.webp", import.meta.url).href,
  "card_04_emperor.webp": new URL("../assets/cards/card_04_emperor.webp", import.meta.url).href,
  "card_05_hierophant.webp": new URL("../assets/cards/card_05_hierophant.webp", import.meta.url).href,
  "card_06_lovers.webp": new URL("../assets/cards/card_06_lovers.webp", import.meta.url).href,
  "card_07_chariot.webp": new URL("../assets/cards/card_07_chariot.webp", import.meta.url).href,
  "card_08_strength.webp": new URL("../assets/cards/card_08_strength.webp", import.meta.url).href,
  "card_09_hermit.webp": new URL("../assets/cards/card_09_hermit.webp", import.meta.url).href,
  "card_10_wheel_of_fortune.webp": new URL("../assets/cards/card_10_wheel_of_fortune.webp", import.meta.url).href,
  "card_11_justice.webp": new URL("../assets/cards/card_11_justice.webp", import.meta.url).href,
  "card_12_hanged_man.webp": new URL("../assets/cards/card_12_hanged_man.webp", import.meta.url).href,
  "card_13_death.webp": new URL("../assets/cards/card_13_death.webp", import.meta.url).href,
  "card_14_temperance.webp": new URL("../assets/cards/card_14_temperance.webp", import.meta.url).href,
  "card_15_devil.webp": new URL("../assets/cards/card_15_devil.webp", import.meta.url).href,
  "card_16_tower.webp": new URL("../assets/cards/card_16_tower.webp", import.meta.url).href,
  "card_17_star.webp": new URL("../assets/cards/card_17_star.webp", import.meta.url).href,
  "card_18_moon.webp": new URL("../assets/cards/card_18_moon.webp", import.meta.url).href,
  "card_19_sun.webp": new URL("../assets/cards/card_19_sun.webp", import.meta.url).href,
  "card_20_judgment.webp": new URL("../assets/cards/card_20_judgment.webp", import.meta.url).href,
  "card_21_world.webp": new URL("../assets/cards/card_21_world.webp", import.meta.url).href
};

export const majorArcana = cardKeys.map((key, index) => ({
  id: index,
  nameJa: ja.cards[key].name,
  nameEn: en.cards[key].name,
  image: cardImages[index],
  messageJa: ja.cards[key].message,
  messageEn: en.cards[key].message
}));

export function getArcanaImageSrc(image) {
  return cardImageUrls[image];
}

function hashSeed(seed) {
  let h = 2166136261;
  for (let i = 0; i < seed.length; i++) {
    h ^= seed.charCodeAt(i);
    h = Math.imul(h, 16777619);
    h >>>= 0;
  }
  h ^= h >>> 16;
  h = Math.imul(h, 0x45d9f3b) >>> 0;
  h ^= h >>> 16;
  return h >>> 0;
}

function getDateSeed(date) {
  const year = date.getFullYear();
  const month = String(date.getMonth() + 1).padStart(2, "0");
  const day = String(date.getDate()).padStart(2, "0");

  return `${year}-${month}-${day}`;
}

export function getTodayArcana(date = new Date()) {
  const seed = getDateSeed(date);
  const index = hashSeed(seed) % majorArcana.length;
  return majorArcana[index];
}
