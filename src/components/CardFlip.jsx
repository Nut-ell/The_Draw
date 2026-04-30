import { useEffect, useState } from "react";
import { useTranslation } from "react-i18next";
import { cardBackAsset } from "../assets/paths";
import { getArcanaImageSrc, getTodayArcana } from "../data/arcana";
import { playFlipAudio } from "../lib/flipAudio";
import AssetSurface from "./AssetSurface";
import ResultScreen from "./ResultScreen";

const START_DELAY_MS = 500;
const FLIP_DURATION_MS = 600;
const MIDPOINT_DELAY_MS = FLIP_DURATION_MS / 2;
const FLASH_DURATION_MS = 300;
const CARD_REVEAL_DURATION_MS = 500;

export default function CardFlip({ onDrawComplete, onDismiss }) {
  const { i18n, t } = useTranslation();
  const [card, setCard] = useState(null);
  const [isFlipping, setIsFlipping] = useState(false);
  const [flashActive, setFlashActive] = useState(false);
  const [showCardFront, setShowCardFront] = useState(false);
  const [showResult, setShowResult] = useState(false);

  useEffect(() => {
    const todayCard = getTodayArcana();
    const todayCardImage = getArcanaImageSrc(todayCard.image);

    if (typeof Image !== "undefined") {
      const image = new Image();
      image.src = todayCardImage;
    }

    const timeouts = [];

    timeouts.push(
      window.setTimeout(() => {
        setIsFlipping(true);

        timeouts.push(
          window.setTimeout(() => {
            setFlashActive(true);
            void playFlipAudio();

            timeouts.push(
              window.setTimeout(() => {
                setFlashActive(false);
              }, FLASH_DURATION_MS)
            );
          }, MIDPOINT_DELAY_MS)
        );

        timeouts.push(
          window.setTimeout(() => {
            setCard(todayCard);
            setShowCardFront(true);

            timeouts.push(
              window.setTimeout(() => {
                setShowResult(true);
                onDrawComplete?.();
              }, CARD_REVEAL_DURATION_MS)
            );
          }, FLIP_DURATION_MS)
        );
      }, START_DELAY_MS)
    );

    return () => {
      timeouts.forEach((timeoutId) => window.clearTimeout(timeoutId));
    };
  }, []);

  const isEnglish = i18n.resolvedLanguage === "en";
  const cardName = card ? (isEnglish ? card.nameEn : card.nameJa) : "";
  const cardMessage = card ? (isEnglish ? card.messageEn : card.messageJa) : "";
  const cardImage = card ? getArcanaImageSrc(card.image) : undefined;

  return (
    <main className="screen draw-screen">
      <div className="draw-screen__orbs" aria-hidden="true" />
      <div
        className={`draw-screen__content ${
          showResult ? "draw-screen__content--hidden" : ""
        }`}
      >
        <div className="draw-screen__stack">
          <div className="draw-screen__card-stage">
            <div className={`flip-card ${isFlipping ? "flip-card--flipped" : ""}`}>
              <div className="flip-card__face">
                <AssetSurface
                  assetSrc={cardBackAsset}
                  className="card-surface"
                  placeholderText={t("screens.draw.cardBackPlaceholder")}
                  backgroundSize="contain"
                />
              </div>
              <div className="flip-card__face flip-card__face--front">
                <AssetSurface
                  assetSrc={cardImage ?? cardBackAsset}
                  className={`card-surface card-surface--front ${
                    showCardFront ? "card-surface--visible" : ""
                  }`}
                  placeholderText={
                    cardName || t("screens.draw.cardFrontPlaceholder")
                  }
                  backgroundSize="contain"
                />
              </div>
            </div>
            <div
              className={`draw-screen__flash ${
                flashActive ? "draw-screen__flash--active" : ""
              }`}
              aria-hidden="true"
            />
          </div>
        </div>
      </div>
      <ResultScreen
        visible={showResult}
        cardName={cardName}
        cardMessage={cardMessage}
        cardImage={cardImage}
        onDismiss={onDismiss}
      />
    </main>
  );
}
