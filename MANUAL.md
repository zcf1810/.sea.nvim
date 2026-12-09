# nvim 配置使用手册

> 由 `tools/gen-manual.py` 生成：功能说明来自本脚本内维护的清单，键位表从 `lua/configure/*.lua` 解析。
> 改完配置重跑脚本即可；**不要手改本文件**。

在编辑器里按 `;?` 或执行 `:Manual` 可直接打开这份手册。

## 目录

- **1. 开工与收尾**
    - 1.1 dashboard — 启动页（dashboard-nvim）：最近的占位页
    - 1.2 session — 把当前窗口布局 + 打开的文件存成一份会话
    - 1.3 session_auto — 按目录自动保存/恢复会话（persistence.nvim）
    - 1.4 zen_mode — 禅模式：只留当前 buffer，隐藏各种栏
    - 1.5 which_key — 按键提示（which-key）：按前缀后弹出可选项
- **2. 文件与目录**
    - 2.1 telescope — 模糊查找全家桶
    - 2.2 nvim_tree — 侧边文件树
    - 2.3 oil — 把目录当缓冲区直接改（重命名/移动/新建都在 buffer 里）
    - 2.4 harpoon — 把几个常用文件钉住，一键来回跳
    - 2.5 bbye — 删 buffer 但保留窗口布局
    - 2.6 remote — 用 scp/rsync 编辑远端文件（mirror.vim）
- **3. 搜索与替换**
    - 3.1 spectre — 项目级批量替换（带预览面板，逐条确认）
    - 3.2 ctrlsf — 另一个全文搜索后端，适合大项目
    - 3.3 hlslens — 搜索命中计数提示
    - 3.4 illuminate — 光标词 + 同名引用高亮
    - 3.5 easyjump — 中文友好的快速跳转（pounce-zh）
- **4. 编辑增强**
    - 4.1 surround — 增删改包围符（vim-surround 默认映射）
    - 4.2 nerd_commenter — 注释开关
    - 4.3 auto_pairs — 自动补全括号引号
    - 4.4 better_escape — 快速退出插入模式
    - 4.5 multiple_cursor — 多光标（vim-visual-multi 默认映射）
    - 4.6 boole — 数字/日期/布尔值增减（dial.nvim，走默认 `<C-a>/<C-x>`）
    - 4.7 undotree — 撤销树：可视化的历史分支
    - 4.8 linediff — 对两块选区做行级 diff
    - 4.9 syntax_tree_surfer — 按语法树跳转/选中节点
    - 4.10 ts_text_object — 按语法树选择文本对象
    - 4.11 high_str — 高亮光标所在字符串
    - 4.12 accelerate_jk — 长按 j/k 时滚动加速（faster.nvim）
- **5. 补全与 LSP**
    - 5.1 nvim_cmp — 补全引擎（nvim-cmp）
    - 5.2 coc — coc.nvim：自带补全 + LSP 客户端
    - 5.3 navigator — navigator/lspsaga：浮动窗看定义、重命名、代码操作
    - 5.4 glance — 用侧栏看定义/引用列表
    - 5.5 trouble — 把诊断/引用/符号收进可操作列表
    - 5.6 null_ls — 轻量 LSP 源（none-ls）：补格式化与 lint
    - 5.7 mason — LSP / 格式化工具安装器
    - 5.8 mason_install — 声明式安装清单，换机器自动补齐
    - 5.9 formatter — 保存时格式化（conform.nvim）
    - 5.10 prettier — 前端/JSON/Markdown 的 prettier 格式化
    - 5.11 lsp_signature — 函数签名提示
    - 5.12 lsp_status — LSP 进度提示（fidget）
    - 5.13 lsp_icon — 补全列表图标（lspkind）
    - 5.14 quick_fix — better-quickfix：美化并增强 quickfix 窗口
    - 5.15 tree_sitter — 语法解析基础（高亮/折叠/文本对象都依赖）
- **6. Git**
    - 6.1 gitsigns — 行内 git 标记与 hunk 操作（hunk 映射在本配置里被注释掉了）
    - 6.2 fugitive — 完整的 git 命令入口
    - 6.3 neogit — Magit 风格的 git 面板
    - 6.4 diffview — 并排 diff / 文件历史浏览器
    - 6.5 lazygit — 在 nvim 里开 lazygit
- **7. 调试**
    - 7.1 dap_ui — 调试器 UI（dap-ui）：变量、栈、断点、REPL
    - 7.2 dap_python — Python 适配（debugpy）
    - 7.3 neogen — 生成函数/类的文档注释骨架
- **8. Markdown 与笔记**
    - 8.1 markdown — Markdown 基础支持：折叠、隐藏语法符号、目录、勾选框
    - 8.2 markdown_preview — 浏览器实时预览（markdown-preview.nvim）
    - 8.3 glow — 终端内预览（需要外部 `glow` 二进制）
    - 8.4 markdown_code_edit — 在 markdown 代码块里按语言另开 buffer 编辑
    - 8.5 table_mode — 表格自动对齐
    - 8.6 headlines — 给 Markdown 标题加背景条
    - 8.7 nabla — 直接显示 LaTeX 公式渲染结果
    - 8.8 clipboard_images — 粘贴剪贴板图片自动存盘并插入链接
    - 8.9 obsidian — Obsidian vault：双链、搜索、每日笔记
    - 8.10 obsidian_bridge — 备用：借 Obsidian 的 Local REST API 读写 vault（当前关闭）
    - 8.11 vimwiki — vimwiki：轻量个人 wiki（与 obsidian 并存，注意键位）
    - 8.12 orgmode — org 模式：agenda、capture、clock
    - 8.13 present — 把 markdown 当幻灯片讲（当前关闭）
- **9. AI 助手**
    - 9.1 chatgpt — ChatGPT.nvim：对话与代码变换
    - 9.2 claude_code — 在 nvim 里驱动 Claude Code CLI
    - 9.3 copilot_cmp — 把 GitHub Copilot 接进补全列表
