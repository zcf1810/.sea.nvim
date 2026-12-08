local plugin = {}

-- 光标下的单词 + 当前文件里所有相同的单词高亮。
-- 引用高亮由 vim-illuminate 提供（lsp → treesitter → regex 逐级降级）；
-- 光标那个词额外再用 matchaddpos 叠一层更醒目的组（插件本身对光标词和引用用同一套组）。
plugin.core = {
    "RRethy/vim-illuminate",
    event = { "BufReadPost", "BufNewFile", "VeryLazy" },
    config = function()
        local opts = {
            -- lsp：有 LSP 时最准；treesitter：代码里按语义找；regex：兜底，任何文件都有
            providers = { "lsp", "treesitter", "regex" },
            -- 光标停稳多久出高亮（ms）。本机 updatetime=30，别挂 CursorHold，插件自己用 timer 去抖
            delay = 120,
            -- 光标下的词也加入高亮集合（高亮范围仍由下面自己的 match 加强）
            under_cursor = true,
            -- 全文件只出现一次的词不值得高亮
            min_count_to_highlight = 2,
            -- 大文件退化成纯正则，避免老机器卡顿
            large_file_cutoff = 20000,
            large_file_config = { providers = { "regex" } },
            filetypes_denylist = {
                "NvimTree",
                "TelescopePrompt",
                "neo-tree",
                "lazy",
                "mason",
                "help",
                "dashboard",
                "snacks_dashboard",
                "qf",
            },
        }
        local ok, illuminate = pcall(require, "illuminate")
        if not ok then
            return
        end
        -- v2: configure()；老版本是 setup()
        if illuminate.configure then
            illuminate.configure(opts)
        elseif illuminate.setup then
            illuminate.setup(opts)
        end

        ---------------------------------------------------------------- 配色
        local function get_hl(name)
            local ok_hl, hl = pcall(vim.api.nvim_get_hl, 0, { name = name, link = false })
            if ok_hl then
                return hl or {}
            end
            return {}
        end

        local function blend(a, b, alpha)
            if not a or not b then
                return nil
            end
            local function chan(v, shift)
                return math.floor(v / shift) % 256
            end
            local r = math.floor(chan(a, 65536) + (chan(b, 65536) - chan(a, 65536)) * alpha + 0.5)
            local g = math.floor(chan(a, 256) + (chan(b, 256) - chan(a, 256)) * alpha + 0.5)
            local bl = math.floor(chan(a, 1) + (chan(b, 1) - chan(a, 1)) * alpha + 0.5)
            return r * 65536 + g * 256 + bl
        end

        local normal = get_hl("Normal")
        local visual = get_hl("Visual")
        local dark = vim.o.background == "dark"
        local normal_bg = normal.bg or (dark and 0x292d3e or 0xffffff)
        local visual_bg = visual.bg or (dark and 0x444267 or 0xcccccc)
        -- 取一个主题里的强调色给光标词用，让它在引用堆里一眼跳出来
        local accent
        for _, name in ipairs({ "Function", "Type", "Statement", "Constant", "Keyword" }) do
            local c = get_hl(name).fg
            if c then
                accent = c
                break
            end
        end
        accent = accent or (dark and 0x82aaff or 0x3c6db0)

        local function luminance(c)
            local r = math.floor(c / 65536) % 256
            local g = math.floor(c / 256) % 256
            local b = c % 256
            return (r * 299 + g * 587 + b * 114) / 1000
        end

        local function apply_highlights()
            -- 引用（其余同名单词）：偏蓝的亮色底（用户要“和蓝色相近的亮色”，一眼能看见）
            -- 纯亮度差（#292D3E → #414863）在旧 TN 屏上几乎看不出，染色比提亮好认
            local refs_bg = blend(normal_bg, accent, 0.45) or blend(normal_bg, visual_bg, 0.85) or visual_bg
            for _, name in ipairs({ "IlluminatedWordText", "IlluminatedWordRead", "IlluminatedWordWrite" }) do
                vim.api.nvim_set_hl(0, name, { bg = refs_bg })
            end
            -- 光标所在的那个词：更浓的强调色底 + 反白 + 加粗 + 下划线
            -- 优先级 260 压过插件的 extmark 199，所以它一定盖在引用高亮上面
            local cursor_bg = blend(normal_bg, accent, 0.85) or visual_bg
            vim.api.nvim_set_hl(0, "IlluminatedWordCursor", {
                bg = cursor_bg,
                fg = luminance(cursor_bg) > 140 and 0x1b1e27 or 0xffffff,
                bold = true,
                underline = true,
                sp = accent,
            })
        end
        apply_highlights()

        ------------------------------------------------- 光标词再加强一层（按窗口）
        local group = vim.api.nvim_create_augroup("IlluminatedCursorWord", { clear = true })
        local timer = (vim.uv or vim.loop).new_timer()

        local function clear_match(win)
            win = win or vim.api.nvim_get_current_win()
            local id = vim.w[win].illuminated_cursor_word
            if id and vim.api.nvim_win_is_valid(win) then
                pcall(vim.fn.matchdelete, id, win)
            end
            if vim.api.nvim_win_is_valid(win) then
                vim.w[win].illuminated_cursor_word = nil
            end
        end

        local function update_cursor_word()
            local win = vim.api.nvim_get_current_win()
            clear_match(win)
            local buf = vim.api.nvim_win_get_buf(win)
            if vim.bo[buf].buftype ~= "" or not vim.bo[buf].modifiable then
                return
            end
            local lnum = vim.fn.line(".")
            if vim.fn.line("$") > 20000 then
                return
            end
            local line = vim.fn.getline(lnum)
            local col = vim.api.nvim_win_get_cursor(win)[2]
            if line == "" or col >= #line then
                return
            end
            -- \k = 按 'iskeyword' 认的词字符；\%Nc = 第 N 个字节（光标处）
            -- 注意：matchstrpos 在 Lua 里返回的是 List（表），不是多个返回值
            local res = vim.fn.matchstrpos(line, "\\k*\\%" .. (col + 1) .. "c\\k*")
            local word = res and res[1] or ""
            local s = res and res[2] or -1
            local e = res and res[3] or -1
            if word == "" or s < 0 or e <= s then
                return
            end
            local id = vim.fn.matchaddpos("IlluminatedWordCursor", { { lnum, s + 1, e - s } }, 260)
            if id > 0 then
                vim.w[win].illuminated_cursor_word = id
            end
        end

        local function schedule_update()
            timer:stop()
            timer:start(120, 0, vim.schedule_wrap(update_cursor_word))
        end

        -- 插件的引擎只在 VimEnter/CursorMoved/TextChanged 上刷新：打开文件后光标没动过，
        -- 或者切缓冲区时，它不会算。这里补一刀，让高亮立刻出现。
        local function refresh_illuminate()
            vim.schedule(function()
                pcall(function()
                    require("illuminate.engine").refresh_references()
                end)
            end)
        end
        -- 配置跑的时候 LSP 可能还没 attach，这时 request 发出去也没人应答（实测 extmarks=0），
        -- 所以除了立刻刷一次，再补一个稍后的刷新，并盯 LspAttach。
        refresh_illuminate()
        vim.defer_fn(refresh_illuminate, 500)

        vim.api.nvim_create_autocmd(
            {
                "CursorMoved",
                "CursorMovedI",
                "BufEnter",
                "WinEnter",
                "LspAttach",
                "TextChanged",
                "TextChangedI",
                "ColorScheme",
            },
            {
                group = group,
                callback = function(args)
                    if args.event == "ColorScheme" then
                        apply_highlights()
                    end
                    if args.event ~= "CursorMoved" and args.event ~= "CursorMovedI" then
                        refresh_illuminate()
                    end
                    schedule_update()
                end,
            }
        )
        vim.api.nvim_create_autocmd({ "WinLeave", "BufLeave" }, {
            group = group,
            callback = function()
                clear_match(vim.api.nvim_get_current_win())
            end,
        })
    end,
}

plugin.mapping = function() end
return plugin
