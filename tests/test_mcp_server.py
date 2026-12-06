"""第6回: MCP サーバーとクライアントの配線テスト（LLM も API キーも使わない）。

app/mcp_servers.json の glossary サーバーを実際に起動し（stdio）、TestModel で
「ツールが MCP 経由で公開され、呼ばれ、結果が戻るか」を確かめる。
"""

import json

import pytest
from pydantic_ai.messages import (
    ModelResponse,
    RetryPromptPart,
    TextPart,
    ToolCallPart,
    ToolReturnPart,
)
from pydantic_ai.models.function import FunctionModel
from pydantic_ai.models.test import TestModel

from app.mcp_agent import (
    MCP_CONFIG,
    ConfigError,
    build_mcp_agent,
    describe_servers,
    read_config,
)

GLOSSARY_TOOL = "glossary_search_glossary"  # 設定ファイルのサーバー名 "glossary" が前に付く
QUIZ_TOOL = "glossary_make_quiz"  # 第6回 宿題（実装）で公開したツール


def _glossary_only_config(tmp_path):
    """設定のうち glossary サーバーだけを使う（演習で足した fetch などの外部サーバーは起動しない）。"""
    config = json.loads(MCP_CONFIG.read_text(encoding="utf-8"))
    assert "glossary" in config["mcpServers"], "app/mcp_servers.json に glossary サーバーが必要"
    path = tmp_path / "mcp_servers.json"
    path.write_text(
        json.dumps({"mcpServers": {"glossary": config["mcpServers"]["glossary"]}}), encoding="utf-8"
    )
    return path


def _parts(result, kind):
    return [p for m in result.all_messages() for p in m.parts if isinstance(p, kind)]


def test_glossary_server_exposes_search_tool(tmp_path):
    model = TestModel(call_tools=[])
    build_mcp_agent(_glossary_only_config(tmp_path)).run_sync("ツール一覧", model=model)

    offered = {t.name for t in model.last_model_request_parameters.function_tools}
    assert GLOSSARY_TOOL in offered  # 宿題でツールを足しても壊れないよう「含む」で判定


def test_glossary_result_comes_back_through_mcp(tmp_path):
    model = TestModel(call_tools=[GLOSSARY_TOOL])
    result = build_mcp_agent(_glossary_only_config(tmp_path)).run_sync("LoRAとは？", model=model)

    assert [p.tool_name for p in _parts(result, ToolCallPart)] == [GLOSSARY_TOOL]
    returns = _parts(result, ToolReturnPart)
    assert returns and returns[0].tool_name == GLOSSARY_TOOL
    assert str(returns[0].content).strip()  # 検索結果（または「見つかりませんでした」）が戻っている
    assert result.output


def test_describe_servers_tells_command_from_url(tmp_path):
    """コマンドで起動するサーバーと、URL で接続するサーバーを、表示で見分けられる。"""
    path = tmp_path / "mcp_servers.json"
    path.write_text(
        json.dumps(
            {
                "mcpServers": {
                    "glossary": {"command": "uv", "args": ["run", "python", "-m", "app.mcp_server"]},
                    "aws": {"url": "https://knowledge-mcp.global.api.aws"},
                }
            }
        ),
        encoding="utf-8",
    )
    assert describe_servers(path) == [
        "[server] glossary: コマンドで起動（uv run python -m app.mcp_server）",
        "[server] aws: URL に接続（https://knowledge-mcp.global.api.aws）",
    ]


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ('{"mcpServers": {"a": {"command": "uv"} "b": {"url": "https://example.com"}}}', "JSON の書き方の誤り"),
        ('{"servers": {}}', '"mcpServers" がありません'),
        ('{"mcpServers": {"a": {"args": []}}}', '"command" も "url" もありません'),
    ],
)
def test_config_mistakes_are_reported_in_words(tmp_path, text, expected):
    """設定ファイルの書き間違いは、どこをどう直すかが分かる言葉で知らせる。"""
    path = tmp_path / "mcp_servers.json"
    path.write_text(text, encoding="utf-8")
    with pytest.raises(ConfigError, match=expected):
        read_config(path)


# --- 第6回 宿題（実装）: make_quiz を MCP で公開し、範囲外の回をメッセージで返す ---


def _call_once(tool_name: str, args: dict) -> FunctionModel:
    """1 回目の応答で指定したツールを指定した引数で呼び、2 回目で回答を返す偽モデル。

    TestModel は引数を自動で作るので、「第99回」のように引数を決めて試すときはこちらを使う。
    """

    def respond(messages, info):
        answered = any(
            isinstance(p, (ToolReturnPart, RetryPromptPart)) for m in messages for p in m.parts
        )
        if answered:
            return ModelResponse(parts=[TextPart("ツールの結果を受け取りました")])
        return ModelResponse(parts=[ToolCallPart(tool_name, args)])

    return FunctionModel(respond)


def test_make_quiz_is_exposed_with_its_docstring(tmp_path):
    model = TestModel(call_tools=[])
    build_mcp_agent(_glossary_only_config(tmp_path)).run_sync("ツール一覧", model=model)

    offered = {t.name: t for t in model.last_model_request_parameters.function_tools}
    assert QUIZ_TOOL in offered
    assert offered[QUIZ_TOOL].description.startswith("指定した回")  # docstring が説明文になる
    assert offered[QUIZ_TOOL].parameters_json_schema["properties"]["lecture"]["type"] == "integer"


def test_quiz_comes_back_through_mcp(tmp_path):
    agent = build_mcp_agent(_glossary_only_config(tmp_path))
    result = agent.run_sync("第2回のクイズ", model=_call_once(QUIZ_TOOL, {"lecture": 2}))

    returns = _parts(result, ToolReturnPart)
    assert [p.tool_name for p in returns] == [QUIZ_TOOL]
    assert json.loads(returns[0].content)["lecture"] == 2


def test_out_of_range_lecture_reaches_model_as_a_return_value(tmp_path):
    """範囲外の回は例外にせず、分かりやすいメッセージを通常の戻り値として返す。"""
    agent = build_mcp_agent(_glossary_only_config(tmp_path))
    result = agent.run_sync("第99回のクイズ", model=_call_once(QUIZ_TOOL, {"lecture": 99}))

    returns = _parts(result, ToolReturnPart)
    assert returns and "第99回" in returns[0].content
    assert "問題を作れる回" in returns[0].content
    assert not _parts(result, RetryPromptPart)  # [tool error] にはならない


def test_wrong_argument_type_is_rejected_by_the_server(tmp_path):
    """型が違う引数はサーバー側で検証され、モデルには再試行を促すエラーとして戻る。"""
    agent = build_mcp_agent(_glossary_only_config(tmp_path))
    result = agent.run_sync("第2回のクイズ", model=_call_once(QUIZ_TOOL, {"lecture": "第2回"}))

    errors = _parts(result, RetryPromptPart)
    assert errors and errors[0].tool_name == QUIZ_TOOL
    assert "validation error" in str(errors[0].content)
    assert not _parts(result, ToolReturnPart)