- **10. 终端与任务**
    - 10.1 terminal — 内置终端（toggleterm）
    - 10.2 asynctasks — 按项目保存常用任务（构建/测试）
    - 10.3 ipython — 把代码发到 ipython 里执行
    - 10.4 jupyter — jupynium：nvim 写 cell，浏览器里的 Jupyter 执行（当前关闭）
    - 10.5 jukit — 在终端里跑 notebook 风格 cell
- **11. 界面与观感**
    - 11.1 bufferline — 顶部 buffer 标签栏
    - 11.2 lualine — 底部状态栏
    - 11.3 noice — 命令/消息/cmdline 的现代化显示
    - 11.4 notify — 通知弹窗
    - 11.5 statuscol — 行号列增强（相对行号 + git 标记）
    - 11.6 indent_line — 缩进参考线
    - 11.7 scroll — 平滑滚动（neoscroll）
    - 11.8 animate — 窗口/滚动动画
    - 11.9 file_symbols — 符号大纲（outline.nvim）
    - 11.10 aerial — 另一个符号大纲（与 outline/vista 三选一）
    - 11.11 vista — 符号浏览（vista.vim）
    - 11.12 colorizer — 颜色值就地显示色块
    - 11.13 colortils — 取色/调色板
    - 11.14 todo_comments — TODO/FIXME 高亮与列表
    - 11.15 ultra_fold — 基于 LSP/treesitter 的折叠
    - 11.16 better_fold — 折叠体验增强（crease.vim）
    - 11.17 python_fold — Python 专用折叠（按函数/类）
- **12. 语言专用**
    - 12.1 vimtex — LaTeX 写作：编译、反向搜索、目录
    - 12.2 hjson — Hjson 语法高亮
    - 12.3 json5 — JSON5 语法高亮
    - 12.4 pretty_print_json — JSON 格式化（jdaddy）
    - 12.5 specs — specs 语法辅助（当前关闭）
- **13. 杂项小工具**
    - 13.1 calendar — 日历
    - 13.2 translate — 划词翻译
    - 13.3 speed_date — 日期增减（配合 `<C-a>/<C-x>`）
    - 13.5 firenvim — 把浏览器 textarea 变成 nvim（当前关闭）
    - 13.6 emacs_commandline — 命令行里用 emacs 键位
- **14. 基础依赖与主题**


## 1. 开工与收尾

打开、存会话、收窗、退出这几步的主干路径。

### 1.1 dashboard（`glepnir/dashboard-nvim`）

启动页（dashboard-nvim）：最近的占位页

**用法**

- `;f;s` 打开 Startify 页

| 键位 | 模式 | 说明 |
|------|------|------|
| `;f;s` | n | Open Startify Page |

### 1.2 session（`nvimdev/dbsession.nvim`）

把当前窗口布局 + 打开的文件存成一份会话

**用法**

- `;sk` 保存当前会话
- `;sL` 列出会话
- `;sd` 删除会话

| 键位 | 模式 | 说明 |
|------|------|------|
| `;sk` | n | Session Keep |
| `;sL` | n | Session List |
| `;sd` | n | Session Delete |

### 1.3 session_auto（`folke/persistence.nvim`）

按目录自动保存/恢复会话（persistence.nvim）

**用法**

- `;sl` 按目录加载上次的会话

| 键位 | 模式 | 说明 |
|------|------|------|
| `;sl` | n | Load Session(Dir) |

### 1.4 zen_mode（`folke/zen-mode.nvim`）

禅模式：只留当前 buffer，隐藏各种栏

**用法**

- `;to` 切换

| 键位 | 模式 | 说明 |
|------|------|------|
| `;to` | n | Toggle Only Window(ZenMode) |

### 1.5 which_key（`folke/which-key.nvim`）

按键提示（which-key）：按前缀后弹出可选项

**用法**

- 按 `;` 或 `g` 后停住即出现分组
- 再按一次退一层

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_


## 2. 文件与目录

找文件、浏览目录、钉住常用文件。

### 2.1 telescope（`nvim-telescope/telescope.nvim`）

模糊查找全家桶

**用法**

- `;ff` 找文件，`;fb` 缓冲区，`;fr` 最近
- `;fg` 光标词全文搜索，`;fl` 按行搜
- `;fB` 文件浏览器，`;fq` 命令历史查询
- `;fw`/`;fj` 在 wiki/obsidian 里找

| 键位 | 模式 | 说明 |
|------|------|------|
| `;ff` | n | Find files |
| `;fB` | n | File Browser |
| `;fR` | n | Find Recent Context |
| `;fr` | n | Find Recent/History |
| `;fq` | n | Find Query |
| `;fg` | nx | Grep Word Under Cursor |
| `;fl` | n | Find Lines |
| `;fb` | n | Find Buffers |
| `;fc` | n | Find Command History |
| `;fd` | n | Open Dotfiles |
| `;fw` | n | Find Obsidian(wiki) |
| `;fj` | n | Find Wiki |
| `;fh` | n | Find Recent/History |
| `;fp` | n | Find Project |
| `;sp` | n | Save Project |
| `;fm` | n | Find All Mappings |
| `;f;` | n | Find More |
| `;f;r` | n | Find Registers |
| `;f;h` | n | Find Highlights |
| `;f;t` | n | Find Themes |
| `;f;p` | n | Find Planets |
| `;f;g` | n | Find Git Commits |
| `;f;G` | n | Find Git Commits(buffer) |
| `;f;j` | n | Find Jump List |
| `;f;m` | n | Find Marks |

### 2.2 nvim_tree（`nvim-tree/nvim-tree.lua`）

侧边文件树

**用法**

- `;ft` 打开/关闭
- `;f.` 定位到当前文件

| 键位 | 模式 | 说明 |
|------|------|------|
| `;ft` | n | File Tree |
| `;f.` | n | Current File Tree |

### 2.3 oil（`stevearc/oil.nvim`）

把目录当缓冲区直接改（重命名/移动/新建都在 buffer 里）

**用法**

- `-` 打开当前文件所在目录
- 改文件名后 `:w` 即生效

