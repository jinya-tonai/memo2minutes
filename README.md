# memo2minutes

iPhoneボイスメモの文字起こしと会議資料から議事録を作る Muse skill。
用語集が議事録を作るたびに育ち、iPhone文字起こしの誤認識（例: スノーフレイク → Snowflake）を次回から自動で直せるようになる。

## 仕組み

- 会議1件 = 1フォルダ（`transcript.txt` / `materials/` / `meta.yaml` / 生成される `minutes.md`）
- 議事録を作る前に `glossary/glossary.yaml` を読み、誤認識を正表記に直し、資料の表記で固有名詞と数字を照合する
- 新しい用語はまず `glossary/candidates.md` に貯まり、確認できたものだけ `glossary.yaml` に昇格する
- 決定事項と提案を混ぜず、担当・期限は決まったものだけを書く

## 注意

このリポジトリは skill 本体（テンプレート・スクリプト・用語集の種）だけを置く場所。
実際の文字起こしと議事録は、クライアント名や個人名を含むため、別のローカルリポジトリで管理し、ここには入れない。

サンプルは `examples/sample-meeting/`（匿名化済みのダミーデータ）。
