import React from "react";
import { Composition } from "remotion";
import { PrincessSophiaShort, PRINCESS_SOPHIA_FRAMES } from "./videos/princess-sophia/Bridge";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="PrincessSophiaShort" component={PrincessSophiaShort} durationInFrames={PRINCESS_SOPHIA_FRAMES} fps={30} width={1080} height={1920} />
  </>
);
