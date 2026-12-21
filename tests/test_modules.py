"""toybox の中のすべての関数ファイルが、決まりの形になっているかを確かめる。"""
import importlib
import pkgutil

import toybox


def _modules():
    for info in pkgutil.iter_modules(toybox.__path__):
        yield info.name, importlib.import_module(f"toybox.{info.name}")


def test_every_module_follows_the_rule():
    names = []
    for name, mod in _modules():
        names.append(name)
        assert hasattr(mod, "TITLE"), f"{name}.py に TITLE がありません"
        assert hasattr(mod, "DESCRIPTION"), f"{name}.py に DESCRIPTION がありません"
        assert hasattr(mod, "EXAMPLES"), f"{name}.py に EXAMPLES がありません"
        func = getattr(mod, name, None)
        assert callable(func), f"{name}.py に、ファイル名と同じ名前の関数 {name} がありません"
        assert len(mod.EXAMPLES) >= 1, f"{name}.py の EXAMPLES が空です"
        for args in mod.EXAMPLES:
            func(*args)  # エラーにならないことを確認
    assert names, "関数ファイルが1つもありません"
