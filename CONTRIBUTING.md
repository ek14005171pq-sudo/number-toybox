# 進め方（全員共通）

## 約束
- **main に直接 push しない。** かならず枝を作ってプルリクエストを出す。
- プルリクエストは、自分以外の1人が見て「承認」してからマージする。
- 1つのプルリクエストには、1つの関数だけを入れる。
- `docs/index.html` は触らない（最後に1人がまとめて作る）。

## 流れ
1. Issue で担当を取る（好きなテーマを自分で Issue に追加してもよい。README の「自分の好きなテーマを追加してよい」を見る）。
2. 最新の main を取って、枝を作る。
   ```
   git switch main
   git pull
   git switch -c add-<関数名>      # 例：add-gcd
   ```
3. `toybox/<関数名>.py` と `tests/test_<関数名>.py` を作る（見本 `is_prime` をまねる）。
   - ファイル名と同じ名前の関数を置く。
   - `TITLE`・`DESCRIPTION`・`EXAMPLES` も書く。
4. テストを動かす。
   ```
   python3 -m pytest -q
   ```
5. 記録して送る。
   ```
   git status                       # 今いる枝と変更したファイルを確認
   git add toybox/<関数名>.py tests/test_<関数名>.py
   git commit -m "<関数名>を追加"
   git push -u origin add-<関数名>
   ```
6. GitHub でプルリクエストを作る。説明に `Closes #<Issue の番号>` と書く。
7. 誰かのプルリクエストをレビューする。わからない所は質問でよい。
8. 承認をもらい、自動テストが緑になったらマージする。

## 困ったとき
エラー文をそのまま連絡グループに貼る（画面写真でもよい）。
