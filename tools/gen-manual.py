#!/usr/bin/env python3
"""生成 MANUAL.md（功能手册）：按功能领域组织，正文含说明 + 用法 + 键位表。

数据来源：
  - lua/core/plugins.lua   → 每个模块是否启用（enabled = true/false）
  - lua/configure/*.lua    → 插件仓库、mappings.register 的键位、vim.keymap.set 的 desc
  - 本文件内的 SECTIONS / INFO → 章节划分与说明（手写部分）

用法：
  python3 tools/gen-manual.py            # 写入 MANUAL.md
  python3 tools/gen-manual.py out.md
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY_LABEL = {"<leader>": ";", "<localleader>": " "}

# ---------------------------------------------------------------- 章节 & 说明
# (章节标题, 本章一句话, [(模块, 一句话说明, [用法要点...]) ...])
# 用法里的键位都已对着 lua/configure/*.lua 的实际注册核对过，别凭印象改。
SECTIONS = [
    ("开工与收尾", "打开、存会话、收窗、退出这几步的主干路径。", [
        ("dashboard", "启动页（dashboard-nvim）：最近的占位页", ["`;f;s` 打开 Startify 页"]),
        ("session", "把当前窗口布局 + 打开的文件存成一份会话", ["`;sk` 保存当前会话", "`;sL` 列出会话", "`;sd` 删除会话"]),
        ("session_auto", "按目录自动保存/恢复会话（persistence.nvim）", ["`;sl` 按目录加载上次的会话"]),
        ("zen_mode", "禅模式：只留当前 buffer，隐藏各种栏", ["`;to` 切换"]),
        ("which_key", "按键提示（which-key）：按前缀后弹出可选项", ["按 `;` 或 `g` 后停住即出现分组", "再按一次退一层"]),
    ]),
    ("文件与目录", "找文件、浏览目录、钉住常用文件。", [
        ("telescope", "模糊查找全家桶", ["`;ff` 找文件，`;fb` 缓冲区，`;fr` 最近", "`;fg` 光标词全文搜索，`;fl` 按行搜", "`;fB` 文件浏览器，`;fq` 命令历史查询", "`;fw`/`;fj` 在 wiki/obsidian 里找"]),
        ("nvim_tree", "侧边文件树", ["`;ft` 打开/关闭", "`;f.` 定位到当前文件"]),
        ("oil", "把目录当缓冲区直接改（重命名/移动/新建都在 buffer 里）", ["`-` 打开当前文件所在目录", "改文件名后 `:w` 即生效"]),
        ("harpoon", "把几个常用文件钉住，一键来回跳", ["`;P` 钉住当前文件", "`;i` 打开钉住的列表"]),
        ("bbye", "删 buffer 但保留窗口布局", ["用 `:Bdelete` 代替 `:bd`，窗口不乱"]),
        ("remote", "用 scp/rsync 编辑远端文件（mirror.vim）", ["`;re` 远端编辑，`;rc` 配置镜像"]),
    ]),
    ("搜索与替换", "跨文件搜索、批量改、命中高亮。", [
        ("spectre", "项目级批量替换（带预览面板，逐条确认）", ["`;sr` 打开替换面板"]),
        ("ctrlsf", "另一个全文搜索后端，适合大项目", ["`;sf` 搜光标下的词"]),
        ("hlslens", "搜索命中计数提示", ["`n`/`N` 时右下角显示 `3/17`", "无需额外按键"]),
        ("illuminate", "光标词 + 同名引用高亮", ["光标停 120ms 自动出现，不用按键"]),
        ("easyjump", "中文友好的快速跳转（pounce-zh）", ["`;<space>` 或 `s` 进入跳转，输入目标词首字母", "`<C-f>` 同效"]),
    ]),
    ("编辑增强", "日常增删改的提效件。无注册键位的用插件默认映射。", [
        ("surround", "增删改包围符（vim-surround 默认映射）", ["`ysiw'` 给词加引号", "`cs'\"` 单引号换双引号", "`ds'` 删引号", "可视模式 `S'` 包住选区"]),
        ("nerd_commenter", "注释开关", ["`;cc` 注释当前行/选区", "`;cu` 取消注释", "`;cA` 行尾追加注释", "`;cx` 切换注释格式"]),
        ("auto_pairs", "自动补全括号引号", ["输入 `(` 自动补 `)`"]),
        ("better_escape", "快速退出插入模式", ["`jk` 连按退出插入模式"]),
        ("multiple_cursor", "多光标（vim-visual-multi 默认映射）", ["`<C-n>` 选中下一个同名词并加光标", "`<C-Down>` 竖向加光标"]),
        ("boole", "数字/日期/布尔值增减（dial.nvim，走默认 `<C-a>/<C-x>`）", ["`<C-a>`/`<C-x>` 支持布尔、日期、星期、列表项"]),
        ("undotree", "撤销树：可视化的历史分支", ["`;ht` 打开面板，来回切任意历史状态"]),
        ("linediff", "对两块选区做行级 diff", ["可视模式各选一段后执行 `:Linediff`"]),
        ("syntax_tree_surfer", "按语法树跳转/选中节点", ["插件的默认映射（选中父节点/子节点/交换）"]),
        ("ts_text_object", "按语法树选择文本对象", ["`vaf`/`vif` 选函数，`vac` 选类"]),
        ("high_str", "高亮光标所在字符串", ["选中后同名列一起高亮"]),
        ("accelerate_jk", "长按 j/k 时滚动加速（faster.nvim）", ["长按 `j`/`k`"]),
    ]),
    ("补全与 LSP", "语义补全、跳转、诊断、重命名。两套客户端并存：coc 与 builtin LSP。", [
        ("nvim_cmp", "补全引擎（nvim-cmp）", ["插入模式直接出候选，`<C-n>/<C-p>` 上下选", "`<CR>` 确认；`<Tab>` 交给 cmp 处理"]),
        ("coc", "coc.nvim：自带补全 + LSP 客户端", ["`gd/gr/gi/gD` 跳转，`K` 悬浮文档", "`;rn` 重命名，`;qf` 修掉当前错误", "`;sn`/`;sp` 下/上一条诊断，`;=` 格式化", "`:CocConfig` 改配置"]),
        ("navigator", "navigator/lspsaga：浮动窗看定义、重命名、代码操作", ["`gp` 偷看定义，`gR` 重命名，`ga` 代码操作", "`gf` 找定义，`gF` 跳到文件"]),
        ("glance", "用侧栏看定义/引用列表", ["`gG` 定义，`gR` 引用，`gY` 类型定义，`gM` 实现"]),
        ("trouble", "把诊断/引用/符号收进可操作列表", ["`;lt` 总开关，`;ld` 当前文件诊断", "`;lq` quickfix，`;lw` 工作区，`;ll` location list"]),
        ("null_ls", "轻量 LSP 源（none-ls）：补格式化与 lint", ["随文件类型自动挂上，无按键"]),
        ("mason", "LSP / 格式化工具安装器", ["`:Mason` 图形化安装"]),
        ("mason_install", "声明式安装清单，换机器自动补齐", ["`:MasonToolsInstall` 按清单装"]),
        ("formatter", "保存时格式化（conform.nvim）", ["`;=` 手动格式化当前 buffer（可视模式作用于选区）"]),
        ("prettier", "前端/JSON/Markdown 的 prettier 格式化", ["保存时按文件类型触发"]),
        ("lsp_signature", "函数签名提示", ["插入模式敲 `(` 时浮窗显示参数"]),
        ("lsp_status", "LSP 进度提示（fidget）", ["右下角显示索引进度"]),
        ("lsp_icon", "补全列表图标（lspkind）", ["自动生效"]),
        ("quick_fix", "better-quickfix：美化并增强 quickfix 窗口", ["`:copen` 后用 `p` 预览、`<C-n>` 过滤"]),
        ("tree_sitter", "语法解析基础（高亮/折叠/文本对象都依赖）", ["`:TSInstall <lang>` 装语言解析器", "`:TSUpdate` 升级"]),
    ]),
    ("Git", "提交、看 diff、逐行追溯。", [
        ("gitsigns", "行内 git 标记与 hunk 操作（hunk 映射在本配置里被注释掉了）", ["`;gi` 开关行内标记", "`]c`/`[c` 跳 hunk", "hunk 暂存/预览用 `:Gitsigns` 子命令，或去 lua/configure/gitsigns.lua 里取消注释"]),
        ("fugitive", "完整的 git 命令入口", ["`;gs` 状态，`;gd` diff，`;gb` blame", "`;gc` 提交列表，`;gl`/`;gL` 当前文件/全仓 log", "`;ga` add，`;gC` checkout，`;gm` move"]),
        ("neogit", "Magit 风格的 git 面板", ["本配置里只注册了 `;gi`（与 gitsigns 重名，见文末冲突表）", "`:Neogit` 直接打开面板"]),
        ("diffview", "并排 diff / 文件历史浏览器", ["`;gv` 看未提交改动", "`;gh` 看当前文件历史"]),
        ("lazygit", "在 nvim 里开 lazygit", ["`:LazyGit`"]),
    ]),
    ("调试", "断点、单步、变量面板。", [
        ("dap_ui", "调试器 UI（dap-ui）：变量、栈、断点、REPL", ["`;dc` 继续运行，`;dC` 清断点", "`;da` 高级调试菜单，`;daw` 条件断点", "`;dq` 结束调试（等同 `<F2>`）", "`<F4>` 清断点，`<F5>` 继续，`<F6>` 回退"]),
        ("dap_python", "Python 适配（debugpy）", ["Python 文件里直接 `;dc` 起调"]),
        ("neogen", "生成函数/类的文档注释骨架", ["`;gn` 生成 docstring"]),
    ]),
    ("Markdown 与笔记", "写文档、写笔记、预览。", [
        ("markdown", "Markdown 基础支持：折叠、隐藏语法符号、目录、勾选框", ["`;mp` 浏览器预览（见下条）", "`ge` 跟随链接", "`:GenTocGFM` 生成目录"]),
        ("markdown_preview", "浏览器实时预览（markdown-preview.nvim）", ["`;mp` 开/关，端口固定 `127.0.0.1:8888`，页面 `/page/<bufnr>`", "按完会弹一行提示给出 URL；浏览器没自动弹就手动打开", "非 markdown buffer 上按会直接提示「预览不生效」", "样式取自 `lua/util/markdown.css`"]),
        ("glow", "终端内预览（需要外部 `glow` 二进制）", ["`;mt` 在浮窗里渲染当前文件"]),
        ("markdown_code_edit", "在 markdown 代码块里按语言另开 buffer 编辑", ["光标进代码块按 `;ce`"]),
        ("table_mode", "表格自动对齐", ["`;tm` 开关表格模式", "`;tfe` 求值表格里的公式"]),
        ("headlines", "给 Markdown 标题加背景条", ["自动生效"]),
        ("nabla", "直接显示 LaTeX 公式渲染结果", ["`<space>f` 在公式上触发"]),
        ("clipboard_images", "粘贴剪贴板图片自动存盘并插入链接", ["插入模式 `<space>p`"]),
        ("obsidian", "Obsidian vault：双链、搜索、每日笔记", ["`;on` 新建草稿，`;fo` 搜索", "`;oa` 今日笔记，`;od` 每日列表"]),
        ("obsidian_bridge", "备用：借 Obsidian 的 Local REST API 读写 vault（当前关闭）", ["需在 Obsidian 里装插件并配 key"]),
        ("vimwiki", "vimwiki：轻量个人 wiki（与 obsidian 并存，注意键位）", ["`;O` 打开 wiki", "`;o;` 新建笔记"]),
        ("orgmode", "org 模式：agenda、capture、clock", ["`;oa` agenda，`;oc` capture", "`;ox` clock 菜单，`;oxi`/`;oxo` 打卡上下班", "`cit`/`ciT` 切 TODO 状态，`cir`/`ciR` 调优先级"]),
        ("present", "把 markdown 当幻灯片讲（当前关闭）", []),
    ]),
    ("AI 助手", "对话、改代码、补全。", [
        ("chatgpt", "ChatGPT.nvim：对话与代码变换", ["`;ai` 打开对话面板", "`;ae` 用指令改选区，`;ac` 补全代码", "`;ad` 生成 docstring，`;aa` 生成测试", "`;ao` 优化，`;as` 总结，`;at` 翻译，`;ag` 语法检查"]),
        ("claude_code", "在 nvim 里驱动 Claude Code CLI", ["`;aC` 开关终端，`;aF` 跳进去", "`;aS` 把选中代码发过去，`;aB` 带上当前文件", "`;aA`/`;aD` 接受/拒绝改动"]),
        ("copilot_cmp", "把 GitHub Copilot 接进补全列表", ["需 copilot.vim 已登录"]),
    ]),
    ("终端与任务", "跑命令、跑脚本、跑 notebook。", [
        ("terminal", "内置终端（toggleterm）", ["`<A-t>` / `<C-t>` / `<C-g>` 浮窗终端", "`<C-\\>` 侧边终端", "`<C-s>` 把当前行/选区送到终端"]),
        ("asynctasks", "按项目保存常用任务（构建/测试）", ["`;qb` 构建，`;qr` 运行", "`;qg` 系列按项目/路径 grep"]),
        ("ipython", "把代码发到 ipython 里执行", ["`;jc` 连接，`;jr` 运行当前行", "`;j.` 切到当前目录"]),
        ("jupyter", "jupynium：nvim 写 cell，浏览器里的 Jupyter 执行（当前关闭）", []),
        ("jukit", "在终端里跑 notebook 风格 cell", ["`;np` 转换 notebook"]),
    ]),
    ("界面与观感", "状态栏、标签、通知、滚动等。", [
        ("bufferline", "顶部 buffer 标签栏", ["`;bn`/`;bp` 前后切换，`;bf`/`;bl` 首尾", "`;bd` 关当前，`;bD` 只留当前", "`;tc`/`;tx` 新建/关闭标签页"]),
        ("lualine", "底部状态栏", ["自动显示模式、git、LSP 状态"]),
        ("noice", "命令/消息/cmdline 的现代化显示", ["cmdline 补全弹窗也由它接管"]),
        ("notify", "通知弹窗", ["替代 echo，自动弹出"]),
        ("statuscol", "行号列增强（相对行号 + git 标记）", ["自动生效"]),
        ("indent_line", "缩进参考线", ["自动生效"]),
        ("scroll", "平滑滚动（neoscroll）", ["`<C-d>`/`<C-u>` 平滑滚动"]),
        ("animate", "窗口/滚动动画", ["自动生效"]),
        ("file_symbols", "符号大纲（outline.nvim）", ["`;tl` 打开符号树"]),
        ("aerial", "另一个符号大纲（与 outline/vista 三选一）", ["`;tl` 也注册了同一个键，见冲突表"]),
        ("vista", "符号浏览（vista.vim）", ["`;tl` 打开，`;tr` 刷新"]),
        ("colorizer", "颜色值就地显示色块", ["`#ff0000` 旁自动出现色块"]),
        ("colortils", "取色/调色板", ["`;cp` 取色器，`;cn` 新建颜色", "`;cs` 选 CSS 颜色，`;cg` 双色渐变"]),
        ("todo_comments", "TODO/FIXME 高亮与列表", ["`;tt` 打开 TODO 列表"]),
        ("ultra_fold", "基于 LSP/treesitter 的折叠", ["`zR`/`zM` 折叠全部，浮窗预览折叠内容"]),
        ("better_fold", "折叠体验增强（crease.vim）", ["折叠区左边显示层级提示"]),
        ("python_fold", "Python 专用折叠（按函数/类）", ["py 文件自动生效"]),
    ]),
    ("语言专用", "写这些语言时才会加载的部分。", [
        ("vimtex", "LaTeX 写作：编译、反向搜索、目录", ["用 vimtex 默认映射（`\ll` 编译、`\lv` 查看）或 `:VimtexCompile`"]),
        ("hjson", "Hjson 语法高亮", ["自动"]),
        ("json5", "JSON5 语法高亮", ["自动"]),
        ("pretty_print_json", "JSON 格式化（jdaddy）", ["`:FormatJSON`"]),
        ("specs", "specs 语法辅助（当前关闭）", []),
    ]),
    ("杂项小工具", "偶尔用得上。", [
        ("calendar", "日历", ["`;oC` 打开日历"]),
        ("translate", "划词翻译", ["`;tw` 翻译光标词/选区"]),
        ("speed_date", "日期增减（配合 `<C-a>/<C-x>`）", ["日期上按 `<C-a>` 加一天"]),
        ("pomodoro", "番茄钟（hack/pomodoro）", ["`:PomodoroStart` 开始，状态显示在状态栏"]),
        ("firenvim", "把浏览器 textarea 变成 nvim（当前关闭）", []),
        ("emacs_commandline", "命令行里用 emacs 键位", ["cmdline 里 `<C-a>`/`<C-e>` 等"]),
    ]),
]

# 已知的同键位重复注册（配置启动时 mapping.lua 也会 warn）
CONFLICTS = [
    ("`;oa`", "Obsidian Today ↔ Org Agenda", "两个都是「今天」入口，建议把 org 的挪到 `;oA`"),
    ("`;oc`", "ObsidianCommand ↔ Org Capture", "obsidian_bridge 已关闭，实际只剩 Org Capture"),
    ("`;sn`", "Next Diagnostic ↔ Prev Diagnostic(coc)", "coc 与 builtin lsp 两套诊断键位语义相反，按当前生效的那套用"),
    ("`;sp`", "Save Project ↔ Prev Diagnostic(coc)", "同上"),
    ("`gR`", "Glance References ↔ Lsp Rename(navigator)", "想看重命名结果用 `:Lspsaga rename`"),
    ("`;tl`", "Tag List ×3（aerial / vista / outline）", "三个大纲插件抢同一个键，只留一个"),
    ("`;gi`", "Gitsigns toggle ↔ neogit 里同名注册", "neogit.lua 里那条疑似复制粘贴遗留"),
]

# 不在 SECTIONS 里的模块（基础依赖 / 主题）归到这一章
FALLBACK_SECTION = ("基础依赖与主题", "不是给人按的功能，但缺了会报错；主题可随时换。", [])

THEMES = {
    "gruvbox_material", "material", "nord", "onedark", "onedarkpro",
    "rose_pine", "vscode_theme",
}
DEPS = {"plenary", "popup", "nui", "web_devicons", "lsp_icon"}


def parse_enabled():
    p = os.path.join(ROOT, "lua", "core", "plugins.lua")
    text = open(p, encoding="utf-8").read() if os.path.exists(p) else ""
    return {m.group(1): m.group(2) == "true"
            for m in re.finditer(r'\["([a-z0-9_]+)"\]\s*=\s*\{\s*enabled\s*=\s*(true|false)', text)}


def find_blocks(text):
    out = []
    for m in re.finditer(r"register\(\{", text):
        i = m.end() - 1
        depth = 0
        in_str = None
        esc = False
        for j in range(i, len(text)):
            ch = text[j]
            if in_str:
                if esc:
                    esc = False
                elif ch == "\\":
                    esc = True
                elif ch == in_str:
                    in_str = None
                continue
            if ch in "\"'":
                in_str = ch
                continue
            if ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0:
                    out.append(text[i + 1:j])
                    break
    return out


def grab(block, field):
    m = re.search(rf'\b{field}\s*=\s*("(?:[^"\\]|\\.)*"|\{{[^}}]*\}})', block)
    return m.group(1) if m else None


def grab_desc(block):
    """short_desc 可能是字符串，也可能是 string.format(%-15s, "...") .. "F2" 这类拼接。"""
    m = re.search(r"short_desc\s*=\s*", block)
    if not m:
        return None
    rest = block[m.end():]
    stop = re.search(r"\n\s{0,12}\w+\s*=", rest)
    chunk = rest[:stop.start()] if stop else rest
    parts = re.findall(r'"((?:[^"\\]|\\.)*)"', chunk)
    parts = [p for p in parts if not re.search(r"%[-0-9.]*[sd]", p)]
    parts = [p.strip() for p in parts if p.strip()]
    return " ".join(parts) if parts else None


def parse_keymap_set(text):
    """抽 `vim.keymap.set(mode, lhs, ..., { desc = "..." })`。
    用切片而不是正则追平括号：handler 里常有嵌套括号，正则很容易失配。"""
    out = []
    for m in re.finditer(r"vim\.keymap\.set\(\s*[\"']([\w]+)[\"']\s*,\s*[\"']([^\"']+)[\"']", text):
        chunk = text[m.end():m.end() + 400]
        d = re.search(r"desc\s*=\s*[\"']([^\"']+)[\"']", chunk)
        if d:
            out.append((m.group(2), m.group(1), d.group(1)))
    return out


def parse_mappings(text):
    recs = []
    for block in find_blocks(text):
        raw_key, desc = grab(block, "key"), grab_desc(block)
        if not raw_key or not desc:
            continue
        keys = re.findall(r'"((?:[^"\\]|\\.)*)"', raw_key)
        if not keys:
            continue
        label = "".join(KEY_LABEL.get(k, k) for k in keys)
        mode = grab(block, "mode")
        mode = "".join(re.findall(r'"([^"]*)"', mode)) if mode else "n"
        recs.append((label, mode, desc))
    # vim.keymap.set 的 desc 也算进来
    recs.extend(parse_keymap_set(text))
    return recs


def plugin_repo(text):
    m = re.search(r'"([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)"', text)
    return m.group(1) if m else ""


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "MANUAL.md")
    enabled = parse_enabled()

    mods = {}
    cfg_dir = os.path.join(ROOT, "lua", "configure")
    for fn in sorted(os.listdir(cfg_dir)):
        if not fn.endswith(".lua"):
            continue
        mod = fn[:-4]
        text = open(os.path.join(cfg_dir, fn), encoding="utf-8", errors="ignore").read()
        mods[mod] = {
            "repo": plugin_repo(text),
            "maps": parse_mappings(text),
            "enabled": enabled.get(mod, True),
        }

    used = set()
    lines = []
    lines.append("# nvim 配置使用手册\n")
    lines.append("> 由 `tools/gen-manual.py` 生成：功能说明来自本脚本内维护的清单，键位表从 `lua/configure/*.lua` 解析。")
    lines.append("> 改完配置重跑脚本即可；**不要手改本文件**。\n")
    lines.append("在编辑器里按 `;?` 或执行 `:Manual` 可直接打开这份手册。\n")

    # ---- 目录
    lines.append("## 目录\n")
    for idx, (title, _, items) in enumerate(SECTIONS, 1):
        lines.append(f"- **{idx}. {title}**")
        for jdx, (mod, desc, _) in enumerate(items, 1):
            if mod not in mods:
                continue
            if mod in used:
                continue
            lines.append(f"    - {idx}.{jdx} {mod} — {desc}")
    fallback = [(m, "基础依赖 / 主题") for m in sorted(mods) if m not in used and m not in {x[0] for s in SECTIONS for x in s[2]}]
    if fallback:
        lines.append(f"- **{len(SECTIONS) + 1}. {FALLBACK_SECTION[0]}**")
    lines.append("")

    # ---- 正文
    for idx, (title, intro, items) in enumerate(SECTIONS, 1):
        lines.append(f"\n## {idx}. {title}\n")
        if intro:
            lines.append(intro + "\n")
        for jdx, (mod, desc, usage) in enumerate(items, 1):
            if mod not in mods or mod in used:
                continue
            info = mods[mod]
            used.add(mod)
            flag = "" if info["enabled"] else "  ⚠ 当前配置里已关闭"
            repo = f"（`{info['repo']}`）" if info["repo"] else ""
            lines.append(f"### {idx}.{jdx} {mod}{repo}{flag}\n")
            lines.append(desc + "\n")
            if usage:
                lines.append("**用法**\n")
                for u in usage:
                    lines.append(f"- {u}")
                lines.append("")
            maps = info["maps"]
            if maps:
                seen = set()
                rows = []
                for k, mode, d in maps:
                    if (k, mode) in seen:
                        continue
                    seen.add((k, mode))
                    rows.append(f"| `{k}` | {mode} | {d} |")
                if rows:
                    lines.append("| 键位 | 模式 | 说明 |")
                    lines.append("|------|------|------|")
                    lines.extend(rows)
                    lines.append("")
            else:
                lines.append("_本模块没有注册键位：用插件默认映射，或按上面「用法」里的命令操作。_\n")

    left = [m for m in sorted(mods) if m not in used]
    if left:
        idx = len(SECTIONS) + 1
        lines.append(f"\n## {idx}. {FALLBACK_SECTION[0]}\n")
        lines.append(FALLBACK_SECTION[1] + "\n")
        lines.append("| 模块 | 插件 | 类型 |")
        lines.append("|------|------|------|")
        for m in left:
            kind = "主题" if m in THEMES else ("基础依赖" if m in DEPS else "其他")
            lines.append(f"| `{m}` | `{mods[m]['repo']}` | {kind} |")
        lines.append("")

    lines.append("\n## 已知键位冲突\n")
    lines.append("同一键位被多个插件注册时，谁生效取决于加载顺序（配置启动时 `mapping.lua` 也会 warn）。下表是实测出来的，按需改掉。\n")
    lines.append("| 键位 | 冲突双方 | 建议 |")
    lines.append("|------|----------|------|")
    for k, who, advice in CONFLICTS:
        lines.append(f"| {k} | {who} | {advice} |")
    lines.append("")

    lines.append("\n## 其他常用操作（不属于某个插件）\n")
    lines.append("| 操作 | 说明 |")
    lines.append("|------|------|")
    lines.append("| `;?` / `:Manual` | 打开这份手册 |")
    lines.append("| `;` + 停住 | which-key 显示当前上下文可用键位 |")
    lines.append("| `:Telescope keymaps` | 模糊搜索全部键位 |")
    lines.append("| `:Lazy` | 插件管理：更新、清理、看加载状态 |")
    lines.append("| `:checkhealth` | 环境体检：LSP、provider、clipboard 等 |")
    lines.append("| `:Mason` | 安装/升级 LSP 与格式化工具 |")
    lines.append("| `:TSUpdate` | 升级 treesitter 解析器 |")
    lines.append("")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"已写入 {out_path}: {sum(1 for l in lines if l.startswith('### '))} 个小节, "
          f"{len(mods)} 个模块, {len(left)} 个归入基础/主题")


if __name__ == "__main__":
    main()
