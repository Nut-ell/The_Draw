# The Draw - Daily Tarot App

##概要
毎日1枚の大アルカナを引く、シンプルなタロットアプリ。
Capacitor + Vite + React製。Google Playリリース予定。

## スタック
- Capacitor + Vite + React
- react-i18next（日英対応）
- Cinzel（Google Fonts）

## 画面構成
1. タイトル画面 → 「今日のカードを引く」ボタン
2. カード裏面表示 → 自動フリップアニメーション
3. 結果画面 → カード画像 + 今日のひとこと

## アセット
- src/assets/cards/ → 大アルカナ22枚 + 裏面
- src/assets/ui/ → 背景画像2枚
- src/assets/audio/ → card_flip.mp3

## 注意
- 課金なし、広告なし
- 日付シードでその日は同じカードが出る
- store_assets/はビルド対象外