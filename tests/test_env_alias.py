"""The short ENV alias uses the existing provider and storage namespace."""
from click.testing import CliRunner
from chatenv import BaseEnvConfig, EnvStore
import chatenv.cli as cli_module
from chatenv.cli import cli
from chatcdn.config import ChatcdnConfig


def test_cdn_alias_dispatches_to_existing_namespace(tmp_path, monkeypatch):
    monkeypatch.setattr(BaseEnvConfig, "_registry", [ChatcdnConfig])
    monkeypatch.setattr(cli_module, "load_config_providers", lambda: None)
    home = tmp_path / "arch"
    store = EnvStore(home / "envs")
    store.save_active(ChatcdnConfig, {"CHATCDN_API_KEY": "DUMMY_CDN_CANARY"})
    before = store.active_path(ChatcdnConfig).read_bytes()
    runner = CliRunner()
    for alias in ("cdn", "chatcdn"):
        for args in (["status", "-t", alias], ["cat", "-t", alias], ["test", "-t", alias, "-I"]):
            result = runner.invoke(cli, ["--home", str(home), *args])
            assert result.exit_code == 0, result.output
            assert "DUMMY_CDN_CANARY" not in result.output
    created = runner.invoke(cli, ["--home", str(home), "new", "short", "-t", "cdn", "-I", "--yes"])
    assert created.exit_code == 0, created.output
    assert store.profile_path(ChatcdnConfig, "short").parent.name == "Chatcdn"
    assert store.profile_path(ChatcdnConfig, "short").exists()
    assert store.active_path(ChatcdnConfig).read_bytes() == before
    assert not (home / "envs" / "cdn").exists()