| 键位 | 模式 | 说明 |
|------|------|------|
| `-` | n | 打开所在目录（oil） |

### 2.4 harpoon（`ThePrimeagen/harpoon`）

把几个常用文件钉住，一键来回跳

**用法**

- `;P` 钉住当前文件
- `;i` 打开钉住的列表

| 键位 | 模式 | 说明 |
|------|------|------|
| `;i` | n | Harpoon 文件列表 |
| `;P` | n | Harpoon 钉住当前文件 |

### 2.5 bbye（`moll/vim-bbye`）

删 buffer 但保留窗口布局

**用法**

- 用 `:Bdelete` 代替 `:bd`，窗口不乱

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 2.6 remote（`zenbro/mirror.vim`）

用 scp/rsync 编辑远端文件（mirror.vim）

**用法**

- `;re` 远端编辑，`;rc` 配置镜像

| 键位 | 模式 | 说明 |
|------|------|------|
| `;re` | n | Remote Edit |
| `;rc` | n | Remote Configure |


## 3. 搜索与替换

跨文件搜索、批量改、命中高亮。

### 3.1 spectre（`windwp/nvim-spectre`）

项目级批量替换（带预览面板，逐条确认）

**用法**

- `;sr` 打开替换面板

| 键位 | 模式 | 说明 |
|------|------|------|
| `;sr` | n | Search By Reg Exp. |

### 3.2 ctrlsf（`dyng/ctrlsf.vim`）

另一个全文搜索后端，适合大项目

**用法**

- `;sf` 搜光标下的词

| 键位 | 模式 | 说明 |
|------|------|------|
| `;sf` | n | Search Current Word |

### 3.3 hlslens（`kevinhwang91/nvim-hlslens`）

搜索命中计数提示

**用法**

- `n`/`N` 时右下角显示 `3/17`
- 无需额外按键

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 3.4 illuminate（`RRethy/vim-illuminate`）

光标词 + 同名引用高亮

**用法**

- 光标停 120ms 自动出现，不用按键

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 3.5 easyjump（`cstsunfu/pounce-zh.nvim`）

中文友好的快速跳转（pounce-zh）

**用法**

- `;<space>` 或 `s` 进入跳转，输入目标词首字母
- `<C-f>` 同效

| 键位 | 模式 | 说明 |
|------|------|------|
| `;<space>` | n | Easy Jumpy |
| `s` | n | Easy Jumpy |
| `<C-f>` | v | Easy Jumpy |


## 4. 编辑增强

日常增删改的提效件。无注册键位的用插件默认映射。

### 4.1 surround（`tpope/vim-surround`）

增删改包围符（vim-surround 默认映射）

**用法**

- `ysiw'` 给词加引号
- `cs'"` 单引号换双引号
- `ds'` 删引号
- 可视模式 `S'` 包住选区

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 4.2 nerd_commenter（`preservim/nerdcommenter`）

注释开关

**用法**

- `;cc` 注释当前行/选区
- `;cu` 取消注释
- `;cA` 行尾追加注释
- `;cx` 切换注释格式

| 键位 | 模式 | 说明 |
|------|------|------|
| `;cc` | nv | Comment |
| `;cx` | nv | Comment Exchange Format |
| `;cA` | nv | Comment Append |
| `;cu` | nv | UnComment |

### 4.3 auto_pairs（`windwp/nvim-autopairs`）

自动补全括号引号

**用法**

- 输入 `(` 自动补 `)`

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 4.4 better_escape（`max397574/better-escape.nvim`）  ⚠ 当前配置里已关闭

快速退出插入模式

**用法**

- `jk` 连按退出插入模式

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 4.5 multiple_cursor（`mg979/vim-visual-multi`）

多光标（vim-visual-multi 默认映射）

**用法**

- `<C-n>` 选中下一个同名词并加光标
- `<C-Down>` 竖向加光标

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 4.6 boole（`monaqa/dial.nvim`）

数字/日期/布尔值增减（dial.nvim，走默认 `<C-a>/<C-x>`）

**用法**

- `<C-a>`/`<C-x>` 支持布尔、日期、星期、列表项

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 4.7 undotree（`mbbill/undotree`）

撤销树：可视化的历史分支

**用法**

- `;ht` 打开面板，来回切任意历史状态

| 键位 | 模式 | 说明 |
|------|------|------|
| `;ht` | n | History Tree |

### 4.8 linediff（`AndrewRadev/linediff.vim`）

对两块选区做行级 diff

**用法**

- 可视模式各选一段后执行 `:Linediff`

| 键位 | 模式 | 说明 |
|------|------|------|
| `;ld` | v | Line Diff |

### 4.9 syntax_tree_surfer（`ziontee113/syntax-tree-surfer`）

按语法树跳转/选中节点

**用法**

- 插件的默认映射（选中父节点/子节点/交换）

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 4.10 ts_text_object（`mfussenegger/nvim-ts-hint-textobject`）  ⚠ 当前配置里已关闭

按语法树选择文本对象

**用法**

- `vaf`/`vif` 选函数，`vac` 选类

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 4.11 high_str（`Pocco81/HighStr.nvim`）  ⚠ 当前配置里已关闭

高亮光标所在字符串

**用法**

- 选中后同名列一起高亮

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 4.12 accelerate_jk（`PHSix/faster.nvim`）  ⚠ 当前配置里已关闭

长按 j/k 时滚动加速（faster.nvim）

**用法**

- 长按 `j`/`k`

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_


## 5. 补全与 LSP

语义补全、跳转、诊断、重命名。两套客户端并存：coc 与 builtin LSP。

### 5.1 nvim_cmp（`hrsh7th/nvim-cmp`）

补全引擎（nvim-cmp）

**用法**

- 插入模式直接出候选，`<C-n>/<C-p>` 上下选
- `<CR>` 确认；`<Tab>` 交给 cmp 处理

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 5.2 coc（`neoclide/coc.nvim`）

coc.nvim：自带补全 + LSP 客户端

