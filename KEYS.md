# 键位与功能清单

> 由 `tools/gen-keys.py` 从源码直接解析生成，**别手改**；改完配置重跑即可。

> 共 322 条注册映射，50 个前缀分组。


## 怎么快速查

- **实时**：nvim 里按 `;` 后停住 → which-key 弹出当前前缀下所有键位（按 `;` 再退一层）
- **模糊搜**：`:Telescope keymaps` → 输入关键词（如 `git`、`preview`）直接跳过去
- **静态查**：`grep -i preview KEYS.md`，或在 nvim 里 `:vimgrep /preview/ KEYS.md`
- **看插件**：`:Lazy` 列出全部插件与加载状态；`:checkhealth` 查环境问题

## 分组索引

- ` ` — 9 条
- `-` — 1 条
- `;` — 1 条
- `;<` — 2 条
- `;=` — 3 条
- `;?` — 1 条
- `;a` — 22 条
- `;b` — 11 条
- `;c` — 10 条
- `;d` — 2 条
- `;f` — 29 条
- `;g` — 19 条
- `;h` — 1 条
- `;i` — 1 条
- `;j` — 5 条
- `;l` — 7 条
- `;m` — 2 条
- `;n` — 1 条
- `;O` — 1 条
- `;o` — 35 条
- `;p` — 2 条
- `;P` — 1 条
- `;q` — 14 条
- `;r` — 6 条
- `;s` — 13 条
- `;t` — 13 条
- `;w` — 13 条
- `;x` — 1 条
- `;y` — 1 条
- `<` — 50 条
- `>` — 1 条
- `[` — 1 条
- `]` — 1 条
- `c` — 5 条
- `g` — 16 条
- `K` — 1 条
- `k` — 2 条
- `Q` — 1 条
- `s` — 1 条
- `z` — 6 条
- `¬` — 1 条
- `ß` — 1 条
- `å` — 1 条
- `ƒ` — 1 条
- `˙` — 1 条
- `˚` — 1 条
- `∂` — 1 条
- `∆` — 1 条
- `∑` — 1 条
- `∫` — 1 条


## 前缀 ` `

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| ` ` | n | Goto  | `lua/configure/lualine.lua` |
| `  ` | n | Blink Cursor | `lua/configure/specs.lua` |
| ` e` | n | Jupyter Run Current Line | `lua/configure/ipython.lua` |
| ` e` | v | Jupyter Run Visual | `lua/configure/ipython.lua` |
| ` f` | n | Display Formula | `lua/configure/nabla.lua` |
| ` i` | n | GoTo ChatGPT Input Window | `lua/configure/chatgpt.lua` |
| ` o` | n | GoTo ChatGPT Output Window | `lua/configure/chatgpt.lua` |
| ` p` | n | Paste Image | `lua/configure/clipboard_images.lua` |
| ` s` | n | GoTo ChatGPT Session Window | `lua/configure/chatgpt.lua` |


## 前缀 `-`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `-` | n | 打开所在目录（oil） | `lua/configure/oil.lua` |


## 前缀 `;`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `;` | n | Goto  | `lua/configure/bufferline.lua` |


## 前缀 `;<`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `;<space>` | n | Easy Jumpy | `lua/configure/easyjump.lua` |
| `;<TAB>` | n | Smart toggle fold | `lua/core/mapping.lua` |


## 前缀 `;=`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `;=` | n | Do Format | `lua/configure/coc.lua` |
| `;=` | v | Do Format Selected | `lua/configure/coc.lua` |
| `;=` | vxn | Auto Format | `lua/configure/formatter.lua` |


## 前缀 `;?`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `;?` | n | Open Manual | `lua/core/manual.lua` |


