# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- 回答モデル：gemini-3.5-flash-lite
- STEP 1 のツールの名前：`glossary_search_glossary`
  - 第5回までの `app.agent --list-tools` は `search_materials` の 1 個だった。MCP 経由のツールは名前の前にサーバー名 `glossary_` が付く。それ以外の名前・説明文・引数の並びは同じ形だった
- STEP 2 の [tool call]：`glossary_search_glossary({'query': '3レベル'})`
  - `[tool return]` に用語集の「宿題の3レベル」が戻り、回答は基礎・実装・発展の 3 つを挙げた。モデル応答は 2 回、入力 709／出力 186 tokens だった
- STEP 3 の [tool call]：`fetch_fetch({'url': 'https://modelcontextprotocol.io/'})`
  - fetch サーバーは、ページの前に `robots.txt` を取得していた。トップページは 307 で `/docs/2026-07-28/getting-started/intro.md` に転送され、その本文が戻った。モデル応答は 2 回、入力 2,224 tokens だった
- STEP 4 の [tool call]：
  - `aws_aws___search_documentation({'search_phrase': 'Amazon S3 バージョニング', 'topics': ['general']})`
  - `aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Using versioning in S3 buckets'})`
  - 1 回目の日本語の検索語では、1 位が S3 の `InternalError` や `SlowDown` についての記事で、質問と関係がなかった。モデルは英語の検索語で検索し直し、2 回目で「What is Amazon S3?」の S3 Versioning の節を得た。モデル応答は 3 回、入力 11,106 tokens だった
  - `aws` を足すと、ツールは 2 個から 7 個に増えた。増えたのは `read_documentation`、`search_documentation`、`list_regions`、`get_regional_availability`、`retrieve_skill` の 5 個である
- 気づき・疑問：
  - ツールの説明文は、サーバーの作者がモデルに向けて書いた指示で、そのままプロンプトに入る。`fetch_fetch` の説明文には「this tool now grants you internet access」とあり、機能の説明に加えて、モデルの振る舞いを変える指示が入っている。外部のサーバーを足す前に、`--list-tools` で説明文を読む
  - 使わないツールでも、説明文の分だけ毎回入力が増える。ツール 7 個で、ツールを呼ばずに 1 回で答えた実行の入力は 2,716 tokens だった。ツール 1 個の STEP 2 は、2 回の応答の合計で 709 tokens である。fetch と aws の分で、1 回の応答あたり約 2,300 tokens 増えている。設定ファイルには、その用途で使うサーバーだけを書く
  - 用語集を前提にした `INSTRUCTIONS` は、ほかのツールで答える質問では誤りを生む。STEP 3 の回答は「関連する回：第11回」と書いた。用語集では MCP は第3回の用語で、第6回で体験すると書かれており、第11回はどこにもない。この質問では用語集を引いていないので、モデルは回を推測で書いた。直すなら「関係する回は、用語集で確かめたときだけ示す」に書き換える。今回は試していない
  - 疑問：AWS の検索は、日本語の検索語では関係のない結果を返し、英語で検索し直して答えを得た。外部のサーバーが前提にしている言語を、説明文のほかに知る方法はあるか

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：実装
- やったこと：
  - 第3回の `make_quiz` を `app/tools.py` に移した。第3回では lec03 ブランチで作ったが、lec05 ブランチを講座の第5回の時点から作ったため、lec06 には入っていなかった。lec03 のコードをそのまま移し、範囲チェックを足した
  - 範囲外の回では、例外にせず、次のメッセージを `return` で返す。問題を作れる回は、用語集に用語がある回から求める。講座の総回数を固定値で書くと、用語集が更新されたときに合わなくなるためである。第5回は用語集に用語がないので、問題を作れない回として扱われる
    - 1 未満の回：`第0回はありません。回は 1 以上の整数で指定してください。問題を作れる回: 1, 2, 3, 4, 6`
    - 用語がない回：`第99回の用語は用語集にないため、問題を作れません。問題を作れる回: 1, 2, 3, 4, 6`
  - `app/mcp_server.py` に `server.tool()(tools.make_quiz)` の 1 行を足した。エージェント側の `app/mcp_agent.py` と `INSTRUCTIONS` は変えていない
  - テストを 8 件足し、先に 8 件とも失敗することを確かめてから実装した。全体の 50 件が通る
    - `tests/test_tools.py`：問題と答えが指定した回の用語から作られること、1 未満の回と用語がない回で、指定し直せる回を示すこと
    - `tests/test_mcp_server.py`：`glossary_make_quiz` が docstring を説明文として公開されること、第2回の問題が MCP 越しに戻ること、第99回のメッセージが `[tool return]` として戻り `[tool error]` にならないこと、型が違う引数 `{"lecture": "第2回"}` はサーバー側の検証で弾かれ `[tool error]` になること
    - MCP 越しのテストでは、引数を決めて呼べるように `FunctionModel` を使った。`TestModel` は引数を自動で作るので、「第99回」を指定できない
  - 比べるために、範囲外の回で例外を投げる版を一時的に作り、`ValueError` と、MCP の SDK の `ToolError` の 2 通りで試した。提出するコードは `return` の版である
  - 実装後に別のエージェントにコードを読ませた。直すべき指摘はなかった
