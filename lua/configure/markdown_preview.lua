local plugin = {}

plugin.core = {
    "iamcco/markdown-preview.nvim",
    --    build = "cd app && npm install",
    build = function()
        vim.fn["mkdp#util#install"]()
    end,
    ft = { "markdown", "vimwiki", "vimwiki.markdown.pandoc" },
    --cmd = "MarkdownPreviewToggle",

    init = function() -- Specifies code to run before this plugin is loaded.
        vim.g.mkdp_filetypes = { "markdown", "vimwiki", "vimwiki.markdown.pandoc" }
    end,

    config = function() -- Specifies code to run after this plugin is loaded
        vim.g.mkdp_markdown_css = vim.g.CONFIG .. "/lua/util/markdown.css"
        -- 固定端口：不设的话 mkdp 用 8080+毫秒尾数 当端口，每次重启都变，
        -- 浏览器里上次开的标签页就成了死链（表现出来就是「按 ;mp 没反应」）。
        vim.g.mkdp_port = "8888"
        -- 切 buffer 不自动关预览：来回切文件时窗口反复关开更烦
        vim.g.mkdp_auto_close = 0
    end,
}

plugin.mapping = function()
    local mappings = require("core.mapping")
    mappings.register({
        mode = "n",
        key = { "<leader>", "m", "p" },
        -- 不用裸的 :MarkdownPreviewToggle —— 见 lua/util/mdprev.lua 里写的两个坑
        action = "<cmd>lua require('util.mdprev').toggle()<cr>",
        short_desc = "Markdown Preview",
        silent = true,
    })
end
return plugin