## 前缀 `;a`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `;aA` | n | Claude Code 接受改动 | `lua/configure/claude_code.lua` |
| `;aa` | nv | Add Tests | `lua/configure/chatgpt.lua` |
| `;aB` | n | Claude Code 加入当前文件 | `lua/configure/claude_code.lua` |
| `;ac` | n | ChatGPT CompleteCode | `lua/configure/chatgpt.lua` |
| `;aC` | n | Claude Code 打开/关闭 | `lua/configure/claude_code.lua` |
| `;aD` | n | Claude Code 拒绝改动 | `lua/configure/claude_code.lua` |
| `;ad` | nv | Docstring | `lua/configure/chatgpt.lua` |
| `;ae` | nv | Edit with instruction | `lua/configure/chatgpt.lua` |
| `;aF` | n | Claude Code 聚焦终端 | `lua/configure/claude_code.lua` |
| `;af` | nv | Fix Bugs | `lua/configure/chatgpt.lua` |
| `;ag` | nv | Grammar Correction | `lua/configure/chatgpt.lua` |
| `;ai` | n | ChatGPT | `lua/configure/chatgpt.lua` |
| `;ak` | nv | Keywords | `lua/configure/chatgpt.lua` |
| `;al` | nv | Code Readability Analysis | `lua/configure/chatgpt.lua` |
| `;aM` | n | Claude Code 选模型 | `lua/configure/claude_code.lua` |
| `;ao` | nv | Optimize Code | `lua/configure/chatgpt.lua` |
| `;aR` | n | Claude Code 挑历史会话 | `lua/configure/claude_code.lua` |
| `;ar` | nv | Roxygen Edit | `lua/configure/chatgpt.lua` |
| `;as` | nv | Summarize | `lua/configure/chatgpt.lua` |
| `;aS` | v | Claude Code 发送选中代码 | `lua/configure/claude_code.lua` |
| `;at` | nv | Translate | `lua/configure/chatgpt.lua` |
| `;ax` | nv | Explain Code | `lua/configure/chatgpt.lua` |


## 前缀 `;b`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `;bb` | n | Enable Big Buffer(disable syntax) | `lua/core/mapping.lua` |
| `;bB` | n | Disable Big Buffer(enable syntax) | `lua/core/mapping.lua` |
| `;bd` | n | Delete Current Buffer | `lua/configure/bufferline.lua` |
| `;bD` | n | Delete All Buffer Except Current | `lua/configure/bufferline.lua` |
| `;bf` | n | Goto First Buffer | `lua/configure/bufferline.lua` |
| `;bl` | n | Goto Last Buffer | `lua/configure/bufferline.lua` |
| `;bL` | n | Delete All Left Buffers | `lua/configure/bufferline.lua` |
| `;bn` | n | Goto Next Buffer | `lua/configure/bufferline.lua` |
| `;bp` | n | Goto Prev Buffer | `lua/configure/bufferline.lua` |
| `;bR` | n | Delete All Right Buffers | `lua/configure/bufferline.lua` |
| `;bs` | n | Buffer Sorted By Whether Modified | `lua/configure/bufferline.lua` |


## 前缀 `;c`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `;c<tab>` | n | ColorStyle Exchange | `lua/configure/material.lua` |
| `;cA` | nv | Comment Append | `lua/configure/nerd_commenter.lua` |
| `;cc` | nv | Comment | `lua/configure/nerd_commenter.lua` |
| `;ce` | n | Code Edit | `lua/configure/markdown_code_edit.lua` |
| `;cg` | n | Color Gradient 2 Colors | `lua/configure/colortils.lua` |
| `;cn` | n | Color New | `lua/configure/colortils.lua` |
| `;cp` | n | Color Picker | `lua/configure/colortils.lua` |
| `;cs` | n | Color Select(CSS) | `lua/configure/colortils.lua` |
| `;cu` | nv | UnComment | `lua/configure/nerd_commenter.lua` |
| `;cx` | nv | Comment Exchange Format | `lua/configure/nerd_commenter.lua` |


## 前缀 `;d`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `;da` | n | Advanced Debug | `lua/configure/dap_ui.lua` |
| `;dr` | n | Repl Open | `lua/configure/dap_ui.lua` |


