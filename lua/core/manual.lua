-- 手册查看器：`:Manual` 或 `;?` 打开 MANUAL.md
--
-- 设计取舍：
--   * 不用 markdown-preview（要浏览器、要 node），这里要的是「随时按一下就能查」；
--   * 手册里键位表很长，浮窗能盖住代码、关掉即走，比开新 tab 轻；
--   * 目录行回车直接跳到对应小节（手册的目录是 `- 1.1 dashboard — ...` 这种格式）。
local M = {}

local function manual_path()
    -- 配置根以 init.lua 里校正过的 vim.g.CONFIG 为准（它按本文件所在仓库推导）；
    -- 兜底用 stdpath("config")，再兜底用本模块自身位置。
    local root = (type(vim.g.CONFIG) == "string" and vim.g.CONFIG ~= "") and vim.g.CONFIG or nil
    if root and vim.fn.filereadable(root .. "/MANUAL.md") == 1 then
        return root .. "/MANUAL.md"
    end
    local src = debug.getinfo(1, "S").source:sub(2)
    local mod_root = src:match("^(.*)/lua/core/manual%.lua$")
    if mod_root and vim.fn.filereadable(mod_root .. "/MANUAL.md") == 1 then
        return mod_root .. "/MANUAL.md"
    end
    local cfg = vim.fn.stdpath("config")
    return cfg .. "/MANUAL.md"
end

-- 目录行 → 目标标题
--   "- 1.2 session — 会话管理"            → "### 1.2 session"
--   "- **4. 编辑增强**"                    → "## 4. 编辑增强"
local function jump_target(line)
    local sub = line:match("^%s*%-%s*(%d+%.%d+)%s")
    if sub then
        return "^### " .. vim.fn.escape(sub, ".") .. " "
    end
    local sec = line:match("^%s*%-%s*%*%*(%d+)%.%s")
    if sec then
        -- Vim 正则里转义点号用 `\.`（不是 Lua 的 `%.`）
        return "^## " .. vim.fn.escape(sec, ".") .. "\\. "
    end
    return nil
end

local function jump_to_heading()
    local line = vim.api.nvim_get_current_line()
    local pat = jump_target(line)
    if not pat then
        vim.notify("这一行不是目录项", vim.log.levels.INFO)
        return
    end
    local save = vim.fn.winsaveview()
    vim.cmd("normal! gg")
    local ok = vim.fn.search(pat, "W")
    if ok == 0 then
        vim.fn.winrestview(save)
        vim.notify("找不到对应小节：" .. pat, vim.log.levels.WARN)
    else
        vim.cmd("normal! zz")
    end
end

local function set_buffer(buf)
    vim.bo[buf].buftype = "nofile"
    vim.bo[buf].bufhidden = "wipe"
    vim.bo[buf].swapfile = false
    vim.bo[buf].modifiable = false
    vim.bo[buf].filetype = "markdown"
    vim.bo[buf].syntax = "markdown"
    vim.cmd("setlocal wrap linebreak nolist nonumber norelativenumber signcolumn=no conceallevel=0")
end

local function bind(buf)
    local function map(lhs, fn, desc)
        vim.keymap.set("n", lhs, fn, { buffer = buf, silent = true, nowait = true, desc = desc })
    end
    map("q", function() vim.api.nvim_win_close(0, true) end, "关闭手册")
    map("<Esc>", function() vim.api.nvim_win_close(0, true) end, "关闭手册")
    map("<CR>", jump_to_heading, "跳到目录对应小节")
    map("gO", function() vim.cmd("normal! gg") end, "回目录")
end

function M.open()
    local path = manual_path()
    if vim.fn.filereadable(path) == 0 then
        vim.notify("找不到手册：" .. path .. "\n先跑 python3 tools/gen-manual.py", vim.log.levels.ERROR)
        return
    end
    local lines = vim.fn.readfile(path)
    local buf = vim.api.nvim_create_buf(false, true)
    vim.api.nvim_buf_set_lines(buf, 0, -1, false, lines)
    vim.api.nvim_buf_set_name(buf, "MANUAL.md")
    set_buffer(buf)
    bind(buf)

    local width = math.min(vim.o.columns - 6, 118)
    local height = math.min(vim.o.lines - 4, math.max(20, #lines))
    local row = math.floor((vim.o.lines - height) / 2)
    local col = math.floor((vim.o.columns - width) / 2)
    local ok, win = pcall(vim.api.nvim_open_win, buf, true, {
        relative = "editor",
        width = width,
        height = height,
        row = row,
        col = col,
        style = "minimal",
        border = "rounded",
        title = " 手册（回车跳转 · q 关闭） ",
        title_pos = "center",
    })
    if not ok then
        -- 极简/headless 环境开不了浮窗，退回普通分屏
        vim.api.nvim_win_set_buf(0, buf)
        return
    end
    vim.api.nvim_win_call(win, function()
        vim.wo.winblend = 0
        vim.wo.cursorline = true
        vim.wo.scrolloff = 6
    end)
end

function M.setup()
    vim.api.nvim_create_user_command("Manual", function()
        M.open()
    end, { desc = "打开 nvim 配置使用手册" })

    vim.keymap.set("n", ";?", function()
        M.open()
    end, { silent = true, desc = "Open Manual" })
end

return M
