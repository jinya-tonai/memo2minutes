# memo2minutes

iPhoneボイスメモの文字起こしと会議資料から議事録を作る Muse skill。
用語集が議事録を作るたびに育ち、iPhone文字起こしの誤認識（例: スノーフレイク → Snowflake）を次回から自動で直せるようになる。

## 使い方

### 1. 会議フォルダを作る

作業リポジトリ（文字起こしと議事録を置く場所。GitHub には上げないローカル専用リポジトリ）で、会議1件ごとにフォルダを作る。

```bash
python3 scripts/new_meeting.py --title "クラシエ 定例"
# -> meetings/2026-12-28_クラシエ-定例/
```

手でフォルダを作ってもよい。形式は `meetings/YYYY-MM-DD_<会議名>/`。

### 2. フォルダに材料を入れる

| ファイル | 中身 |
|---|---|
| `transcript.txt` | iPhoneボイスメモの文字起こし。ボイスメモを開いて文字起こしをコピーし、貼り付ける |
| `materials/` | 会議資料。PDF、スライド、表計算、メモなど形式は問わない |
| `meta.yaml` | 会議名・日時・参加者。分かる範囲でよい（雛形が自動で置かれる） |

### 3. Muse に頼む

フォルダのパスと一緒に一言言うだけ。

> `~/workspace/memo2minutes/meetings/2026-12-28_クラシエ-定例/` を議事録にして

### 4. 議事録ができる

同じフォルダに `minutes.md` が生成される。構成は次の通り。

- 概要（3行以内）
- 決定事項（決まったことだけ。提案や検討中は入れない）
- アクションアイテム（担当・期限つき。決まっていないものは「担当未定」「期限未定」と明記し、推測で埋めない）
- 議論の要点
- 未決事項・持ち越し
- 用語・要確認（聞き取りが曖昧だった箇所は、元の表記のままここに残る）

あわせて、今回新しく出てきた用語候補が報告される。

## 用語集の育ち方

```
新しい用語・誤認識ペア
  -> glossary/candidates.md に貯まる（未確認）
  -> 本人が確認した / 資料に正式表記がある
  -> glossary/glossary.yaml に昇格（確定）
  -> 次回から誤認識が自動で直る
```

- `glossary/glossary.yaml` が確定用語の正本。1件ごとに正表記、読み、略称、誤認識パターン、意味、文脈、初出日、登場回数を持つ
- 資料に出てくる固有名詞・製品名・数値の表記は、文字起こしと食い違う場合に資料側を正とする
- 会議で決まった内容そのものは文字起こし側が正本

用語集のヘルパー:

```bash
python3 scripts/glossary.py list                 # 確定用語の一覧
python3 scripts/glossary.py search snowflake     # 用語・略称・誤認識から検索
python3 scripts/glossary.py check transcript.txt # 文字起こし内の既知の誤認識を検出
```

## リポジトリの構成

```
SKILL.md          # skill 本体（Muse が読む手順）
skill.yaml        # skill のメタデータ
templates/
  minutes.md      # 議事録テンプレート
scripts/
  new_meeting.py  # 会議フォルダの雛形を作る
  glossary.py     # 用語集の検索・誤認識チェック
glossary/
  glossary.yaml   # 確定用語集（種データ）
  candidates.md   # 用語候補の置き場
examples/
  sample-meeting/ # 匿名化済みのサンプル（transcript と minutes の対応例）
```

## 注意

- このリポジトリは skill 本体だけを置く場所。実際の文字起こしと議事録はクライアント名や個人名を含むため、別のローカルリポジトリで管理し、ここには入れない
- この skill 自体は音声認識をしない。文字起こしは iPhoneボイスメモ側で行い、テキストを渡す前提
- 議事録の外部送信やタスク登録はしない。それらは別途頼まれたときだけ行う

サンプルは `examples/sample-meeting/` にある。