## 前缀 `;f`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `;f.` | n | Current File Tree | `lua/configure/nvim_tree.lua` |
| `;f;` | n | Find More | `lua/configure/telescope.lua` |
| `;f;g` | n | Find Git Commits | `lua/configure/telescope.lua` |
| `;f;G` | n | Find Git Commits(buffer) | `lua/configure/telescope.lua` |
| `;f;h` | n | Find Highlights | `lua/configure/telescope.lua` |
| `;f;j` | n | Find Jump List | `lua/configure/telescope.lua` |
| `;f;m` | n | Find Marks | `lua/configure/telescope.lua` |
| `;f;p` | n | Find Planets | `lua/configure/telescope.lua` |
| `;f;r` | n | Find Registers | `lua/configure/telescope.lua` |
| `;f;s` | n | Open Startify Page | `lua/configure/dashboard.lua` |
| `;f;t` | n | Find Themes | `lua/configure/telescope.lua` |
| `;fa` | n | ChatGPTActAs | `lua/configure/chatgpt.lua` |
| `;fB` | n | File Browser | `lua/configure/telescope.lua` |
| `;fb` | n | Find Buffers | `lua/configure/telescope.lua` |
| `;fc` | n | Find Command History | `lua/configure/telescope.lua` |
| `;fd` | n | Open Dotfiles                   | `lua/configure/telescope.lua` |
| `;ff` | n | Find files | `lua/configure/telescope.lua` |
| `;fg` | nx | Grep Word Under Cursor | `lua/configure/telescope.lua` |
| `;fh` | n | Find Recent/History | `lua/configure/telescope.lua` |
| `;fj` | n | Find Wiki | `lua/configure/telescope.lua` |
| `;fl` | n | Find Lines | `lua/configure/telescope.lua` |
| `;fm` | n | Find All Mappings | `lua/configure/telescope.lua` |
| `;fo` | n | ObsidianSearch | `lua/configure/obsidian.lua` |
| `;fp` | n | Find Project | `lua/configure/telescope.lua` |
| `;fq` | n | Find Query | `lua/configure/telescope.lua` |
| `;fR` | n | Find Recent Context | `lua/configure/telescope.lua` |
| `;fr` | n | Find Recent/History | `lua/configure/telescope.lua` |
| `;ft` | n | File Tree | `lua/configure/nvim_tree.lua` |
| `;fw` | n | Find Obsidian(wiki) | `lua/configure/telescope.lua` |


## 前缀 `;g`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `;ga` | n | Git Add | `lua/configure/fugitive.lua` |
| `;gb` | n | Git Blame | `lua/configure/fugitive.lua` |
| `;gc` | n | Git Commits | `lua/configure/fugitive.lua` |
| `;gC` | n | Git Checkout | `lua/configure/fugitive.lua` |
| `;gd` | n | Git Diff | `lua/configure/fugitive.lua` |
| `;ge` | n | Git Edit Something | `lua/configure/fugitive.lua` |
| `;gg` | n | Git Grep | `lua/configure/fugitive.lua` |
| `;gh` | n | Git History | `lua/configure/diffview.lua` |
| `;gi` | n | Git Indicator Toggle ⚠ 同键位还注册了：Git Indicator Toggle（lua/configure/neogit.lua） | `lua/configure/gitsigns.lua` |
| `;gl` | n | Git Log For Current File | `lua/configure/fugitive.lua` |
| `;gL` | n | Git Log | `lua/configure/fugitive.lua` |
| `;gm` | n | Git Move | `lua/configure/fugitive.lua` |
| `;gn` | n | Generate Note | `lua/configure/neogen.lua` |
| `;gp` | n | Git Push | `lua/configure/fugitive.lua` |
| `;gr` | n | Git Read | `lua/configure/fugitive.lua` |
| `;gs` | n | Git Status | `lua/configure/fugitive.lua` |
| `;gu` | n | Git Pull | `lua/configure/fugitive.lua` |
| `;gv` | n | Git Diff View | `lua/configure/diffview.lua` |
| `;gw` | n | Git Write | `lua/configure/fugitive.lua` |


## 前缀 `;h`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `;ht` | n | History Tree | `lua/configure/undotree.lua` |


## 前缀 `;i`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `;i` | n | Harpoon 文件列表 | `lua/configure/harpoon.lua` |


