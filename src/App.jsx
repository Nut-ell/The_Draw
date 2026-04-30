import { startTransition, useEffect, useState } from "react";
import { useTranslation } from "react-i18next";
import CardFlip from "./components/CardFlip";
import TitleScreen from "./components/TitleScreen";
import { primeFlipAudio } from "./lib/flipAudio";

const LAST_DRAW_KEY = "last_draw_date";

function getTodayString() {
  const d = new Date();
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
}

function hasDrawnToday() {
  return (
    typeof localStorage !== "undefined" &&
    localStorage.getItem(LAST_DRAW_KEY) === getTodayString()
  );
}

export default function App() {
  const { i18n, t } = useTranslation();
  const [scene, setScene] = useState("title");

  useEffect(() => {
    if (typeof document !== "undefined") {
      document.title = t("app.title");
    }
  }, [i18n.resolvedLanguage, t]);

  const handleStart = () => {
    void primeFlipAudio();
    startTransition(() => {
      setScene("draw");
    });
  };

  const handleDrawComplete = () => {
    localStorage.setItem(LAST_DRAW_KEY, getTodayString());
  };

  const handleDismiss = () => {
    startTransition(() => setScene("title"));
  };

  return (
    <div className="app-shell">
      {scene === "draw" ? (
        <CardFlip onDrawComplete={handleDrawComplete} onDismiss={handleDismiss} />
      ) : (
        <TitleScreen onStart={handleStart} alreadyDrawn={hasDrawnToday()} />
      )}
    </div>
  );
}
