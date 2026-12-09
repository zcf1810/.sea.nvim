-- Markdown 预览入口：`:MarkdownPreviewToggle` 的带反馈封装
--
-- 直接绑 `:MarkdownPreviewToggle` 有两个坑，用户只会看到「按了没反应」：
--   1. 端口是随机的（8080 + 毫秒尾数），每次重启都换一个 → 浏览器里旧标签页变成死链；
--   2. 非 markdown buffer 上按了也不报错。
local M = {}

local MD_FT = { markdown = true, vimwiki = true }

local function is_markdown(ft)
    return MD_FT[ft] == true or ft:match("^vimwiki")
end

function M.toggle()
    local ft = vim.bo.filetype
    if not is_markdown(ft) then
        vim.notify(
            string.format("当前文件不是 markdown（filetype=%s），预览不生效", ft == "" and "空" or ft),
            vim.log.levels.WARN
        )
        return
    end

    local buf = vim.api.nvim_get_current_buf()
    local ok, err = pcall(vim.cmd, "MarkdownPreviewToggle")
    if not ok then
        vim.notify("Markdown 预览启动失败：" .. tostring(err), vim.log.levels.ERROR)
        return
    end

    vim.defer_fn(function()
        local port = vim.g.mkdp_port or "8888"
        if type(port) ~= "string" and type(port) ~= "number" then
            port = "8888"
        end
        vim.notify(
            string.format("Markdown 预览：http://127.0.0.1:%s/page/%d （浏览器没自动弹出就手动打开，端口固定）", tostring(port), buf),
            vim.log.levels.INFO
        )
    end, 500)
end

return M
