"""見本：素数判定。新しい関数を作るときは、このファイルの形をまねる。"""

# 一覧ページに出る題名と説明
TITLE = "素数判定"
DESCRIPTION = "n が素数なら True、そうでなければ False を返す。"

# 一覧ページに出す例（関数に渡す引数のリスト）。タプルで書く。
EXAMPLES = [(2,), (15,), (97,)]


def is_prime(n):
    """n が素数かどうか。n は整数。1 以下は素数ではない。"""
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True