## 前缀 `;j`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `;j.` | n | Jupyter Change Dir to Current | `lua/configure/ipython.lua` |
| `;jc` | n | Jupyter Connect | `lua/configure/ipython.lua` |
| `;je` | n | JupyniumExecuteSelectedCells | `lua/configure/jupyter.lua` |
| `;jr` | n | Jupyter Run | `lua/configure/ipython.lua` |
| `;js` | n | JupyniumStartSync | `lua/configure/jupyter.lua` |


## 前缀 `;l`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `;lc` | n | Lsp Config | `lua/configure/lsp_config/init.lua` |
| `;ld` | n | Trouble Document | `lua/configure/trouble.lua` |
| `;ld` | v | Line Diff | `lua/configure/linediff.lua` |
| `;ll` | n | Trouble Loclist | `lua/configure/trouble.lua` |
| `;lq` | n | Trouble Quickfix | `lua/configure/trouble.lua` |
| `;lt` | n | Trouble Toggle | `lua/configure/trouble.lua` |
| `;lw` | n | Trouble Workspace | `lua/configure/trouble.lua` |


## 前缀 `;m`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `;mp` | n | Markdown Preview | `lua/configure/markdown_preview.lua` |
| `;mt` | n | Glow Markdown Preview | `lua/configure/glow.lua` |


## 前缀 `;n`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `;np` | n | Jupyter Convert | `lua/configure/jukit.lua` |


## 前缀 `;O`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `;O` | n | Vimwiki | `lua/configure/vimwiki.lua` |


## 前缀 `;o`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `;o$` | n | Org Archive Subtree | `lua/configure/orgmode.lua` |
| `;o'` | n | Org Edit Source | `lua/configure/orgmode.lua` |
| `;o*` | n | Org Toggle Headline | `lua/configure/orgmode.lua` |
| `;o,` | n | Org Priority | `lua/configure/orgmode.lua` |
| `;o;` | n | Vimwiki Make Note | `lua/configure/vimwiki.lua` |
| `;oa` | n | Obsidian Today  ⚠ 同键位还注册了：Org Agenda（lua/configure/orgmode.lua） | `lua/configure/obsidian.lua` |
| `;oA` | n | Org Archive Tag | `lua/configure/orgmode.lua` |
| `;oC` | n | Calendar | `lua/configure/calendar.lua` |
| `;oc` | n | ObsidianCommand ⚠ 同键位还注册了：Org Capture（lua/configure/orgmode.lua） | `lua/configure/obsidian_bridge.lua` |
| `;od` | n | Obsidian Daily List | `lua/configure/obsidian.lua` |
| `;oe` | n | Org Export(Emacs) | `lua/configure/orgmode.lua` |
| `;of` | n | Org Open File | `lua/configure/orgmode.lua` |
| `;oi` | n | Org Insert | `lua/configure/orgmode.lua` |
| `;oi,` | n | Org Insert Inactive Time Stamp | `lua/configure/orgmode.lua` |
| `;oi.` | n | Org Insert Time Stamp | `lua/configure/orgmode.lua` |
| `;oid` | n | Org Insert DEADLINE | `lua/configure/orgmode.lua` |
| `;oih` | n | Org Insert Headline | `lua/configure/orgmode.lua` |
| `;ois` | n | Org Insert SCHEDULED | `lua/configure/orgmode.lua` |
| `;oit` | n | Org Insert TODO | `lua/configure/orgmode.lua` |
| `;oiT` | n | Org Inplace Insert TODO | `lua/configure/orgmode.lua` |
| `;oJ` | n | Org Move Down | `lua/configure/orgmode.lua` |
| `;oK` | n | Org Move Up | `lua/configure/orgmode.lua` |
| `;on` | n | New Draft Obsidian | `lua/configure/obsidian.lua` |
| `;op` | n | Pomodoro Clock | `lua/hack/pomodoro.lua` |
| `;opc` | n | Cancel Pomodoro Clock | `lua/hack/pomodoro.lua` |
| `;opq` | n | Quit Pomodoro Clock | `lua/hack/pomodoro.lua` |
| `;ops` | n | Start Pomodoro Clock | `lua/hack/pomodoro.lua` |
| `;or` | n | Org Refile To | `lua/configure/orgmode.lua` |
| `;ot` | n | Org Tag | `lua/configure/orgmode.lua` |
| `;ox` | n | Org Clock | `lua/configure/orgmode.lua` |
| `;oxe` | n | Org Effort Estimate | `lua/configure/orgmode.lua` |
| `;oxi` | n | Clock In | `lua/configure/orgmode.lua` |
| `;oxj` | n | Clock Goto | `lua/configure/orgmode.lua` |
| `;oxo` | n | Clock Out | `lua/configure/orgmode.lua` |
| `;oxq` | n | Clock Cancel | `lua/configure/orgmode.lua` |


