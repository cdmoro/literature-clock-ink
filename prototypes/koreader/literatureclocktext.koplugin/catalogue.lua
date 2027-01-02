-- Pure catalogue selection logic, independent of KOReader widgets.
local M = {}

function M.select(manifest, catalogues, date, override)
    local locales = manifest.locales
    local minute = date.hour * 60 + date.min
    local locale = override
    if not locale then
        locale = locales[manifest.mode == "rotate" and (minute % #locales + 1) or 1]
    end
    local key = string.format("%02d%02d", date.hour, date.min)
    local rows = catalogues[locale] and catalogues[locale][key]
    if type(rows) == "table" and type(rows.quote) == "string" then return rows, locale end
    if type(rows) ~= "table" or #rows == 0 then return nil, locale end
    -- Stable for the minute, with a different choice on subsequent days.
    local seed = ((date.year * 366 + (date.yday or 1)) * 1440 + minute) % 2147483647
    seed = (seed * 48271) % 2147483647
    seed = (seed * 48271) % 2147483647
    return rows[seed % #rows + 1], locale
end

return M