**用法**

- `gd/gr/gi/gD` 跳转，`K` 悬浮文档
- `;rn` 重命名，`;qf` 修掉当前错误
- `;sn`/`;sp` 下/上一条诊断，`;=` 格式化
- `:CocConfig` 改配置

| 键位 | 模式 | 说明 |
|------|------|------|
| `gd` | n | Goto Definition |
| `gD` | n | Goto Declaration |
| `gr` | n | Goto References |
| `gi` | n | Goto Implementation |
| `;rn` | n | Refactor Name |
| `K` | n | Displays Hover |
| `;qf` | n | Quick Fix Error |
| `;sp` | n | Prev Diagnostic |
| `;sn` | n | Next Diagnostic |
| `;=` | n | Do Format |
| `;=` | v | Do Format Selected |

### 5.3 navigator（`ray-x/navigator.lua`）

navigator/lspsaga：浮动窗看定义、重命名、代码操作

**用法**

- `gp` 偷看定义，`gR` 重命名，`ga` 代码操作
- `gf` 找定义，`gF` 跳到文件

| 键位 | 模式 | 说明 |
|------|------|------|
| `gf` | n | Lsp Finder |
| `gF` | n | Goto File |
| `ga` | n | Lsp Code Action |
| `gp` | n | Lsp Peek Definition |
| `gR` | n | Lsp Rename |
| `K` | n | Displays Hover |

### 5.4 glance（`dnlhc/glance.nvim`）

用侧栏看定义/引用列表

**用法**

- `gG` 定义，`gR` 引用，`gY` 类型定义，`gM` 实现

| 键位 | 模式 | 说明 |
|------|------|------|
| `gG` | n | Glance Definitions |
| `gR` | n | Glance References |
| `gY` | n | Glance Type Definitions |
| `gM` | n | Glance Implementations |

### 5.5 trouble（`folke/trouble.nvim`）

把诊断/引用/符号收进可操作列表

**用法**

- `;lt` 总开关，`;ld` 当前文件诊断
- `;lq` quickfix，`;lw` 工作区，`;ll` location list

| 键位 | 模式 | 说明 |
|------|------|------|
| `gT` | n | Goto Trouble Reference |
| `;lt` | n | Trouble Toggle |
| `;lq` | n | Trouble Quickfix |
| `;lw` | n | Trouble Workspace |
| `;ll` | n | Trouble Loclist |
| `;ld` | n | Trouble Document |

### 5.6 null_ls（`nvimtools/none-ls.nvim`）

轻量 LSP 源（none-ls）：补格式化与 lint

**用法**

- 随文件类型自动挂上，无按键

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 5.7 mason（`williamboman/mason.nvim`）

LSP / 格式化工具安装器

**用法**

- `:Mason` 图形化安装

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 5.8 mason_install（`WhoIsSethDaniel/mason-tool-installer.nvim`）

声明式安装清单，换机器自动补齐

**用法**

- `:MasonToolsInstall` 按清单装

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 5.9 formatter（`stevearc/conform.nvim`）

保存时格式化（conform.nvim）

**用法**

- `;=` 手动格式化当前 buffer（可视模式作用于选区）

| 键位 | 模式 | 说明 |
|------|------|------|
| `;=` | vxn | Auto Format |

### 5.10 prettier（`MunifTanjim/prettier.nvim`）

前端/JSON/Markdown 的 prettier 格式化

**用法**

- 保存时按文件类型触发

| 键位 | 模式 | 说明 |
|------|------|------|
| `<Leader>=` | n | [lsp] format |
| `<Leader>=` | x | [lsp] format |

### 5.11 lsp_signature（`ray-x/lsp_signature.nvim`）

函数签名提示

**用法**

- 插入模式敲 `(` 时浮窗显示参数

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 5.12 lsp_status（`j-hui/fidget.nvim`）

LSP 进度提示（fidget）

**用法**

- 右下角显示索引进度

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 5.13 lsp_icon（`onsails/lspkind.nvim`）

补全列表图标（lspkind）

**用法**

- 自动生效

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 5.14 quick_fix（`kevinhwang91/nvim-bqf`）

better-quickfix：美化并增强 quickfix 窗口

**用法**

- `:copen` 后用 `p` 预览、`<C-n>` 过滤

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 5.15 tree_sitter（`nvim-treesitter/nvim-treesitter`）

语法解析基础（高亮/折叠/文本对象都依赖）

**用法**

- `:TSInstall <lang>` 装语言解析器
- `:TSUpdate` 升级

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_


## 6. Git

提交、看 diff、逐行追溯。

### 6.1 gitsigns（`lewis6991/gitsigns.nvim`）

行内 git 标记与 hunk 操作（hunk 映射在本配置里被注释掉了）

**用法**

- `;gi` 开关行内标记
- `]c`/`[c` 跳 hunk
- hunk 暂存/预览用 `:Gitsigns` 子命令，或去 lua/configure/gitsigns.lua 里取消注释

| 键位 | 模式 | 说明 |
|------|------|------|
| `;gi` | n | Git Indicator Toggle |

### 6.2 fugitive（`tpope/vim-fugitive`）

完整的 git 命令入口

**用法**

- `;gs` 状态，`;gd` diff，`;gb` blame
- `;gc` 提交列表，`;gl`/`;gL` 当前文件/全仓 log
- `;ga` add，`;gC` checkout，`;gm` move

| 键位 | 模式 | 说明 |
|------|------|------|
| `;ga` | n | Git Add |
| `;gb` | n | Git Blame |
| `;gc` | n | Git Commits |
| `;gC` | n | Git Checkout |
| `;ge` | n | Git Edit Something |
| `;gd` | n | Git Diff |
| `;gg` | n | Git Grep |
| `;gl` | n | Git Log For Current File |
| `;gL` | n | Git Log |
| `;gm` | n | Git Move |
| `;gr` | n | Git Read |
| `;gs` | n | Git Status |
| `;gw` | n | Git Write |
| `;gu` | n | Git Pull |
| `;gp` | n | Git Push |

