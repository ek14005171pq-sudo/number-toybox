# 数のおもちゃ箱

数に関する小さな関数を、みんなで1つずつ集める 1 日だけの練習プロジェクト。
目的は完成品ではなく、**チームで開発する流れ（Issue → 枝 → プルリクエスト → レビュー → マージ）を一通り体験すること**。

## はじめかた
```
git clone <このリポジトリの URL>
cd number-toybox
python3 -m pip install -r requirements.txt
python3 -m pytest -q        # 見本のテストが通ることを確認
```
うまくいかなかったら、エラー文をそのまま連絡グループに貼る。

## 作り方
1. Issue から担当を1つ選び、「やります」とコメントする。
2. `CONTRIBUTING.md` の手順どおりに進める。
3. 見本は `toybox/is_prime.py` と `tests/test_is_prime.py`。

## 一覧ページを見る
```
python3 build_page.py
open docs/index.html
```
