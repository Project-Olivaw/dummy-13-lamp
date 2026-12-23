/**
 * The explainer, drawn in code. 24 s in three parts:
 *   0 to 8    the loop: out by the live wire, through switch and lamp, back by the neutral
 *   8 to 16   the switch is on the power strip, and why the plug still comes out
 *   16 to 24  a short circuit, and the meter that finds it with the plug out
 */
import React from "react";
import { AbsoluteFill } from "remotion";

import { presence, rise, useT } from "../kit/motion";
import { C, FONT, H, SAFE, W } from "../kit/theme";

const X = { outlet: 200, sw: 640, box: 1080, lamp: 1520 };
const Y = { live: 520, neutral: 800 };
const LINE = { strokeWidth: 12, fill: "none", strokeLinecap: "round", strokeLinejoin: "round" } as const;

const Label: React.FC<{ x: number; y: number; text: string; color?: string; size?: number }> = ({ x, y, text, color = C.ink, size = 38 }) => (
  <text x={x} y={y} textAnchor="middle" fontFamily={FONT} fontSize={size} fontWeight={700} fill={color}>{text}</text>
);

const Circuit: React.FC<{ t: number; on: boolean; short: boolean; plugged: boolean }> = ({ t, on, short, plugged }) => {
  const left = X.outlet + (plugged ? 60 : 130);
  const loop = `M ${left} ${Y.live} L ${X.lamp} ${Y.live} L ${X.lamp} ${Y.neutral} L ${left} ${Y.neutral}`;
  const lit = on && plugged && !short;
  const liveEnd = plugged ? X.sw - 70 : left;
  return (
    <svg width={W} height={H} style={{ position: "absolute" }}>
      <rect x={X.outlet - 90} y={420} width={150} height={480} rx={24} fill={C.paper} stroke={C.ink} strokeWidth={8} />
      <Label x={X.outlet - 15} y={400} text="outlet" />
      <path d={`M ${left} ${Y.neutral} L ${X.lamp} ${Y.neutral} L ${X.lamp} 740`} {...LINE} stroke={C.gray} />
      <path d={`M ${left} ${Y.live} L ${X.sw - 70} ${Y.live} M ${X.sw + 70} ${Y.live} L ${X.lamp} ${Y.live} L ${X.lamp} 580`} {...LINE} stroke={C.ink} />
      {plugged && <path d={`M ${left} ${Y.live} L ${liveEnd} ${Y.live}`} {...LINE} stroke={C.red} />}
      {lit && <path d={loop} {...LINE} stroke={C.orange} strokeDasharray="6 46" strokeDashoffset={-t * 120} />}
      {/* switch */}
      <rect x={X.sw - 110} y={Y.live - 110} width={220} height={160} rx={24} fill={C.paper} stroke={C.ink} strokeWidth={8} />
      <path d={`M ${X.sw - 60} ${Y.live} L ${X.sw + 60} ${on ? Y.live : Y.live - 70}`} {...LINE} strokeWidth={16} stroke={C.orange} />
      <circle cx={X.sw - 60} cy={Y.live} r={14} fill={C.ink} /><circle cx={X.sw + 60} cy={Y.live} r={14} fill={C.ink} />
      <Label x={X.sw} y={Y.live - 135} text={on ? "strip on" : "strip off"} color={C.orangeInk} />
      {/* joint box */}
      <rect x={X.box - 100} y={440} width={200} height={440} rx={24} fill={C.tint} stroke={C.orange} strokeWidth={8} />
      <path d={`M ${X.box - 100} ${Y.live} L ${X.box + 100} ${Y.live}`} {...LINE} stroke={C.ink} />
      <path d={`M ${X.box - 100} ${Y.neutral} L ${X.box + 100} ${Y.neutral}`} {...LINE} stroke={C.gray} />
      <rect x={X.box - 50} y={Y.live - 26} width={100} height={52} rx={10} fill={C.ink} />
      <rect x={X.box - 50} y={Y.neutral - 26} width={100} height={52} rx={10} fill={C.ink} />
      <Label x={X.box} y={420} text="joint box" color={C.orangeInk} />
      {short && <path d={`M ${X.box} ${Y.live + 26} L ${X.box - 28} 620 L ${X.box + 28} 690 L ${X.box} ${Y.neutral - 26}`} {...LINE} stroke={C.red} />}
      {/* lamp */}
      <circle cx={X.lamp} cy={660} r={lit ? 150 : 0} fill={C.yellow} opacity={0.35} />
      <circle cx={X.lamp} cy={660} r={82} fill={lit ? C.yellow : C.paper} stroke={C.ink} strokeWidth={8} />
      <Label x={X.lamp} y={674} text="LED" />
      <Label x={(X.outlet + X.sw) / 2 - 20} y={Y.live - 30} text="live" color={plugged ? C.red : C.ink} />
      <Label x={(X.outlet + X.sw) / 2 - 20} y={Y.neutral + 56} text="neutral" color={C.muted} />
      {!plugged && (
        <g>
          <path d={`M ${left} ${Y.live} L ${left} 640 M ${left} ${Y.neutral} L ${left} 690`} {...LINE} strokeWidth={8} stroke={C.blue} />
          <rect x={left - 20} y={612} width={210} height={96} rx={16} fill={C.yellow} stroke={C.ink} strokeWidth={8} />
          <Label x={left + 85} y={676} text="BEEP" color={C.red} size={48} />
        </g>
      )}
    </svg>
  );
};

const PARTS: [from: number, to: number, top: string, sub: string][] = [
  [0.2, 8, "One loop, 0.06 amps", "Out by the live wire, through the switch and the lamp, back by the neutral."],
  [8.1, 16, "Strip off for dark, plug out for hands", "This cord has no switch, and a strip may cut only one of the two wires."],
  [16.1, 24.5, "A short is a beep, not a bang", "Plug out of the wall. If the meter beeps from blade to blade, do not plug it in."],
];

export const Loop: React.FC = () => {
  const t = useT();
  const on = t < 9.6 || t > 16;
  return (
    <AbsoluteFill style={{ background: C.mist, fontFamily: FONT, color: C.ink }}>
      <div style={{ position: "absolute", inset: 0, opacity: presence(t, 0, 25) }}>
        <Circuit t={t} on={on} short={t > 16.1} plugged={t < 16} />
      </div>
      {PARTS.map(([a, b, top, sub]) => (
        <div key={top} style={{ position: "absolute", left: SAFE.x, right: SAFE.x, top: SAFE.top + 10, ...rise(t, a, b) }}>
          <div style={{ fontSize: 88, fontWeight: 900, lineHeight: 1.05 }}>{top}</div>
          <div style={{ fontSize: 42, fontWeight: 600, color: C.muted, marginTop: 12 }}>{sub}</div>
        </div>
      ))}
    </AbsoluteFill>
  );
};