### 6.3 neogit（`NeogitOrg/neogit`）  ⚠ 当前配置里已关闭

Magit 风格的 git 面板

**用法**

- 本配置里只注册了 `;gi`（与 gitsigns 重名，见文末冲突表）
- `:Neogit` 直接打开面板

| 键位 | 模式 | 说明 |
|------|------|------|
| `;gi` | n | Git Indicator Toggle |

### 6.4 diffview（`sindrets/diffview.nvim`）

并排 diff / 文件历史浏览器

**用法**

- `;gv` 看未提交改动
- `;gh` 看当前文件历史

| 键位 | 模式 | 说明 |
|------|------|------|
| `;gv` | n | Git Diff View |
| `;gh` | n | Git History |

### 6.5 lazygit（`kdheepak/lazygit.nvim`）

在 nvim 里开 lazygit

**用法**

- `:LazyGit`

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_


## 7. 调试

断点、单步、变量面板。

### 7.1 dap_ui（`rcarriga/nvim-dap-ui`）

调试器 UI（dap-ui）：变量、栈、断点、REPL

**用法**

- `;dc` 继续运行，`;dC` 清断点
- `;da` 高级调试菜单，`;daw` 条件断点
- `;dq` 结束调试（等同 `<F2>`）
- `<F4>` 清断点，`<F5>` 继续，`<F6>` 回退

| 键位 | 模式 | 说明 |
|------|------|------|
| `;dq` | n | Debug Quit F2 |
| `<F2>` | n | Debug Quit |
| `;dC` | n | Clear Breaks F4 |
| `<F4>` | n | Clear Breaks |
| `;dc` | n | Run Continue F5 |
| `<F5>` | n | Run Continue |
| `;dB` | n | Step Back F6 |
| `<F6>` | n | Step Back |
| `;da` | n | Advanced Debug |
| `;daw` | n | Advanced Break F7 |
| `<F7>` | n | Advanced Break |
| `;dac` | n | Cond Break F8 |
| `<F8>` | n | Cond Break |
| `;db` | n | Toggle Break F9 |
| `<F9>` | n | Toggle Break |
| `;do` | n | Step Over F10 |
| `<F10>` | n | Step Over |
| `;di` | n | Step Into F11 |
| `<F11>` | n | Step Into |
| `;dO` | n | Step Out F12 |
| `<F12>` | n | Step Out |
| `;dr` | n | Repl Open |

### 7.2 dap_python（`mfussenegger/nvim-dap-python`）

Python 适配（debugpy）

**用法**

- Python 文件里直接 `;dc` 起调

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 7.3 neogen（`danymat/neogen`）  ⚠ 当前配置里已关闭

生成函数/类的文档注释骨架

**用法**

- `;gn` 生成 docstring

| 键位 | 模式 | 说明 |
|------|------|------|
| `;gn` | n | Generate Note |


## 8. Markdown 与笔记

写文档、写笔记、预览。

### 8.1 markdown（`plasticboy/vim-markdown`）

Markdown 基础支持：折叠、隐藏语法符号、目录、勾选框

**用法**

- `;mp` 浏览器预览（见下条）
- `ge` 跟随链接
- `:GenTocGFM` 生成目录

| 键位 | 模式 | 说明 |
|------|------|------|
| `ge` | n | Follow Link |

### 8.2 markdown_preview（`iamcco/markdown-preview.nvim`）

浏览器实时预览（markdown-preview.nvim）

**用法**

- `;mp` 开/关，端口固定 `127.0.0.1:8888`，页面 `/page/<bufnr>`
- 按完会弹一行提示给出 URL；浏览器没自动弹就手动打开
- 非 markdown buffer 上按会直接提示「预览不生效」
- 样式取自 `lua/util/markdown.css`

| 键位 | 模式 | 说明 |
|------|------|------|
| `;mp` | n | Markdown Preview |

### 8.3 glow（`ellisonleao/glow.nvim`）

终端内预览（需要外部 `glow` 二进制）

**用法**

- `;mt` 在浮窗里渲染当前文件

| 键位 | 模式 | 说明 |
|------|------|------|
| `;mt` | n | Glow Markdown Preview |

### 8.4 markdown_code_edit（`Chandlercjy/vim-markdown-edit-code-block`）

在 markdown 代码块里按语言另开 buffer 编辑

**用法**

- 光标进代码块按 `;ce`

| 键位 | 模式 | 说明 |
|------|------|------|
| `;ce` | n | Code Edit |

### 8.5 table_mode（`dhruvasagar/vim-table-mode`）

表格自动对齐

**用法**

- `;tm` 开关表格模式
- `;tfe` 求值表格里的公式

| 键位 | 模式 | 说明 |
|------|------|------|
| `;tm` | n | Toggle Table Mode |
| `;tfe` | n | Table Fomule Eval |

### 8.6 headlines（`lukas-reineke/headlines.nvim`）

给 Markdown 标题加背景条

**用法**

- 自动生效

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 8.7 nabla（`jbyuki/nabla.nvim`）

直接显示 LaTeX 公式渲染结果

**用法**

- `<space>f` 在公式上触发

| 键位 | 模式 | 说明 |
|------|------|------|
| ` f` | n | Display Formula |

### 8.8 clipboard_images（`ekickx/clipboard-image.nvim`）

粘贴剪贴板图片自动存盘并插入链接

**用法**

- 插入模式 `<space>p`

| 键位 | 模式 | 说明 |
|------|------|------|
| ` p` | n | Paste Image |

### 8.9 obsidian（`epwalsh/obsidian.nvim`）

Obsidian vault：双链、搜索、每日笔记

**用法**

- `;on` 新建草稿，`;fo` 搜索
- `;oa` 今日笔记，`;od` 每日列表

| 键位 | 模式 | 说明 |
|------|------|------|
| `;fo` | n | ObsidianSearch |
| `;on` | n | New Draft Obsidian |
| `;oa` | n | Obsidian Today |
| `;od` | n | Obsidian Daily List |

