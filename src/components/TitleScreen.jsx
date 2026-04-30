import { useTranslation } from "react-i18next";
import { drawButtonAsset, titleBackgroundAsset } from "../assets/paths";

export default function TitleScreen({ onStart, alreadyDrawn = false }) {
  const { t } = useTranslation();

  return (
    <main className="screen title-screen">
      <div
        className="screen-backdrop title-screen__bg"
        aria-hidden="true"
        style={{ backgroundImage: `url(${titleBackgroundAsset})` }}
      />
      <div className="title-screen__content">
        <h1 className="title-screen__title">{t("app.title")}</h1>
        {alreadyDrawn ? (
          <p className="title-screen__already-drawn">{t("screens.title.alreadyDrawn")}</p>
        ) : (
          <button
            type="button"
            className="title-screen__button"
            aria-label={t("screens.title.primaryAction")}
            onClick={onStart}
          >
            <img src={drawButtonAsset} alt={t("screens.title.primaryAction")} />
          </button>
        )}
      </div>
    </main>
  );
}
