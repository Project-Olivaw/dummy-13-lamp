/** One of the guide's diagrams, full screen, with the card's title. The card's `sub` is the picture name. */
import React from "react";
import { AbsoluteFill, Img } from "remotion";

import { rise, useT } from "../kit/motion";
import { C, FONT, SAFE } from "../kit/theme";
import { Card, picSrc } from "../kit/types";

export const Picture: React.FC<{ card: Card; dur: number }> = ({ card, dur }) => {
  const t = useT();
  return (
    <AbsoluteFill style={{ background: C.white, fontFamily: FONT, color: C.ink }}>
      <div style={{ position: "absolute", left: SAFE.x, top: SAFE.top + 10, fontSize: 84, fontWeight: 900, ...rise(t, 0.1, dur + 1) }}>{card.title}</div>
      <div style={{ position: "absolute", left: SAFE.x, right: SAFE.x, top: 220, bottom: SAFE.bottom, ...rise(t, 0.4, dur + 1) }}>
        <Img src={picSrc(card.sub)} style={{ width: "100%", height: "100%", objectFit: "contain" }} />
      </div>
    </AbsoluteFill>
  );
};