### 8.10 obsidian_bridge（`oflisback/obsidian-bridge.nvim`）  ⚠ 当前配置里已关闭

备用：借 Obsidian 的 Local REST API 读写 vault（当前关闭）

**用法**

- 需在 Obsidian 里装插件并配 key

| 键位 | 模式 | 说明 |
|------|------|------|
| `;oc` | n | ObsidianCommand |

### 8.11 vimwiki（`vimwiki/vimwiki`）

vimwiki：轻量个人 wiki（与 obsidian 并存，注意键位）

**用法**

- `;O` 打开 wiki
- `;o;` 新建笔记

| 键位 | 模式 | 说明 |
|------|------|------|
| `;O` | n | Vimwiki |
| `;o;` | n | Vimwiki Make Note |

### 8.12 orgmode（`kristijanhusak/orgmode.nvim`）  ⚠ 当前配置里已关闭

org 模式：agenda、capture、clock

**用法**

- `;oa` agenda，`;oc` capture
- `;ox` clock 菜单，`;oxi`/`;oxo` 打卡上下班
- `cit`/`ciT` 切 TODO 状态，`cir`/`ciR` 调优先级

| 键位 | 模式 | 说明 |
|------|------|------|
| `;oa` | n | Org Agenda |
| `;oc` | n | Org Capture |
| `;ox` | n | Org Clock |
| `;oxe` | n | Org Effort Estimate |
| `;oxi` | n | Clock In |
| `;oxo` | n | Clock Out |
| `;oxq` | n | Clock Cancel |
| `;oxj` | n | Clock Goto |
| `cir` | n | Org Priority Down |
| `ciR` | nx | Org Priority Up |
| `cit` | n | Org Todo Status |
| `ciT` | n | Org Todo Status |
| `cid` | n | Org Change Date |
| `;of` | n | Org Open File |
| `;ot` | n | Org Tag |
| `;oi` | n | Org Insert |
| `;oid` | n | Org Insert DEADLINE |
| `;oih` | n | Org Insert Headline |
| `;ois` | n | Org Insert SCHEDULED |
| `;oit` | n | Org Insert TODO |
| `;oi.` | n | Org Insert Time Stamp |
| `;oiT` | n | Org Inplace Insert TODO |
| `;oi,` | n | Org Insert Inactive Time Stamp |
| `;oK` | n | Org Move Up |
| `;oJ` | n | Org Move Down |
| `;o'` | n | Org Edit Source |
| `;o$` | n | Org Archive Subtree |
| `;oA` | n | Org Archive Tag |
| `;or` | n | Org Refile To |
| `;o*` | n | Org Toggle Headline |
| `;o,` | n | Org Priority |
| `;oe` | n | Org Export(Emacs) |

### 8.13 present（`sotte/presenting.vim`）  ⚠ 当前配置里已关闭

把 markdown 当幻灯片讲（当前关闭）

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_


## 9. AI 助手

对话、改代码、补全。

### 9.1 chatgpt（`jackMort/ChatGPT.nvim`）  ⚠ 当前配置里已关闭

ChatGPT.nvim：对话与代码变换

**用法**

- `;ai` 打开对话面板
- `;ae` 用指令改选区，`;ac` 补全代码
- `;ad` 生成 docstring，`;aa` 生成测试
- `;ao` 优化，`;as` 总结，`;at` 翻译，`;ag` 语法检查

| 键位 | 模式 | 说明 |
|------|------|------|
| `;fa` | n | ChatGPTActAs |
| `;ac` | n | ChatGPT CompleteCode |
| `;ai` | n | ChatGPT |
| `<S-Enter>` | ni | ChatGPT |
| `;ae` | nv | Edit with instruction |
| `;ag` | nv | Grammar Correction |
| `;at` | nv | Translate |
| `;ak` | nv | Keywords |
| `;ad` | nv | Docstring |
| `;aa` | nv | Add Tests |
| `;ao` | nv | Optimize Code |
| `;as` | nv | Summarize |
| `;af` | nv | Fix Bugs |
| `;ax` | nv | Explain Code |
| `;ar` | nv | Roxygen Edit |
| `;al` | nv | Code Readability Analysis |
| `Q` | v | Query ChatGPT Select Text |
| ` i` | n | GoTo ChatGPT Input Window |
| ` o` | n | GoTo ChatGPT Output Window |
| ` s` | n | GoTo ChatGPT Session Window |

### 9.2 claude_code（`coder/claudecode.nvim`）

在 nvim 里驱动 Claude Code CLI

**用法**

- `;aC` 开关终端，`;aF` 跳进去
- `;aS` 把选中代码发过去，`;aB` 带上当前文件
- `;aA`/`;aD` 接受/拒绝改动

| 键位 | 模式 | 说明 |
|------|------|------|
| `;aC` | n | Claude Code 打开/关闭 |
| `;aF` | n | Claude Code 聚焦终端 |
| `;aR` | n | Claude Code 挑历史会话 |
| `;aM` | n | Claude Code 选模型 |
| `;aB` | n | Claude Code 加入当前文件 |
| `;aS` | v | Claude Code 发送选中代码 |
| `;aA` | n | Claude Code 接受改动 |
| `;aD` | n | Claude Code 拒绝改动 |

### 9.3 copilot_cmp（`zbirenbaum/copilot-cmp`）

把 GitHub Copilot 接进补全列表

**用法**

- 需 copilot.vim 已登录

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_


## 10. 终端与任务

跑命令、跑脚本、跑 notebook。

### 10.1 terminal（`akinsho/toggleterm.nvim`）

内置终端（toggleterm）

**用法**

- `<A-t>` / `<C-t>` / `<C-g>` 浮窗终端
- `<C-\>` 侧边终端
- `<C-s>` 把当前行/选区送到终端

| 键位 | 模式 | 说明 |
|------|------|------|
| `<C-s>` | v | Send Select Text to First Terminal |
| `<C-s>` | n | Send Current Line to First Terminal |
| `<C-\\>` | nti | Side Terminal |
| `;ti` | nti | Terminal IPython |
| `<C-g>` | n | Float Terminal |
| `<A-t>` | n | Float Terminal |
| `<C-t>` | t | Float Terminal |

