import { useEffect, useState } from "react";

export default function AssetSurface({
  as: Tag = "div",
  assetSrc,
  className = "",
  placeholderText = "",
  backgroundSize = "cover",
  backgroundPosition = "center",
  children,
  style,
  ...props
}) {
  const [hasImage, setHasImage] = useState(false);

  useEffect(() => {
    if (!assetSrc || typeof Image === "undefined") {
      setHasImage(false);
      return;
    }

    setHasImage(false);

    let active = true;
    const image = new Image();

    image.onload = () => {
      if (active) {
        setHasImage(true);
      }
    };

    image.onerror = () => {
      if (active) {
        setHasImage(false);
      }
    };

    image.src = assetSrc;

    return () => {
      active = false;
    };
  }, [assetSrc]);

  const classes = [
    "asset-surface",
    hasImage ? "asset-surface--loaded" : "asset-surface--placeholder",
    className
  ]
    .filter(Boolean)
    .join(" ");

  const mergedStyle = {
    backgroundPosition,
    backgroundSize,
    ...(hasImage ? { backgroundImage: `url(${assetSrc})` } : {}),
    ...style
  };

  return (
    <Tag className={classes} style={mergedStyle} {...props}>
      <div className="asset-surface__tone" aria-hidden="true" />
      {!hasImage && placeholderText ? (
        <span className="asset-surface__placeholder">{placeholderText}</span>
      ) : null}
      {children}
    </Tag>
  );
}
