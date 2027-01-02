local catalogue = dofile("kindle/koreader/literatureclock.koplugin/textcatalogue.lua")
local manifest = { mode = "rotate", locales = { "es-ES", "en-US", "fr-FR" } }
local seen = {}
for minute = 0, 1439 do
    local date = { year = 2027, yday = 1, hour = math.floor(minute / 60), min = minute % 60 }
    local locale = catalogue.locale(manifest, date)
    assert(locale == catalogue.locale(manifest, date), "language changed within a minute")
    assert(catalogue.locale(manifest, date, "en-US") == "en-US")
    assert(catalogue.locale({ locales = { "es-ES" } }, date) == "es-ES")
    seen[locale] = true
end
for _, locale in ipairs(manifest.locales) do assert(seen[locale], "missing language") end
local date = { year = 2027, yday = 1, hour = 10, min = 5 }
local row, locale = catalogue.select(manifest, { ["en-US"] = { ["1005"] = { quote = "Example" } } }, date, "en-US")
assert(row.quote == "Example" and locale == "en-US")
local merged = catalogue.discover({ locales = { "es-ES" }, names = { ["es-ES"] = "Español" } }, arg[1])
assert(#merged.locales == 2 and merged.locales[2] == "en-US")
assert(merged.names["en-US"] == "English (US)" and merged.mode == "rotate")
