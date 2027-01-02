-- Pure catalogue selection logic, independent of KOReader widgets.
local M = {}

local localeNames = {
    ["ar-AE"] = "العربية",
    ["de-DE"] = "Deutsch",
    ["el-GR"] = "Ελληνικά",
    ["en-GB"] = "English (UK)",
    ["en-US"] = "English (US)",
    ["eo"] = "Esperanto",
    ["es-ES"] = "Español",
    ["fr-FR"] = "Français",
    ["he-IL"] = "עברית",
    ["it-IT"] = "Italiano",
    ["ja-JP"] = "日本語",
    ["ko-KR"] = "한국어",
    ["pl-PL"] = "Polski",
    ["pt-BR"] = "Português (Brasil)",
    ["pt-PT"] = "Português (Portugal)",
    ["ru-RU"] = "Русский",
    ["zh-CN"] = "简体中文",
}

-- A copied locale catalogue joins the clock without editing its manifest.
function M.discover(manifest, root)
    manifest.names = manifest.names or {}
    local present = {}
    for _, locale in ipairs(manifest.locales) do present[locale] = true end
    local extra = {}
    for locale, name in pairs(localeNames) do
        if not present[locale] then
            local file = io.open(root .. "/" .. locale .. ".json", "rb")
            if file then
                file:close()
                extra[#extra + 1] = locale
                manifest.names[locale] = name
            end
        end
    end
    table.sort(extra)
    for _, locale in ipairs(extra) do manifest.locales[#manifest.locales + 1] = locale end
    if #manifest.locales > 1 then manifest.mode = "rotate" end
    return manifest
end

local function minuteSeed(date)
    local minute = date.hour * 60 + date.min
    local seed = ((date.year * 366 + (date.yday or 1)) * 1440 + minute) % 2147483647
    seed = (seed * 48271) % 2147483647
    return (seed * 48271) % 2147483647
end

-- Keep the random language stable throughout the minute, including after
-- reopening the clock or returning from its menu.
function M.locale(manifest, date, override)
    local locales = manifest.locales
    if override then return override end
    if #locales <= 1 then return locales[1] end
    local seed = minuteSeed(date)
    for _ = 1, 2 do
        local part = seed % 65521
        seed = (part * part + seed * 48271 + 1) % 2147483647
    end
    return locales[math.floor(seed / 65536) % #locales + 1]
end

function M.select(manifest, catalogues, date, override)
    local locale = M.locale(manifest, date, override)
    local key = string.format("%02d%02d", date.hour, date.min)
    local rows = catalogues[locale] and catalogues[locale][key]
    if type(rows) == "table" and type(rows.quote) == "string" then return rows, locale end
    if type(rows) ~= "table" or #rows == 0 then return nil, locale end
    -- Stable for the minute, with a different choice on subsequent days.
    local seed = minuteSeed(date)
    return rows[seed % #rows + 1], locale
end

return M
