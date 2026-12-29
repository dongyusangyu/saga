from functools import partial
from pathlib import Path

import pytest

from app import config_loader


def test_loads_utf8_config_with_a_gbk_default(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    config = tmp_path / "saga.config.yaml"
    config.write_text("name: 月光村\n", encoding="utf-8")
    monkeypatch.setattr(config_loader, "_SAGA_CONFIG_PATH", config)
    monkeypatch.setattr(config_loader, "open", partial(open, encoding="gbk"), raising=False)

    assert config_loader.load_saga_config.__wrapped__() == {"name": "月光村"}
