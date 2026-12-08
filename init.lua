if vim.fn.has("mac") == 1 then
    vim.g.HOME_PATH = "/Users/" .. vim.fn.expand("$USER")
elseif vim.fn.has("unix") == 1 then
    vim.g.HOME_PATH = "/home/" .. vim.fn.expand("$USER")
else
    print("configure is only for mac or linux or WSL !")
    vim.g.HOME_PATH = " "
    return
end
-- 配置根：以「本文件所在目录」为准。历史上这里写死成 ~/.sea.nvim（install.sh 装出来的那份），
-- 于是 lazy 的 lockfile、sql-formatter 配置、chatgpt-prompts.csv、markdown 预览 CSS 全从那份旧副本读，
-- 而实际加载的是 ~/.config/nvim —— 两份不同步时功能会莫名失效（2026-12 合并，只留这一份）。
local config_dir = vim.fn.fnamemodify(debug.getinfo(1, "S").source:sub(2), ":p:h")
vim.g.CONFIG = config_dir ~= "" and config_dir or vim.fn.stdpath("config")
-- 坑：vim.g 的全局变量会被 shada 持久化，启动时 shada 在 init.lua 之后才恢复，
-- 于是历史值（曾指向 ~/.sea.nvim）会把上面这行覆盖掉。这里在启动完成后重新校正一次，
-- 退出时 shada 写入的就是正确值，之后不再反复。
vim.schedule(function()
    if vim.g.CONFIG ~= config_dir then
        vim.g.CONFIG = config_dir
    end
end)
vim.o.runtimepath = vim.o.runtimepath .. "," .. vim.g.CONFIG

local lazypath = vim.fn.stdpath("data") .. "/lazy/lazy.nvim"
if not vim.loop.fs_stat(lazypath) then
    vim.fn.system({
        "git",
        "clone",
        "--filter=blob:none",
        "https://github.com/folke/lazy.nvim.git",
        "--branch=stable", -- latest stable release
        lazypath,
    })
end
vim.opt.rtp:prepend(lazypath)
require("core")
