---
name: memo2minutes
description: Turn an iPhone Voice Memo transcript and meeting materials stored in a folder into structured meeting minutes (summary, decisions, action items with owners and due dates, discussion points, open items), while growing a glossary that fixes recurring speech-to-text misrecognitions (for example スノーフレイク to Snowflake). Use when the user passes a folder or file path containing a transcript and asks to make minutes (in Japanese, phrases like 「議事録にして」「議事録作って」 with a path), or asks to scaffold a new meeting folder, or to look up, check or promote glossary terms for meeting transcripts.
license: MIT
allowed-tools: Read, Glob, Grep, Bash(python3 *)
metadata:
  version: "0.1.0"
---

# memo2minutes — ボイスメモ文字起こしから議事録を作る

iPhoneボイスメモの文字起こし（テキスト）と会議資料が入ったフォルダを渡されると、用語集で誤認識を直しながら議事録を作る。用語集は議事録を作るたびに候補が貯まり、確認できたものから確定していく。

## データの置き場所

- 文字起こしと議事録は、skill 本体とは別のデータ用リポジトリに置く。既定は `~/workspace/memo2minutes/` で、会議1件ごとに `meetings/YYYY-MM-DD_<slug>/` フォルダを作り、その中に文字起こし、資料、生成した議事録を一緒に置く。

- ユーザーが別のパスを渡した場合はそちらを正とする。この skill 同梱の `templates/`、`scripts/`、`glossary/` は雛形と種データで、データ用リポジトリ側に同名ファイルがあればそちらを優先する。

- データ用リポジトリはクライアント名や会議の中身を含むため、公開リポジトリに混ぜない。

## 起動条件

- ユーザーが「議事録にして」「議事録作って」と言ってフォルダやファイルのパスを渡したら議事録を作る。パスがデータ用リポジトリ外なら、まずその内容を新しい会議フォルダへコピーしてから作業する。

- パスが無い場合は勝手に探し回らず、どのフォルダか1回だけ聞く。

- 新しい会議フォルダが要るときは `python3 <skill>/scripts/new_meeting.py --root <データ用リポジトリ> --title "<会議名>"` を使う。日付は今日を既定とし、文字起こしに別の日付が明記されていればそちらを優先する。

## 入力を仕分ける

- フォルダ内を一覧し、ファイルを3種類に分ける。`transcript.*` または「文字起こし」と分かるファイルが文字起こし、`materials/` 以下とそれ以外の文書、スライド、表が資料、既存の `minutes.md` があれば前回生成分として上書き前に読む。

- 文字起こしが音声ファイルだけの場合は文字起こし済みテキストが無いことを伝え、iPhoneのボイスメモで文字起こしをコピーして `transcript.txt` として置くよう頼む。この skill 自体は音声認識をしない。

- `meta.yaml` があれば会議名、日時、参加者をそこから取る。無い情報は推測で埋めず「未確認」と書く。

## 用語集を先に読む

- 議事録を作る前に必ずデータ用リポジトリの `glossary/glossary.yaml` を読む。無ければ skill 同梱の種データをコピーしてから始める。

- `misrecognitions` にある表記は iPhone 文字起こしの誤認識として、正しい `term` に直して議事録に書く。文脈上どちらの意味か割れる語は直さず、議事録では元の表記のままにして末尾の要確認リストに入れる。

- 資料に出てくる固有名詞、製品名、数値、表記は、文字起こしと食い違う場合に資料側を正とする。ただし会議で決まった内容そのものは文字起こし側が正本で、資料は背景と表記の確認に使う。

- 既知の誤認識の検出には `python3 <skill>/scripts/glossary.py --root <データ用リポジトリ> check <transcript>` が使える。

## 議事録を書く

- 出力は同じ会議フォルダの `minutes.md` とし、`templates/minutes.md` の構成を使う。概要、決定事項、アクションアイテム、議論の要点、未決事項と持ち越し、用語と要確認、の順に書く。

- 決定事項と提案、検討中、雑談を混ぜない。決まったと言えるものだけを決定事項に入れ、それ以外は議論の要点か未決事項に入れる。

- アクションアイテムには担当と期限を、文字起こしで実際に決まった場合だけ書く。担当や期限が決まっていないものは空欄にせず「担当未定」「期限未定」と明記する。

- 数字、日付、固有名詞は文字起こしの該当箇所と照らして書く。聞き取りが曖昧な箇所は要約でごまかさず、要確認リストに元の表記ごと残す。

- 議事録を外部へ送ったり、タスク管理ツールへ登録したりはしない。ユーザーが別途頼んだときだけ行う。

## 用語集を育てる

- 議事録を作るたびに、用語集に無い固有名詞、専門用語、誤認識ペアを拾い、データ用リポジトリの `glossary/candidates.md` に会議フォルダへのリンクと一緒に追加する。その場で `glossary.yaml` 本体へは入れない。

- 候補を本体へ昇格させるのは次のどちらかのときだけとする。ユーザーが確認したとき、または資料に正式表記と意味が明記されていて出典を候補メモに残せるとき。

- 昇格させたら `glossary.yaml` に `term`、`reading`、`aliases`、`misrecognitions`、`definition`、`context`、`first_seen`、`count` を記録し、使われるたびに `count` を増やす。

- ユーザーへ返す報告の最後に、今回の用語候補を件数と一緒に短く並べる。候補が無ければその旨だけ言う。

- クライアント名や個人名を含む用語はデータ用リポジトリの中だけに置き、公開用の skill 例文や外部サービスへは持ち出さない。

## 返し方

- 返信では議事録ファイルへのリンク、決定事項とアクションアイテムの要約、用語候補の一覧を渡す。議事録全文をチャットに貼らない。

- 文字起こしが途中で切れている、話者が判別できないなど、材料側の欠けがあれば、作れた範囲と欠けている範囲を分けて伝える。
