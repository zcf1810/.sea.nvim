#!/usr/bin/env python3
"""从 nvim 配置源码里抽出全部键位注册，生成一份可 grep 的键位清单（KEYS.md）。

用法:
    python3 tools/gen-keys.py            # 写入仓库根的 KEYS.md
    python3 tools/gen-keys.py out.md     # 写到指定文件

为什么不 dump 运行时映射：配置用 lazy.nvim，绝大多数插件在 ft/event 事件才加载，
headless 里 `nvim_get_keymap()` 只能拿到启动期已注册的那一小撮，会漏掉大半。
所以这里按源码解析 `mappings.register({...})` 块 —— 全量、且不用起 nvim。
"""
import os
import re
import sys
from collections import OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

KEY_LABEL = {
    "<leader>": ";",           # init.lua 里 mapleader = ";"
    "<localleader>": " ",
}


def find_blocks(text):
    """返回所有 register({ ... }) 的花括号内文本（跳过字符串里的花括号）。"""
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


def parse_block(block):
    raw_key = grab(block, "key")
    desc = grab(block, "short_desc")
    if not raw_key or not desc:
        return None
    keys = re.findall(r'"((?:[^"\\]|\\.)*)"', raw_key)
    if not keys:
        return None
    label = "".join(KEY_LABEL.get(k, k) for k in keys)
    mode = grab(block, "mode")
    if mode:
        mode = "".join(re.findall(r'"(?:[^"\\]|\\.)*"', mode)).replace('"', "")
    else:
        mode = "n"
    return {
        "keys": label,
        "desc": desc.strip('"'),
        "mode": mode,
        "action": (grab(block, "action") or "").strip('"'),
    }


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


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "KEYS.md")
    records = []
    for dirpath, dirnames, filenames in os.walk(os.path.join(ROOT, "lua")):
        dirnames[:] = [d for d in dirnames if d not in {"__pycache__"}]
        for fn in sorted(filenames):
            if not fn.endswith(".lua"):
                continue
            path = os.path.join(dirpath, fn)
            rel = os.path.relpath(path, ROOT)
            with open(path, encoding="utf-8", errors="ignore") as f:
                text = f.read()
            if "register(" not in text and "vim.keymap.set" not in text:
                continue
            for block in find_blocks(text):
                rec = parse_block(block)
                if rec:
                    rec["src"] = rel
                    records.append(rec)
            for keys, mode, desc in parse_keymap_set(text):
                records.append({"keys": keys, "desc": desc, "mode": mode,
                                "action": "", "src": rel})

    dedup, seen = [], {}
    for r in records:
        k = (r["keys"], r["mode"])
        seen[k] = seen.get(k, 0) + 1
        if seen[k] == 1:
            dedup.append(r)
        else:
            # 同一键位被多个插件重复注册：配置的 mapping.lua 启动时也会 warn，这里如实列出
            dup = next(d for d in dedup if (d["keys"], d["mode"]) == k)
            dup.setdefault("dup", []).append(f'{r["desc"]}（{r["src"]}）')
    records = dedup

    def group_of(keys):
        # 以 leader 开头则按前两段分组（;f / ;g ...），否则按首字符
        if keys.startswith(";"):
            body = keys[1:]
            return ";" + body[:1] if body else ";"
        return keys[:1] or keys

    groups = OrderedDict()
    for r in sorted(records, key=lambda x: (x["keys"].lower(), x["mode"])):
        groups.setdefault(group_of(r["keys"]), []).append(r)

    lines = []
    lines.append("# 键位与功能清单\n")
    lines.append("> 由 `tools/gen-keys.py` 从源码直接解析生成，**别手改**；改完配置重跑即可。\n")
    lines.append(f"> 共 {len(records)} 条注册映射，{len(groups)} 个前缀分组。\n")
    lines.append("\n## 怎么快速查\n")
    lines.append("- **实时**：nvim 里按 `;` 后停住 → which-key 弹出当前前缀下所有键位（按 `;` 再退一层）")
    lines.append("- **模糊搜**：`:Telescope keymaps` → 输入关键词（如 `git`、`preview`）直接跳过去")
    lines.append("- **静态查**：`grep -i preview KEYS.md`，或在 nvim 里 `:vimgrep /preview/ KEYS.md`")
    lines.append("- **看插件**：`:Lazy` 列出全部插件与加载状态；`:checkhealth` 查环境问题")
    lines.append("\n## 分组索引\n")
    for g in groups:
        lines.append(f"- `{g}` — {len(groups[g])} 条")
    lines.append("")
    for g, items in groups.items():
        lines.append(f"\n## 前缀 `{g}`\n")
        lines.append("| 键位 | 模式 | 说明 | 来源 |")
        lines.append("|------|------|------|------|")
        for r in items:
            note = ""
            if r.get("dup"):
                note = " ⚠ 同键位还注册了：" + "、".join(r["dup"])
            lines.append(f"| `{r['keys']}` | {r['mode']} | {r['desc']}{note} | `{r['src']}` |")
        lines.append("")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"已写入 {out_path}: {len(records)} 条映射 / {len(groups)} 组")


if __name__ == "__main__":
    main()