### 10.2 asynctasks（`skywind3000/asynctasks.vim`）

按项目保存常用任务（构建/测试）

**用法**

- `;qb` 构建，`;qr` 运行
- `;qg` 系列按项目/路径 grep

| 键位 | 模式 | 说明 |
|------|------|------|
| `;qb` | n | Quick Build |
| `;qr` | n | Quick Run |
| `;qg` | n | Quick Grep |
| `;qgc` | n | Quick Grep Current Path |
| `;qgp` | n | Quick Grep Project Path |
| `;qgf` | n | Quick Grep Current Path File Types |

### 10.3 ipython（`jupyter-vim/jupyter-vim`）  ⚠ 当前配置里已关闭

把代码发到 ipython 里执行

**用法**

- `;jc` 连接，`;jr` 运行当前行
- `;j.` 切到当前目录

| 键位 | 模式 | 说明 |
|------|------|------|
| `;jr` | n | Jupyter Run |
| `;j.` | n | Jupyter Change Dir to Current |
| `;jc` | n | Jupyter Connect |
| ` e` | v | Jupyter Run Visual |
| ` e` | n | Jupyter Run Current Line |

### 10.4 jupyter（`kiyoon/jupynium.nvim`）

jupynium：nvim 写 cell，浏览器里的 Jupyter 执行（当前关闭）

| 键位 | 模式 | 说明 |
|------|------|------|
| `;js` | n | JupyniumStartSync |
| `;je` | n | JupyniumExecuteSelectedCells |

### 10.5 jukit（`luk400/vim-jukit`）

在终端里跑 notebook 风格 cell

**用法**

- `;np` 转换 notebook

| 键位 | 模式 | 说明 |
|------|------|------|
| `;np` | n | Jupyter Convert |


## 11. 界面与观感

状态栏、标签、通知、滚动等。

### 11.1 bufferline（`akinsho/bufferline.nvim`）

顶部 buffer 标签栏

**用法**

- `;bn`/`;bp` 前后切换，`;bf`/`;bl` 首尾
- `;bd` 关当前，`;bD` 只留当前
- `;tc`/`;tx` 新建/关闭标签页

| 键位 | 模式 | 说明 |
|------|------|------|
| `;` | n | Goto Buffer |
| `;bn` | n | Goto Next Buffer |
| `;bp` | n | Goto Prev Buffer |
| `;bf` | n | Goto First Buffer |
| `;bl` | n | Goto Last Buffer |
| `;bd` | n | Delete Current Buffer |
| `;bD` | n | Delete All Buffer Except Current |
| `;bR` | n | Delete All Right Buffers |
| `;bL` | n | Delete All Left Buffers |
| `;bs` | n | Buffer Sorted By Whether Modified |
| `;tc` | n | Tab Create |
| `;tx` | n | Tab Close |
| `;tn` | n | Tab Next |
| `;tp` | n | Tab Previous |

### 11.2 lualine（`nvim-lualine/lualine.nvim`）

底部状态栏

**用法**

- 自动显示模式、git、LSP 状态

| 键位 | 模式 | 说明 |
|------|------|------|
| ` ` | n | Goto Window |

### 11.3 noice（`folke/noice.nvim`）  ⚠ 当前配置里已关闭

命令/消息/cmdline 的现代化显示

**用法**

- cmdline 补全弹窗也由它接管

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 11.4 notify（`rcarriga/nvim-notify`）  ⚠ 当前配置里已关闭

通知弹窗

**用法**

- 替代 echo，自动弹出

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 11.5 statuscol（`luukvbaal/statuscol.nvim`）

行号列增强（相对行号 + git 标记）

**用法**

- 自动生效

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 11.6 indent_line（`lukas-reineke/indent-blankline.nvim`）  ⚠ 当前配置里已关闭

缩进参考线

**用法**

- 自动生效

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 11.7 scroll（`karb94/neoscroll.nvim`）

平滑滚动（neoscroll）

**用法**

- `<C-d>`/`<C-u>` 平滑滚动

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 11.8 animate（`echasnovski/mini.animate`）  ⚠ 当前配置里已关闭

窗口/滚动动画

**用法**

- 自动生效

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 11.9 file_symbols（`hedyhli/outline.nvim`）

符号大纲（outline.nvim）

**用法**

- `;tl` 打开符号树

| 键位 | 模式 | 说明 |
|------|------|------|
| `;tl` | n | Tag List |

### 11.10 aerial（`stevearc/aerial.nvim`）  ⚠ 当前配置里已关闭

另一个符号大纲（与 outline/vista 三选一）

**用法**

- `;tl` 也注册了同一个键，见冲突表

| 键位 | 模式 | 说明 |
|------|------|------|
| `;tl` | n | Tag List |

### 11.11 vista（`liuchengxu/vista.vim`）

符号浏览（vista.vim）

**用法**

- `;tl` 打开，`;tr` 刷新

| 键位 | 模式 | 说明 |
|------|------|------|
| `;tl` | n | Tag List |
| `;tr` | n | Tag List Refresh |

### 11.12 colorizer（`norcalli/nvim-colorizer.lua`）

颜色值就地显示色块

**用法**

- `#ff0000` 旁自动出现色块

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 11.13 colortils（`max397574/colortils.nvim`）

取色/调色板

**用法**

- `;cp` 取色器，`;cn` 新建颜色
- `;cs` 选 CSS 颜色，`;cg` 双色渐变

| 键位 | 模式 | 说明 |
|------|------|------|
| `;cn` | n | Color New |
| `;cp` | n | Color Picker |
| `;cs` | n | Color Select(CSS) |
| `;cg` | n | Color Gradient 2 Colors |

### 11.14 todo_comments（`folke/todo-comments.nvim`）

TODO/FIXME 高亮与列表

**用法**

- `;tt` 打开 TODO 列表