## 前缀 `;p`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `;p` | i | Paste From Clipboard | `lua/core/mapping.lua` |
| `;p` | n | Paste From Clipboard | `lua/core/mapping.lua` |


## 前缀 `;P`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `;P` | n | Harpoon 钉住当前文件 | `lua/configure/harpoon.lua` |


## 前缀 `;q`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `;qA` | n | Directly Quit Without Save | `lua/core/mapping.lua` |
| `;qb` | n | Quick Build | `lua/configure/asynctasks.lua` |
| `;qc` | n | QuickFix Close | `lua/core/mapping.lua` |
| `;qf` | n | Quick Fix Error | `lua/configure/coc.lua` |
| `;qg` | n | Quick Grep | `lua/configure/asynctasks.lua` |
| `;qgc` | n | Quick Grep Current Path | `lua/configure/asynctasks.lua` |
| `;qgf` | n | Quick Grep Current Path File Types | `lua/configure/asynctasks.lua` |
| `;qgp` | n | Quick Grep Project Path | `lua/configure/asynctasks.lua` |
| `;qn` | n | QuickFix Next Item | `lua/core/mapping.lua` |
| `;qo` | n | QuickFix Open | `lua/core/mapping.lua` |
| `;qp` | n | QuickFix Previous Item | `lua/core/mapping.lua` |
| `;qq` | n | Directly Quit | `lua/core/mapping.lua` |
| `;qr` | n | Quick Run | `lua/configure/asynctasks.lua` |
| `;qw` | n | Directly Quit After Write | `lua/core/mapping.lua` |


## 前缀 `;r`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `;rc` | n | Remote Configure | `lua/configure/remote.lua` |
| `;rd` | n | Read Date From System | `lua/core/mapping.lua` |
| `;re` | n | Remote Edit | `lua/configure/remote.lua` |
| `;rn` | n | Refactor Name | `lua/configure/coc.lua` |
| `;rr` | n | Reload Current File | `lua/core/mapping.lua` |
| `;rt` | n | Read FileTree | `lua/core/mapping.lua` |


## 前缀 `;s`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `;s.` | n | Source Current File | `lua/core/mapping.lua` |
| `;s<space>` | n | Remove Tail Space | `lua/core/mapping.lua` |
| `;sa` | n | Save All Buffers | `lua/core/mapping.lua` |
| `;sd` | n | Session Delete | `lua/configure/session.lua` |
| `;se` | n | Test ot | `lua/configure/ultisnips.lua` |
| `;sf` | n | Search Current Word | `lua/configure/ctrlsf.lua` |
| `;sk` | n | Session Keep | `lua/configure/session.lua` |
| `;sL` | n | Session List | `lua/configure/session.lua` |
| `;sl` | n | Load Session(Dir) | `lua/configure/session_auto.lua` |
| `;sn` | n | Next Diagnostic ⚠ 同键位还注册了：Prev Diagnostic（lua/configure/lsp_config/init.lua） | `lua/configure/coc.lua` |
| `;sp` | n | Prev Diagnostic ⚠ 同键位还注册了：Save Project（lua/configure/telescope.lua） | `lua/configure/coc.lua` |
| `;sr` | n | Search By Reg Exp. | `lua/configure/spectre.lua` |
| `;ss` | n | Save Current Buffer | `lua/core/mapping.lua` |