- 結果：
  - `--list-tools` に `glossary_make_quiz` が増えた。説明文は docstring のまま、引数は `{"lecture": {"title": "Lecture", "type": "integer"}}` だった
  - 「第2回のクイズを作って」：`glossary_make_quiz({'lecture': 2})` が呼ばれ、「過学習」の問題が戻った。モデルは問題だけを出し、答えは伏せた。docstring の「答えは、利用者が自分で考えたあとに示すこと」に従っている
  - 「第0回のクイズを作って」：`glossary_make_quiz({'lecture': 0})` が呼ばれ、`[tool return]` に 1 未満のメッセージが戻った。モデルは「1 以上の整数」と、問題を作れる回の 5 つを伝えた
  - 「第99回のクイズを作って」を、返し方を変えて実行した。`ValueError` の版は 503 で 1 回止まったので、その 1 回を除いている

    | 返し方 | 実行 | ツールが呼ばれた | モデルに渡った内容 | 回答 |
    |---|---|---|---|---|
    | `return` | 3 回 | 1 回 | `[tool return] 第99回の用語は用語集にないため、問題を作れません。問題を作れる回: 1, 2, 3, 4, 6` | 呼ばれた 1 回は、問題を作れる回を示した |
    | `raise ValueError` | 3 回 | 2 回 | `[tool error] Error executing tool make_quiz` | 呼ばれた 2 回とも、問題を作れる回を示せなかった。「第1回〜第N回」のようにぼかした |
    | `raise ToolError` | 2 回 | 2 回 | `[tool error] Error executing tool make_quiz: 第99回の用語は用語集にないため、問題を作れません。問題を作れる回: 1, 2, 3, 4, 6` | 2 回とも、問題を作れる回を示した |

  - `[tool error]` のとき、モデルに渡る本文の最後には `Fix the errors and try again.` が付いていた。どの実行でも、モデルは呼び直さなかった
  - ツールが呼ばれなかった 3 回は、モデルが第99回はないと自分で判断し、1 回の応答で答えた。呼ばれなかったので、返し方の違いは関係しない
- 気づき・疑問：
  - MCP 越しでは、`ValueError` のメッセージはモデルに届かない。`ValueError` の版では `Error executing tool make_quiz` だけが渡り、モデルは問題を作れる回を示せなかった。MCP の SDK は、`ToolError` 以外の例外の中身を伏せる。`mcp/server/mcpserver/exceptions.py` の `ToolError` の説明にそう書いてある。想定外の例外にはファイルのパスなど内部の情報が含まれうるので、クライアントに送らないのだと考えられる。モデルに伝えたい失敗は、`return` で返すか `ToolError` で投げる
  - 利用者の指定が原因の失敗は `return` で返し、モデルが直せる誤りは `ToolError` で投げる。`ToolError` には呼び直しを促す `Fix the errors and try again.` が付くが、第99回は利用者が指定した回なので、呼び直しても直らない。型が違う引数のように、モデルが直せる誤りは、SDK 自身も `ToolError` として返している。また `return` なら、第3回のように関数を直接登録した場合でも同じメッセージが届く。直接登録で `ValueError` を投げると実行そのものが止まることを、`FunctionModel` で確かめた
  - 範囲チェックは、ツールが呼ばれなければ働かない。第99回では 8 回のうち 3 回、モデルがツールを呼ばずに「第99回はない」と答えた。呼ばれる割合を上げるなら、`INSTRUCTIONS` に「確認問題を求められたら、回の番号にかかわらず make_quiz を使う」と足す。エージェント側の変更になるので、今回は試していない
