# AGENTS.md - プロジェクト方針

## プロジェクト概要

Cognito・外部 IdP・Entra ID の認証を、Podman 上のエミュレータで手を動かして学ぶ
（Podman + Floci で Cognito 認証を練習する）ハンズオン教材。
handson-builder スキルの骨格（`sections/` ＋ Starlight の `site/`）を使っている。

- 題材: Amazon Cognito の認証を、AWS アカウントも Entra テナントも使わずに手元だけで練習する。
  Cognito は Floci（`:4566`）、Entra ID は entra-local（`:8443`）、画面は nginx（`:3000`）で、どれも Podman のコンテナで動かす
- 作るもの: 受講者が育てる 1 つのフォルダ `handson/`。`compose.yaml`・`env.sh`、User Pool などを作り直す
  `scripts/*.sh`（aws CLI）、HTML と JavaScript だけのログイン画面 `public/`（AWS SDK を CDN から読む）
- スタック: Podman（`podman compose`）、aws CLI v2、jq、静的な HTML / JavaScript（ビルドなし）
- 関連: NestJS のハンズオン 3 本（REST API・Cognito で認証と認可・テスト）。`sections/RELATED.md`

### 節の形（積み上げ方式。この教材の独自の形）

handson-builder の example 方式・project 方式のどちらでもなく、**リポジトリ直下の `project/` が元** になっている。

- `project/` … 最後（05 を終えた状態）の `handson/`。ファイルの中の `@since` / `@until` / `@end` の目印で、
  どのレクチャーから入る行かを書く（`site/scripts/libs/snapshots.mjs`）
- `project/lectures.json` … どのファイルがどのレクチャーで登場するか（`since`）と、その役割（`about`）
- `sections/<sec>/<lec>/handson/` … そのレクチャーを終えた状態。`project/` から生成する（**直接編集しない**）。
  GitHub でも読めるようにリポジトリに入れている。`project/` を直したら `cd site && pnpm run build-snapshots`
  （`pnpm run dev` / `build` の前にも自動で流れる。`--check` で食い違いを確かめられる）
- 配布 ZIP（`<sec>-<lec>.zip`）を展開したときのフォルダ名は、どのレクチャーでも `handson/`
  （`site/scripts/build-downloads.mjs`）。`::download{dir="public"}` のある節は `handson/public/` だけの ZIP も出す
- 本文のセンチネルは、テンプレの `::diff` / `::tree` の代わりに、この形のための
  `::changes`・`::file{path="..."}`・`::codeview`・`::download{dir="..."}`・`::timeline` を使っている
  （`site/scripts/libs/handson-sentinels.mjs`）。`::diff` / `::tree` / `./start.zip` は節のディレクトリに
  プロジェクトが無いので、この形のままでは使えない
- 節ごとのディレクトリにプロジェクトを持つ形（テンプレの project 方式）に移すかは、まだ決めていない。
  移すときは `tools/copy-lecture.sh` を使う

## 用語：章（セクション）と節（レクチャー）

| 用語 | 指すもの | 例 |
|---|---|---|
| **章** | `sections/<NN-section>/` | `02-cognito/` |
| **節** | `sections/<NN-section>/<NN-lecture>/` | `02-cognito/01-floci/` |

- テンプレの決まりでは、節のディレクトリは **その節を終えた時点のプロジェクト** を丸ごと持ち、
  次の節は前の節のディレクトリをコピーして差分を足して作る（`tools/copy-lecture.sh <前の節> <次の節>`）。
  この教材では今は上の積み上げ方式で、`handson/` を `project/` から生成している
- 本文は `LECTURE.md`（`docs: true`）
- 章の直下には README を置かない
- 説明図は `images/` に SVG で置く（`00-thumbnail.svg` を先頭サムネに）。図は genfig で `images/NN-xxx.py` から
  同じ名前の `.svg` を作る

## スキル（サブモジュール）

教材づくりで使うスキルは `.claude/skills/<name>` にサブモジュールで入れている。

| パス | リポジトリ |
|---|---|
| `.claude/skills/genfig` | `seekseep/genfig-skill` |

- clone するときは `git clone --recurse-submodules`、clone 済みなら `git submodule update --init`
- スキルを直すときは、スキルのリポジトリに PR を出してマージし、`git submodule update --remote` で上げてからコミットする

## 本文の書き方（センチネル）

書き方の一覧は handson-builder の `references/conventions.md`。この教材でよく使うもの:

- レクチャーの最初に `::changes`（このレクチャーで作成・変更するファイルの表）
- ファイルを作る・変えるところは `::file{path="scripts/setup.sh"}`。ファイルの全文を置き、前のレクチャーから
  足した行に印を付ける。「`...` を作成する／変更する」の見出しを自動で付けるので、本文に見出しと重なる文は書かない
- 本文で 1 つずつ書かせないファイル（画面の `public/`）は `::download{dir="public"}` で配る
- ページの最後は `::codeview`（このレクチャーを終えた `handson/` 全体と「コードをダウンロード」）→ `:::faq`
- OS で手順が分かれるところは `:::::platform` ＋ `::::macos` / `::::windows` / `::::linux` / `::::windows-linux`
- よくある質問は `:::faq`、注意は `:::warning` / `:::danger` / `:::notice`
- 「次へ」の見出しやリンクは書かない（Starlight の前へ／次へと重複するため）

テンプレの `::diff{file="..."}` / `::tree` / `[...](./start.zip)` / `[...](./project.zip)` もサイトの仕組みには入っているが、
節のディレクトリにプロジェクトを置く形（project 方式）のときにだけ働く。

## サイト（site/）の開発

パッケージマネージャは **pnpm**（`site/package.json` の `packageManager` で固定）。

```sh
cd site
pnpm install
pnpm run dev      # http://localhost:4321（predev で snapshots / previews / sync / downloads が走る）
pnpm run build    # 本番ビルド
pnpm run build-snapshots   # project/ から各レクチャーの handson/ を作り直す
```

- `handson/` の ZIP は `project/` から作ったファイルだけを入れる。手元で動かしたときにできる
  `node_modules/`・`.cognito.env`・`.tokens.json`・`.entra.env` などは入らない

## サイトへの公開ルール

- frontmatter に `docs: true` を持つマークダウンだけが `site/scripts/sync-lectures.mjs` に拾われる
- 文章は必ず `sections/` 側に書く。`site/src/content/docs/` は自動生成なので直接編集しない
- 相対リンクは sync スクリプトが自動変換する（他の節 → サイト内 URL、ソースコード → GitHub blob、
  画像 → GitHub raw、`./project.zip` → その節の ZIP、`./start.zip` → 前の節の ZIP）