## 前缀 `;t`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `;tc` | n | Tab Create | `lua/configure/bufferline.lua` |
| `;tfe` | n | Table Fomule Eval | `lua/configure/table_mode.lua` |
| `;ti` | nti | Terminal IPython | `lua/configure/terminal.lua` |
| `;tl` | n | Tag List ⚠ 同键位还注册了：Tag List（lua/configure/file_symbols.lua）、Tag List（lua/configure/vista.lua） | `lua/configure/aerial.lua` |
| `;tm` | n | Toggle Table Mode | `lua/configure/table_mode.lua` |
| `;tn` | n | Tab Next | `lua/configure/bufferline.lua` |
| `;to` | n | Toggle Only Window(ZenMode) | `lua/configure/zen_mode.lua` |
| `;tp` | n | Tab Previous | `lua/configure/bufferline.lua` |
| `;tr` | n | Tag List Refresh | `lua/configure/vista.lua` |
| `;tt` | n | Toggle TODO List | `lua/configure/todo_comments.lua` |
| `;tw` | n | Translate Current Word. | `lua/configure/translate.lua` |
| `;tw` | v | Translate Current Vision Word. | `lua/configure/translate.lua` |
| `;tx` | n | Tab Close | `lua/configure/bufferline.lua` |


## 前缀 `;w`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `;wd` | n | Close Current Window | `lua/core/mapping.lua` |
| `;wh` | n | Goto The Left Window | `lua/core/mapping.lua` |
| `;wH` | n | Goto The Leftest Window | `lua/core/mapping.lua` |
| `;wj` | n | Goto The Down Window | `lua/core/mapping.lua` |
| `;wJ` | n | Goto The Bottom Window | `lua/core/mapping.lua` |
| `;wk` | n | Goto The Above Window | `lua/core/mapping.lua` |
| `;wK` | n | Goto The Top Window | `lua/core/mapping.lua` |
| `;wl` | n | Goto The Right Window | `lua/core/mapping.lua` |
| `;wL` | n | Goto The Rightest Window | `lua/core/mapping.lua` |
| `;wo` | n | Only Reserve Current Window | `lua/core/mapping.lua` |
| `;ws` | n | Split Window | `lua/core/mapping.lua` |
| `;wv` | n | Vertical Split Window | `lua/core/mapping.lua` |
| `;ww` | n | Goto Next Window | `lua/core/mapping.lua` |


## 前缀 `;x`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `;x` | n | Close Current Window | `lua/core/mapping.lua` |


## 前缀 `;y`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `;y` | v | Yank to Clipboard ⚠ 同键位还注册了：Yank to Clipboard（lua/core/mapping.lua） | `lua/core/mapping.lua` |


