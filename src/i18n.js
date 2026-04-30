import i18n from "i18next";
import { initReactI18next } from "react-i18next";
import en from "./locales/en.json";
import ja from "./locales/ja.json";

const FALLBACK_LANGUAGE = "ja";
const SUPPORTED_LANGUAGES = ["ja", "en"];

function normalizeLanguage(language) {
  return language?.toLowerCase().split("-")[0];
}

function detectDeviceLanguage() {
  if (typeof navigator === "undefined") {
    return FALLBACK_LANGUAGE;
  }

  const candidates = [
    ...(navigator.languages ?? []),
    navigator.language,
    navigator.userLanguage
  ].filter(Boolean);

  const matchedLanguage = candidates
    .map(normalizeLanguage)
    .find((language) => SUPPORTED_LANGUAGES.includes(language));

  return matchedLanguage ?? FALLBACK_LANGUAGE;
}

const initialLanguage = detectDeviceLanguage();

i18n.use(initReactI18next).init({
  resources: {
    en: { translation: en },
    ja: { translation: ja }
  },
  lng: initialLanguage,
  fallbackLng: FALLBACK_LANGUAGE,
  supportedLngs: SUPPORTED_LANGUAGES,
  initImmediate: false,
  interpolation: {
    escapeValue: false
  },
  react: {
    useSuspense: false
  }
});

if (typeof document !== "undefined") {
  document.documentElement.lang = initialLanguage;
}

i18n.on("languageChanged", (language) => {
  if (typeof document !== "undefined") {
    document.documentElement.lang = language;
  }
});

export default i18n;