| 键位 | 模式 | 说明 |
|------|------|------|
| `;tt` | n | Toggle TODO List |

### 11.15 ultra_fold（`kevinhwang91/nvim-ufo`）

基于 LSP/treesitter 的折叠

**用法**

- `zR`/`zM` 折叠全部，浮窗预览折叠内容

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 11.16 better_fold（`scr1pt0r/crease.vim`）  ⚠ 当前配置里已关闭

折叠体验增强（crease.vim）

**用法**

- 折叠区左边显示层级提示

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 11.17 python_fold（`eddiebergman/nvim-treesitter-pyfold`）  ⚠ 当前配置里已关闭

Python 专用折叠（按函数/类）

**用法**

- py 文件自动生效

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_


## 12. 语言专用

写这些语言时才会加载的部分。

### 12.1 vimtex（`lervag/vimtex`）

LaTeX 写作：编译、反向搜索、目录

**用法**

- 用 vimtex 默认映射（`\ll` 编译、`\lv` 查看）或 `:VimtexCompile`

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 12.2 hjson（`hjson/vim-hjson`）

Hjson 语法高亮

**用法**

- 自动

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 12.3 json5（`GutenYe/json5.vim`）

JSON5 语法高亮

**用法**

- 自动

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 12.4 pretty_print_json（`tpope/vim-jdaddy`）

JSON 格式化（jdaddy）

**用法**

- `:FormatJSON`

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 12.5 specs（`cxwx/specs.nvim`）

specs 语法辅助（当前关闭）

| 键位 | 模式 | 说明 |
|------|------|------|
| `  ` | n | Blink Cursor |


## 13. 杂项小工具

偶尔用得上。

### 13.1 calendar（`itchyny/calendar.vim`）  ⚠ 当前配置里已关闭

日历

**用法**

- `;oC` 打开日历

| 键位 | 模式 | 说明 |
|------|------|------|
| `;oC` | n | Calendar |

### 13.2 translate（`voldikss/vim-translator`）

划词翻译

**用法**

- `;tw` 翻译光标词/选区

| 键位 | 模式 | 说明 |
|------|------|------|
| `;tw` | n | Translate Current Word. |
| `;tw` | v | Translate Current Vision Word. |

### 13.3 speed_date（`tpope/vim-speeddating`）

日期增减（配合 `<C-a>/<C-x>`）

**用法**

- 日期上按 `<C-a>` 加一天

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 13.5 firenvim（`glacambre/firenvim`）  ⚠ 当前配置里已关闭

把浏览器 textarea 变成 nvim（当前关闭）

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_

### 13.6 emacs_commandline（`houtsnip/vim-emacscommandline`）

命令行里用 emacs 键位

**用法**

- cmdline 里 `<C-a>`/`<C-e>` 等

_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_


## 14. 基础依赖与主题

不是给人按的功能，但缺了会报错；主题可随时换。

| 模块 | 插件 | 类型 |
|------|------|------|
| `auto_select` | `gcmt/wildfire.vim` | 其他 |
| `gruvbox_material` | `sainnhe/gruvbox-material` | 主题 |
| `material` | `marko-cerovac/material.nvim` | 主题 |
| `md_bullets` | `cstsunfu/md-bullets.nvim` | 其他 |
| `non_latin_input` | `rlue/vim-barbaric` | 其他 |
| `nord` | `shaunsingh/nord.nvim` | 主题 |
| `nui` | `MunifTanjim/nui.nvim` | 基础依赖 |
| `onedark` | `navarasu/onedark.nvim` | 主题 |
| `onedarkpro` | `olimorris/onedarkpro.nvim` | 主题 |
| `org_bullets` | `akinsho/org-bullets.nvim` | 其他 |
| `plenary` | `nvim-lua/plenary.nvim` | 基础依赖 |
| `popup` | `nvim-lua/popup.nvim` | 基础依赖 |
| `repeat` | `tpope/vim-repeat` | 其他 |
| `rose_pine` | `rose-pine/neovim` | 主题 |
| `snippets` | `cstsunfu/vim-snippets` | 其他 |
| `ultisnips` | `SirVer/ultisnips` | 其他 |
| `vscode_theme` | `Mofiqul/vscode.nvim` | 主题 |
| `web_devicons` | `nvim-tree/nvim-web-devicons` | 基础依赖 |


## 已知键位冲突

同一键位被多个插件注册时，谁生效取决于加载顺序（配置启动时 `mapping.lua` 也会 warn）。下表是实测出来的，按需改掉。

| 键位 | 冲突双方 | 建议 |
|------|----------|------|
| `;oa` | Obsidian Today ↔ Org Agenda | 两个都是「今天」入口，建议把 org 的挪到 `;oA` |
| `;oc` | ObsidianCommand ↔ Org Capture | obsidian_bridge 已关闭，实际只剩 Org Capture |
| `;sn` | Next Diagnostic ↔ Prev Diagnostic(coc) | coc 与 builtin lsp 两套诊断键位语义相反，按当前生效的那套用 |
| `;sp` | Save Project ↔ Prev Diagnostic(coc) | 同上 |
| `gR` | Glance References ↔ Lsp Rename(navigator) | 想看重命名结果用 `:Lspsaga rename` |
| `;tl` | Tag List ×3（aerial / vista / outline） | 三个大纲插件抢同一个键，只留一个 |
| `;gi` | Gitsigns toggle ↔ neogit 里同名注册 | neogit.lua 里那条疑似复制粘贴遗留 |


## 其他常用操作（不属于某个插件）

| 操作 | 说明 |
|------|------|
| `;?` / `:Manual` | 打开这份手册 |
| `;` + 停住 | which-key 显示当前上下文可用键位 |
| `:Telescope keymaps` | 模糊搜索全部键位 |
| `:Lazy` | 插件管理：更新、清理、看加载状态 |
| `:checkhealth` | 环境体检：LSP、provider、clipboard 等 |
| `:Mason` | 安装/升级 LSP 与格式化工具 |
| `:TSUpdate` | 升级 treesitter 解析器 |