## 前缀 `<`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `<` | x | Left Indent Selected | `lua/core/mapping.lua` |
| `<A-a>` | nvt | <alt-a>Vertical Size -5 | `lua/core/mapping.lua` |
| `<A-b>` | nvt | <alt-b>Go to Previous Buffer | `lua/core/mapping.lua` |
| `<A-d>` | nvt | <alt-d>Vertical Size +5 | `lua/core/mapping.lua` |
| `<A-f>` | nvt | <alt-f>Go to Next Buffer | `lua/core/mapping.lua` |
| `<A-h>` | nvt | <alt-h>Goto Left Window | `lua/core/mapping.lua` |
| `<A-j>` | nvt | <alt-j>Goto Below Window | `lua/core/mapping.lua` |
| `<A-k>` | nvt | <alt-k>Goto Above Window | `lua/core/mapping.lua` |
| `<A-l>` | nvt | <alt-l>Goto Right Window | `lua/core/mapping.lua` |
| `<A-s>` | nvt | <alt-s>Size -5 | `lua/core/mapping.lua` |
| `<A-t>` | n | Float Terminal | `lua/configure/terminal.lua` |
| `<A-w>` | nvt | <alt-w>Size +5 | `lua/core/mapping.lua` |
| `<C-\\>` | nti | Side Terminal | `lua/configure/terminal.lua` |
| `<C-a>` | i | Go To The Begin and Insert | `lua/core/mapping.lua` |
| `<C-b>` | i | Go Left | `lua/core/mapping.lua` |
| `<C-d>` | i | Delete Next Char | `lua/core/mapping.lua` |
| `<C-e>` | i | Go To The End and Append | `lua/core/mapping.lua` |
| `<C-f>` | i | Go Right | `lua/core/mapping.lua` |
| `<C-f>` | v | Easy Jumpy | `lua/configure/easyjump.lua` |
| `<C-g>` | n | Float Terminal | `lua/configure/terminal.lua` |
| `<C-h>` | i | Delete Prior Word | `lua/core/mapping.lua` |
| `<C-j>` | n | 5j | `lua/core/mapping.lua` |
| `<C-j>` | v | 5j | `lua/core/mapping.lua` |
| `<C-k>` | n | 5k | `lua/core/mapping.lua` |
| `<C-k>` | v | 5k | `lua/core/mapping.lua` |
| `<C-O>` | i | New Line and Insert | `lua/core/mapping.lua` |
| `<C-p>` | n | Next Diagnostic | `lua/configure/lsp_config/init.lua` |
| `<C-Q>` | in | Save & Quit | `lua/core/mapping.lua` |
| `<C-S>` | i | Save | `lua/core/mapping.lua` |
| `<C-s>` | n | Send Current Line to First Terminal | `lua/configure/terminal.lua` |
| `<C-s>` | v | Send Select Text to First Terminal | `lua/configure/terminal.lua` |
| `<C-t>` | n | Jump Back | `lua/core/mapping.lua` |
| `<C-t>` | t | Float Terminal | `lua/configure/terminal.lua` |
| `<C-u>` | i | Delete Prior Word | `lua/core/mapping.lua` |
| `<cr>` | nv | Auto Select Span | `lua/configure/auto_select.lua` |
| `<F10>` | n | Step Over | `lua/configure/dap_ui.lua` |
| `<F11>` | n | Step Into | `lua/configure/dap_ui.lua` |
| `<F12>` | n | Step Out | `lua/configure/dap_ui.lua` |
| `<F2>` | n | Debug Quit | `lua/configure/dap_ui.lua` |
| `<F4>` | n | Clear Breaks | `lua/configure/dap_ui.lua` |
| `<F5>` | n | Run Continue | `lua/configure/dap_ui.lua` |
| `<F6>` | n | Step Back | `lua/configure/dap_ui.lua` |
| `<F7>` | n | Advanced Break | `lua/configure/dap_ui.lua` |
| `<F8>` | n | Cond Break | `lua/configure/dap_ui.lua` |
| `<F9>` | n | Toggle Break | `lua/configure/dap_ui.lua` |
| `<Leader>=` | n | [lsp] format | `lua/configure/prettier.lua` |
| `<Leader>=` | x | [lsp] format | `lua/configure/prettier.lua` |
| `<leader>le` | n | Diagnostic float (current line) | `lua/configure/lsp_config/default_setting.lua` |
| `<S-Enter>` | ni | ChatGPT | `lua/configure/chatgpt.lua` |
| `<space><enter>` | n | No Search Highlight | `lua/core/mapping.lua` |


## 前缀 `>`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `>` | x | Right Indent Selected | `lua/core/mapping.lua` |


## 前缀 `[`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `[e` | n | Prev Diagnostic | `lua/configure/lsp_config/init.lua` |


## 前缀 `]`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `]e` | n | Next Diagnostic | `lua/configure/lsp_config/init.lua` |


## 前缀 `c`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `cid` | n | Org Change Date | `lua/configure/orgmode.lua` |
| `cir` | n | Org Priority Down | `lua/configure/orgmode.lua` |
| `ciR` | nx | Org Priority Up | `lua/configure/orgmode.lua` |
| `cit` | n | Org Todo Status | `lua/configure/orgmode.lua` |
| `ciT` | n | Org Todo Status | `lua/configure/orgmode.lua` |


