# leetcode_experiences — Authorship Note（草稿，不改歷史）

## 問題是什麼

`leetcode_experiences` 近期（2026 年 12 月）的部分 commit 由 Claude 署名，或標示 `Co-Authored-By: Claude Opus 5.5`。內容本身是真的——19 題的 approach、錯誤順序、mental model 與 reshape（例如把問題重組成可逐步更新的 state，像 `x[k+1] = f(x[k], u[k])`）都是我的思考——但從 commit history 第一眼看，會讓人以為作者是 AI，我只是指揮。

## 不要做的事

**不要 rewrite git history，不要 force-push。** 改寫已公開的 history 會讓人更難信任，也可能破壞別人手上的 clone 與連結。這個問題不值得用破壞信任的方式修。

## 以後的做法

1. 未來所有 commit 都由我（jameswu8206）署名、由我提交。
2. Claude 只當編輯與整理工具：幫我檢查文字、排版、連結，不當作者、不當 co-author。
3. 如果某次真的用了 AI 協助整理，就在該次 commit 訊息或文件底部加一行 attribution，不要藏在作者欄。例如：

```text
Notes edited with Claude; problem analysis and solutions are mine.
```

## 建議加進 repo 的一行（在未來某次正常 commit 裡加，不要為此單獨改歷史）

加在 `leetcode_experiences` README 頂部附近，例如在第一段之後：

```markdown
> Authorship: problem analysis, mistakes, and mental models are mine. AI was used only to edit and organise the notes.
```

## 為什麼這樣就夠了

HR 與面試官真正要確認的不是「有沒有用 AI」，而是「你能不能在面試現場重建這個思考」。LeetCode log 的價值在於它記錄了我錯在哪、怎麼 reshape、以及這個 reshape 還能用在哪裡。只要未來的 commit 署名是我，內容又能在面試時講得出來，署名問題就解決了；舊 commit 留著，反而能證明整理過程是透明的。
