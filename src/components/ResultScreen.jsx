import { useTranslation } from "react-i18next";
import { resultBackgroundAsset } from "../assets/paths";
import AssetSurface from "./AssetSurface";

export default function ResultScreen({
  visible,
  cardName,
  cardMessage,
  cardImage,
  onDismiss
}) {
  const { t } = useTranslation();
  return (
    <section
      className={`result-screen ${visible ? "result-screen--visible" : ""}`}
      aria-live="polite"
      aria-hidden={!visible}
      onClick={visible ? onDismiss : undefined}
    >
      <AssetSurface
        assetSrc={resultBackgroundAsset}
        className="result-screen__backdrop"
        aria-hidden="true"
      />
      <div className="result-screen__content">
        <div className="result-screen__card-block">
          <AssetSurface
            assetSrc={cardImage}
            className="result-screen__card"
            placeholderText={cardName}
            backgroundSize="contain"
          />
          {cardName ? <h2 className="result-screen__name">{cardName}</h2> : null}
        </div>
        {cardMessage ? (
          <p className="result-screen__message">{cardMessage}</p>
        ) : null}
        <p className="result-screen__tap-hint">{t("screens.result.tapToDismiss")}</p>
      </div>
    </section>
  );
}