## 前缀 `g`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `ga` | n | Lsp Code Action | `lua/configure/navigator.lua` |
| `gd` | n | Goto Definition ⚠ 同键位还注册了：Goto Definition（lua/configure/lsp_config/init.lua） | `lua/configure/coc.lua` |
| `gD` | n | Goto Declaration ⚠ 同键位还注册了：Goto Declaration（lua/configure/lsp_config/init.lua） | `lua/configure/coc.lua` |
| `ge` | n | Follow Link | `lua/configure/markdown.lua` |
| `gf` | n | Lsp Finder | `lua/configure/navigator.lua` |
| `gF` | n | Goto File | `lua/configure/navigator.lua` |
| `gG` | n | Glance Definitions | `lua/configure/glance.lua` |
| `gi` | n | Goto Implementation ⚠ 同键位还注册了：Goto Implementation（lua/configure/lsp_config/init.lua） | `lua/configure/coc.lua` |
| `gl` | n | Diagnostic float (current line) | `lua/configure/lsp_config/default_setting.lua` |
| `gM` | n | Glance Implementations | `lua/configure/glance.lua` |
| `gp` | n | Lsp Peek Definition | `lua/configure/navigator.lua` |
| `gr` | n | Goto References ⚠ 同键位还注册了：Goto References（lua/configure/lsp_config/init.lua） | `lua/configure/coc.lua` |
| `gR` | n | Glance References ⚠ 同键位还注册了：Lsp Rename（lua/configure/navigator.lua） | `lua/configure/glance.lua` |
| `gT` | n | Goto Trouble Reference | `lua/configure/trouble.lua` |
| `gx` | vn | Open URL Link ⚠ 同键位还注册了：Open URL Link（lua/core/mapping.lua） | `lua/core/mapping.lua` |
| `gY` | n | Glance Type Definitions | `lua/configure/glance.lua` |


## 前缀 `K`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `K` | n | Displays Hover ⚠ 同键位还注册了：Displays Hover（lua/configure/navigator.lua）、Displays Hover（lua/configure/lsp_config/init.lua） | `lua/configure/coc.lua` |


## 前缀 `k`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `kj` | c | Back to Normal Mode | `lua/core/mapping.lua` |
| `kj` | i | Back to Normal Mode | `lua/core/mapping.lua` |


## 前缀 `Q`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `Q` | v | Query ChatGPT Select Text | `lua/configure/chatgpt.lua` |


## 前缀 `s`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `s` | n | Easy Jumpy | `lua/configure/easyjump.lua` |


## 前缀 `z`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `za` | n | Zip toggle | `lua/core/mapping.lua` |
| `zm` | n | Zip current | `lua/core/mapping.lua` |
| `zM` | n | Zip all | `lua/core/mapping.lua` |
| `zo` | n | Unzip current | `lua/core/mapping.lua` |
| `zR` | n | Unzip all | `lua/core/mapping.lua` |
| `zr` | n | Unzip | `lua/core/mapping.lua` |


## 前缀 `¬`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `¬` | nvt | <alt-l>Goto Right Window | `lua/core/mapping.lua` |


## 前缀 `ß`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `ß` | nvt | <alt-s>Size -5 | `lua/core/mapping.lua` |


## 前缀 `å`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `å` | nvt | <alt-a>Vertical Size -5 | `lua/core/mapping.lua` |


## 前缀 `ƒ`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `ƒ` | nvt | <alt-f>Go to Next Buffer | `lua/core/mapping.lua` |


## 前缀 `˙`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `˙` | nvt | <alt-h>Goto Left Window | `lua/core/mapping.lua` |


## 前缀 `˚`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `˚` | nvt | <alt-k>Goto Above Window | `lua/core/mapping.lua` |


## 前缀 `∂`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `∂` | nvt | <alt-d>Vertical Size +5 | `lua/core/mapping.lua` |


## 前缀 `∆`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `∆` | nvt | <alt-j>Goto Below Window | `lua/core/mapping.lua` |


## 前缀 `∑`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `∑` | nvt | <alt-w>Size +5 | `lua/core/mapping.lua` |


## 前缀 `∫`

| 键位 | 模式 | 说明 | 来源 |
|------|------|------|------|
| `∫` | nvt | <alt-b>Go to Previous Buffer | `lua/core/mapping.lua` |
