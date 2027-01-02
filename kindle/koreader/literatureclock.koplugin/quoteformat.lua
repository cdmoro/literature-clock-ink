-- Format a quote for TextBoxWidget, keeping the time in any shortened view.
local util = require("util")
local M = {}

function M.prepare(row)
    local text = row.quote
    local first, last = row.highlight_start, row.highlight_end
    if not first or not last then
        local term = row.highlight
        if term and term ~= "" then
            first, last = text:find(term, 1, true)
            if not first then first, last = text:lower():find(term:lower(), 1, true) end
        end
    end
    if first and (first < 1 or last > #text or first > last) then first, last = nil, nil end
    local chars = util.splitToChars(text)
    local start_char, end_char
    if first then
        start_char = #util.splitToChars(text:sub(1, first - 1)) + 1
        end_char = start_char + #util.splitToChars(text:sub(first, last)) - 1
    end
    return { chars = chars, first = start_char, last = end_char }
end

function M.formatHTML(prepared, count, highlight_color)
    local chars, first, last = prepared.chars, prepared.first, prepared.last
    local n = #chars
    count = math.min(count or n, n)
    local start = 1
    if first and count < n then
        local term_length = last - first + 1
        count = math.min(n, math.max(count, term_length))
        -- Prefer the beginning of the quote when it contains the time.
        if last > count then
            start = math.max(1, math.min(first - math.floor((count - term_length) / 2), n - count + 1))
        end
    end
    local stop = start + count - 1
    local prefix = start > 1 and "…" or ""
    local suffix = stop < n and "…" or ""
    local function escape(value)
        return (value:gsub("&", "&amp;"):gsub("<", "&lt;"):gsub(">", "&gt;"):gsub('"', "&quot;"))
    end
    if first then
        local before = escape(table.concat(chars, "", start, first - 1))
        local term = escape(table.concat(chars, "", first, last))
        local after = escape(table.concat(chars, "", last + 1, stop))
        return prefix .. before .. '<span style="color:' .. (highlight_color or "#000000")
            .. '">' .. term .. '</span>' .. after .. suffix
    end
    return prefix .. escape(table.concat(chars, "", start, stop)) .. suffix
end

return M
