# Whiteboard Marker Video Skill

白背景のホワイトボードに、黒マーカーで手書きしている風の縦動画を作るためのCodex Skillです。

## What It Does

- 純白背景のホワイトボード風動画を作る
- 黒マーカーの手書き文字を使う
- 手素材の背景を透明化する
- 文字部分だけをマスク表示する
- ペン先とマスク境界を同期させる
- Remotionで9:16縦動画を作る

## Install

```bash
mkdir -p ~/.codex/skills
cp -R whiteboard-marker-video ~/.codex/skills/
```

Codexを再起動、または新しいセッションを開始するとSkillとして使えます。

## Usage

Codexに以下のように依頼します。

```text
whiteboard-marker-video を使って、白背景に黒マーカーで手書きしている風の縦動画を作ってください。
```

## Included

```text
whiteboard-marker-video/
├── SKILL.md
├── agents/
│   └── openai.yaml
├── scripts/
│   └── detect_text_regions.py
└── references/
    └── remotion-single-scene.md
```

## Notes

- 画像内の文字座標検出にはPillowを使います。
- 手素材は白背景を透明化してから使ってください。
- イラストは最初から表示し、文字だけをマスクするのが基本です。
