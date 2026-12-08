vim.cmd [[
    highlight! DiagnosticSignError guibg=None guifg=#ec5f67 gui=bold
    highlight! DiagnosticSignWarn guibg=None guifg=#FF8800 gui=bold
    highlight! DiagnosticSignInfo guibg=None guifg=#008080 gui=bold
    highlight! DiagnosticSignHint guibg=None guifg=#a9a1e1 gui=bold
    highlight! DiagnosticHeader guibg=None guifg=#FF8800 gui=bold

    highlight FloatBorder guifg=#7B68EE guibg=#None
    autocmd! ColorScheme * highlight FloatBorder guifg=#7B68EE guibg=None
]]
    --autocmd! ColorScheme * highlight NormalFloat guifg=#00cccc guibg=None
    --highlight NormalFloat guifg=#00cccc guibg=None
--local border = {
--      {"🭽", "FloatBorder"},
--      {"▔", "FloatBorder"},
--      {"🭾", "FloatBorder"},
--      {"▕", "FloatBorder"},
--      {"🭿", "FloatBorder"},
--      {"▁", "FloatBorder"},
--      {"🭼", "FloatBorder"},
--      {"▏", "FloatBorder"},
--}

local signs = { Error = " ", Warn = "", Hint = " ", Info = " " }
for type, icon in pairs(signs) do
    local hl = "DiagnosticSign" .. type
    --vim.fn.sign_define(hl, { text = icon, texthl = hl, numhl = hl })
    vim.fn.sign_define(hl, { text = icon, texthl = hl })
end

vim.diagnostic.config({
    signs = true,
    underline = true,
    update_in_insert = true,
    severity_sort = false,
    float = {
        source = "always",  -- Or "if_many"
    },
    virtual_text = false
    --    {
    --    prefix = '  ', -- Could be '●', '▎', 'x'
    --    source = "if_many",  -- Or "if_many"
    --}
})

require('lspconfig.ui.windows').default_options.border = 'rounded'
vim.lsp.handlers["textDocument/hover"] = vim.lsp.with(vim.lsp.handlers.hover, {
    border = "rounded",
    --border = border,
})
vim.lsp.handlers["textDocument/signatureHelp"] = vim.lsp.with(vim.lsp.handlers.signature_help, {
    --border = border,
    border = "rounded",
})

function PrintDiagnostics(opts, bufnr, line_nr, client_id)
    bufnr = bufnr or 0
    line_nr = line_nr or (vim.api.nvim_win_get_cursor(0)[1] - 1)
    opts = opts or {['lnum'] = line_nr}

    local line_diagnostics = vim.diagnostic.get(bufnr, opts)
    if vim.tbl_isempty(line_diagnostics) then return end

    local diagnostic_message = ""
    for i, diagnostic in ipairs(line_diagnostics) do
        diagnostic_message = diagnostic_message .. string.format("%d: %s", i, diagnostic.message or "")
        print(diagnostic_message)
        if i ~= #line_diagnostics then
            diagnostic_message = diagnostic_message .. "\n"
        end
    end
    vim.api.nvim_echo({{diagnostic_message, "Normal"}}, false, {})
end

--vim.cmd [[ autocmd! CursorHold * lua PrintDiagnostics() ]]
_G.diag_format = function(diagnostic)
    if diagnostic.severity == vim.diagnostic.severity.ERROR then
        return string.format("%s", diagnostic.message)
    end
    return diagnostic.message
end

-- 光标停稳后自动弹诊断浮窗：只在「当前行真的有诊断」时才弹，并且要求停 1.2s。
-- 原来挂的是 CursorHold，而本配置 updatetime=30（见 core/default.lua），等于光标一停 30ms
-- 就弹窗，读代码时浮窗几乎一直挂着、还会盖住正在看的行 —— 2026-12-07 改成这个去抖版本。
-- 想完全不自动弹：把下面 diag_idle_ms 设成 0 即可（<leader>le / gl 仍可手动看）。
local diag_idle_ms = 1200
local diag_group = vim.api.nvim_create_augroup("diag_float_idle", { clear = true })
local diag_timer = (vim.uv or vim.loop).new_timer()

local function diag_open_float()
    local lnum = vim.api.nvim_win_get_cursor(0)[1] - 1
    if #vim.diagnostic.get(0, { lnum = lnum }) == 0 then
        return
    end
    vim.diagnostic.open_float(nil, {
        focus = false,
        border = "rounded",
        format = _G.diag_format,
        header = { " Diagnostics", "DiagnosticHeader" },
        suffix = "",
    })
end

local function diag_schedule()
    diag_timer:stop()
    if diag_idle_ms and diag_idle_ms > 0 then
        diag_timer:start(diag_idle_ms, 0, vim.schedule_wrap(diag_open_float))
    end
end

vim.api.nvim_create_autocmd({ "CursorMoved", "CursorMovedI", "InsertLeave", "BufEnter" }, {
    group = diag_group,
    callback = diag_schedule,
})

-- 手动看当前行诊断（不依赖浮窗是否自动弹）
vim.keymap.set("n", "<leader>le", diag_open_float, { silent = true, desc = "Diagnostic float (current line)" })
vim.keymap.set("n", "gl", diag_open_float, { silent = true, desc = "Diagnostic float (current line)" })

-- clang 报满 20 个错时会附加一条 "Too many errors emitted, stopping now"，
-- 这条没有 clangd 诊断 ID，`.clangd` 的 Suppress 管不了，只能在客户端丢掉。
-- 只在消息完全等于这条时过滤，其它诊断原样保留。
local orig_publish = vim.lsp.handlers["textDocument/publishDiagnostics"]
vim.lsp.handlers["textDocument/publishDiagnostics"] = function(err, result, ctx, config)
    if result and type(result.diagnostics) == "table" and #result.diagnostics > 0 then
        result.diagnostics = vim.tbl_filter(function(d)
            local msg = d and d.message or ""
            return not msg:find("Too many errors emitted", 1, true)
        end, result.diagnostics)
    end
    if orig_publish then
        return orig_publish(err, result, ctx, config)
    end
end
