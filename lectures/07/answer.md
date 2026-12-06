# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：`Plan: 36 to add, 0 to change, 0 to destroy.`
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text
  # aws_lambda_function.chat will be created
  + resource "aws_lambda_function" "chat" {
      + architectures                  = (known after apply)
      + arn                            = (known after apply)
      + code_sha256                    = (known after apply)
      + filename                       = "./.build/chat_lambda.zip"
      + function_name                  = "simplechat-chat"
      + handler                        = "index.lambda_handler"
      + id                             = (known after apply)
      + invoke_arn                     = (known after apply)
      + last_modified                  = (known after apply)
      + memory_size                    = 128
      + package_type                   = "Zip"
      + publish                        = false
      + qualified_arn                  = (known after apply)
      + qualified_invoke_arn           = (known after apply)
      + region                         = "us-east-1"
      + reserved_concurrent_executions = -1
      + response_streaming_invoke_arn  = (known after apply)
      + role                           = (known after apply)
      + runtime                        = "python3.14"
      + signing_job_arn                = (known after apply)
      + signing_profile_version_arn    = (known after apply)
      + skip_destroy                   = false
      + source_code_hash               = "u1Mer6lMGuSn8uVmDR4Z3aDfoFcXQeK8n26nw0UkFbU="
      + source_code_size               = (known after apply)
      + tags_all                       = {
          + "Environment" = "Dev"
          + "ManagedBy"   = "Terraform"
          + "Project"     = "simplechat"
        }
      + timeout                        = 30
      + version                        = (known after apply)

      + environment {
          + variables = {
              + "MODEL_ID" = "us.amazon.nova-lite-v1:0"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }
```

- STEP 4 の apply の最後の行：`Apply complete! Resources: 36 added, 0 changed, 0 destroyed.`
- STEP 4 の `cloudfront_distribution_id`：`E36Q3IPVF9SBWC`
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：`HTTP/2 401`
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-06T12:42:22.514000+00:00 2026/12/06/[$LATEST]bae4e9ea30e143cc857a9fa0dcf9172c Using model: us.amazon.nova-lite-v1:0
2026-12-06T12:42:23.525000+00:00 2026/12/06/[$LATEST]bae4e9ea30e143cc857a9fa0dcf9172c Bedrock response: {"output": {"message": {"content": [{"text": "私はAIアシスタントです。どんな質問や話題についてもお手伝いできます。例えば、情報の提供、問題解決のヒント、学習のサポートなど、さまざまな分野で役立つ情報を提供できます。何か特定の質問や話題について知りたいことがあれば、どうぞお知らせください。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 2, "outputTokens": 72, "totalTokens": 74, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T12:42:23.532000+00:00 2026/12/06/[$LATEST]bae4e9ea30e143cc857a9fa0dcf9172c REPORT RequestId: 0bea2d7d-a58a-409c-8a94-46d04e9fc21d	Duration: 2786.94 ms	Billed Duration: 3131 ms	Memory Size: 128 MB	Max Memory Used: 90 MB	Init Duration: 343.74 ms
2026-12-06T12:42:33.290000+00:00 2026/12/06/[$LATEST]bae4e9ea30e143cc857a9fa0dcf9172c Using model: us.amazon.nova-lite-v1:0
2026-12-06T12:42:35.487000+00:00 2026/12/06/[$LATEST]bae4e9ea30e143cc857a9fa0dcf9172c Bedrock response: {"output": {"message": {"content": [{"text": "私が使用しているモデルは、オープンソースや商用のさまざまな自然言語処理（NLP）モデルに基づいています。具体的には、以下のような技術やモデルが使われていることが多いです：\n\n1. **Transformers**: 特に、BERT、RoBERTa、ALBERT、XLNetなどの言語モデルがベースにあることが多いです。これらは深層学習技術を使って自然言語を理解し、生成する能力を提供します。\n\n2. **大規模言語モデル（LLM）**: 最近の先進的なモデルには、数十億から数千億のパラメータを持つ大規模言語モデルが含まれます。これらは広範な知識と自然言語処理能力を提供します。\n\n3. **強化学習**: 特定のタスクで学習や適応を行うために使われる場合もあります。\n\nこれらのモデルは、多様なデータセットを用いてトレーニングされ、幅広いトピックや質問に答えることができるように設計されています。具体的なモデルや技術については、開発元や提供元によって異なる場合があります。\n\n何か特定のモデルや技術について詳しく知りたいことがあれば、お気軽に聞いてください。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 82, "outputTokens": 252, "totalTokens": 334, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T12:42:35.493000+00:00 2026/12/06/[$LATEST]bae4e9ea30e143cc857a9fa0dcf9172c REPORT RequestId: 13556d23-8662-43e1-a1b5-808ae79fefc4	Duration: 2203.64 ms	Billed Duration: 2204 ms	Memory Size: 128 MB	Max Memory Used: 90 MB
2026-12-06T12:42:48.019000+00:00 2026/12/06/[$LATEST]bae4e9ea30e143cc857a9fa0dcf9172c Using model: us.amazon.nova-lite-v1:0
2026-12-06T12:42:51.146000+00:00 2026/12/06/[$LATEST]bae4e9ea30e143cc857a9fa0dcf9172c Bedrock response: {"output": {"message": {"content": [{"text": "私が持つ知識は、広範かつ多岐にわたりますが、以下に主なカテゴリーと例を挙げてみます：\n\n### 一般知識\n- **歴史**: 世界の歴史的出来事、重要人物、文化的動向など。\n- **地理**: 世界の国々、都市、地形、気候など。\n- **科学**: 物理学、化学、生物学、地球科学など。\n- **技術**: コンピューターサイエンス、人工知能、機械学習、サイバーセキュリティなど。\n- **医学**: 基本的な医療知識、健康管理、公衆衛生など。\n\n### 言語とコミュニケーション\n- **言語学**: 言語構造、言語の起源、言語の進化など。\n- **コミュニケーション**: 効果的なコミュニケーションスキル、非言語コミュニケーションなど。\n\n### 文化と社会\n- **文化**: 世界の文化、伝統、習慣、宗教など。\n- **社会学**: 社会構造、社会現象、社会問題など。\n\n### エンターテイメントと芸術\n- **映画**: 映画史、監督、俳優、ジャンルなど。\n- **音楽**: 音楽史、作曲家、楽器、ジャンルなど。\n- **文学**: 著名な作家、文学ジャンル、文学作品など。\n- **芸術**: 絵画、彫刻、建築など。\n\n### ビジネスと経済\n- **経済学**: 経済理論、経済指標、経済政策など。\n- **ビジネス**: 経営学、マーケティング、ビジネスモデルなど。\n\n### テクノロジー\n- **情報技術**: ソフトウェア開発、プログラミング言語、ハードウェアなど。\n- **インターネット**: ウェブ技術、ソーシャルメディア、電子商取引など。\n\n### その他\n- **法律**: 基本的な法律用語、権利と義務など。\n- **環境**: 気候変動、環境保護、持続可能な開発など。\n\nこれらの分野は、学術的な知識だけでなく、実用的な情報やアドバイスも提供できるように設計されています。具体的な質問や興味のあるトピックがあれば、いつでも聞いてください。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 347, "outputTokens": 501, "totalTokens": 848, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T12:42:51.148000+00:00 2026/12/06/[$LATEST]bae4e9ea30e143cc857a9fa0dcf9172c REPORT RequestId: 3970cd41-d6e7-482a-8f7e-0de053784371	Duration: 3129.26 ms	Billed Duration: 3130 ms	Memory Size: 128 MB	Max Memory Used: 90 MB
```

- 気づき・疑問：
  - ログは不具合を見つける手段であり、利用者の入力が残る場所でもある

    断片が送られていたことを確かめられたのは、Lambda が質問の文面と、会話の履歴を含む送信内容の全体を、毎回ログに書いているからだ。トークンとメールアドレスはログから除かれているが、質問の文面は 7 日間残る。利用者が個人情報を入力すれば、それもログに残る。また、毎回会話の履歴をまるごと書くので、会話が長くなるほどログの量は急に増える。

## 宿題

<!-- 基礎・実装・発展1・発展2のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：実装
- やったこと：
  - 演習で画面から質問したとき、日本語の変換を確定する Enter で、入力の途中の文が送信された。ログでも、3 件のうち 2 件（`あなたは`、`どんなモデルを`）が文の途中で届いていた
  - 入力欄の `onKeyDown` が、変換中かどうかを確かめずに Enter で送信していたことが原因だった。変換中の Enter では何もしない判定を 1 行足し、画面をビルドし直して、plan の差分を読んでから再デプロイした
  - 戻し方は、修正前のコードでビルドし直したときの plan で確かめた。不具合が戻るので、apply はしていない
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
- AI ツールを使った箇所と、自分で確かめた範囲：
  - Claude Code（Claude Opus 5.5）を使った。ローカルの Mac で、Terraform と AWS CLI のコマンドの実行、ログの読み取り、`App.jsx` の修正、この `answer.md` の下書きを任せた
  - 自分で行ったこと：AWS の SSO のログイン、2 回の apply の承認（plan の件数と、変わるリソースの報告を読んでから承認した）、画面へのログイン、変更の前後での日本語の入力の確認
  - 実行先のアカウントが、手元に設定してあるほかの AWS アカウントと別であることを、apply の前に確かめさせた。アカウント ID が別であること、`allowed_account_ids` が講座のアカウントだけであること、プロファイルを指定しないと認証情報がなく止まることを確認した
  - 「気づき・疑問」の欄は、演習・宿題とも自分で書いた。書いた内容のうち、ログの保存期間とログに書かれる内容は、Claude Code にコードと実物の設定で照合させた
- 気づき・疑問：
  - plan が示すのは「何が変わるか」だけで、順番と影響は示さない

    plan の 1 add / 1 change / 1 destroy は意図どおりだった。ところが実際の処理は「古い JS の削除 → index.html の更新 → 新しい JS の作成」の順に進み、約1秒、index.html が存在しないファイルを指していた。さらに CloudFront は、消えたファイルへの要求に対して HTML を「200 OK」で返す。plan を読んで安全と判断しても、利用者側では画面が壊れる瞬間がありうる。

    対策として、index_html に `depends_on = [aws_s3_object.frontend]` を付ければ、「新しい JS の作成 → index.html の更新 → 古い JS の削除」の順になると考えている。ただし試していないので、仮説の段階だ。

  - 画面の不具合が、推論の費用を押し上げていた

    変換の Enter で送られた断片も、それぞれ LLM の呼び出しになっていた。さらに断片への回答が会話の履歴に入るので、次の質問の入力トークンが 2 → 82 → 347 と増えた。今回の Enter の修正は、操作性の修正であると同時に、費用を減らす修正でもある。

### 実装 の記録

<!-- 実装に取り組んだ場合だけ書きます。 -->

- 変更したところと理由：
  - `simplechat/frontend/src/App.jsx` の入力欄の `onKeyDown` に、`if (e.nativeEvent.isComposing || e.keyCode === 229) return;` を足した
  - 元のコードは `e.key === 'Enter' && !e.shiftKey` だけで送信していたので、日本語の変換を確定する Enter でも送信された
  - Chrome などは `isComposing` で変換中を判定できる。Safari は確定の Enter を変換の終了後に送るため `isComposing` が false になるので、`keyCode` が 229 かどうかでも判定する
- plan の差分（最後の行と、変わるリソース）：
  - `Plan: 1 to add, 1 to change, 1 to destroy.`
  - `aws_s3_object.frontend["assets/index-C7EYCa5i.js"]` の作成（新しくビルドした JS）
  - `aws_s3_object.frontend["assets/index-Y9S7VBKr.js"]` の削除（古い JS。ファイル名のハッシュがビルドごとに変わるための、意図した削除）
  - `aws_s3_object.index_html` の更新（in-place）。変わったのは、読み込む JS のファイル名の 1 行だけ
  - CSS は変えていないのでファイル名が変わらず、plan に出なかった。S3 のバケット、CloudFront、Lambda の削除や置き換えはなかった
  - apply の結果：`Apply complete! Resources: 1 added, 1 changed, 1 destroyed.`
- 変更の前後の結果（同じ質問での違い）：
  - 変更前：日本語の質問を 3 回送ったところ、Lambda のログの `Processing message:` は `あなたは`、`どんなモデルを`、`あなたが持つ知識を教えて` だった。2 件が文の途中で送られていた
  - 変更後：`明日の天気は？` を、変換の Enter を押しながら入力した。届いたのは全文の 1 件だけで、途中の文は届かなかった
  - 前後で同じ文ではないが、どちらも変換の Enter を何度か押す入力で比べた
- 戻し方（実際に戻した場合はその結果）：
  - 戻し方：`git restore simplechat/frontend/src/App.jsx` で修正前に戻し、`npm run build` でビルドし直してから、`terraform plan -out=day7.tfplan` と `terraform apply day7.tfplan` を行う
  - plan までを実際に確かめた。修正前のコードでビルドすると、JS のファイル名は元の `index-Y9S7VBKr.js` に戻った。plan は変更のときと逆向きの `Plan: 1 to add, 1 to change, 1 to destroy.`（`C7EYCa5i` の削除と `Y9S7VBKr` の作成、`index.html` の更新）だった
  - 不具合が戻るので apply はせず、修正後のコードに戻してビルドし直した。そのあとの plan は `No changes.` だった

### 発展1 の記録

<!-- 発展1 に取り組んだ場合だけ書きます。API キーは書きません。 -->

- 接続先と、使ったモデル：
- API の仕様（認証・リクエストとレスポンスの形）：
- API キーの渡し方：
- 観測した失敗と、その原因・修正の根拠：
- 動作の結果（Lambda のログなど）：

### 発展2 の記録

<!-- 発展2 に取り組んだ場合だけ書きます。plan やログは、必要な部分を貼り付けてかまいません（アカウント ID・メールアドレスは伏せます）。 -->

- 2-1 判断の基準（Green を出す前に決めたもの）：
- 2-1 Green の変更：
- 2-1 各段階の plan の最後の行（エイリアス化・カナリア・切り替え・切り戻し）：
- 2-1 カナリアの結果（バージョンごとの回数、ログで見た違い）：
- 2-1 切り替えたか、切り戻したか、その理由：
- 2-1 切り戻しにかかった時間：
- 2-1 Terraform を通さずに切り戻したときの plan と、どちらにそろえたか：
- 2-2 使った AI と、指示（貼り付け）：
- 2-2 ① デプロイの報告と、自分の判断：
- 2-2 ② カナリアの状況の報告と、自分の判断：
- 2-2 ③ 切り替えの報告と、自分の判断：
- 2-2 AI の誤り・ルールに反した動き、自分で行った 2-1 との違い：

## 片付け

<!-- 宿題まで書き終え、もう AWS を使わないと決めたときに片付けて、この欄を書いて push します。
     期限を過ぎても発展を続ける場合は「後で行う」を選んで予定の時期を書き、片付けたらこの欄を書き直して push します。 -->

- 片付けの状況：済 / 後で行う（予定の時期：　　）
- `terraform destroy` の最後の行：
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：
