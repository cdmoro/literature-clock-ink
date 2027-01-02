-- Keep the clock awake only while it owns the sleep inhibition.
-- KOReader's Keep Alive shares state with AutoSuspend through PluginShare.
local Device = require("device")
local PluginShare = require("pluginshare")
local Awake = {}

function Awake:new()
    return setmetatable({ owned = false }, { __index = self })
end

function Awake:preferred()
    return not G_reader_settings or G_reader_settings:readSetting("literatureclock_keep_awake") ~= false
end

function Awake:toggle()
    local enabled = not self:preferred()
    if G_reader_settings then G_reader_settings:saveSetting("literatureclock_keep_awake", enabled) end
    if not enabled then self:disable() end
    return enabled
end

function Awake:label()
    local language = G_reader_settings and G_reader_settings:readSetting("language") or "en"
    local spanish = tostring(language):lower():match("^es")
    if spanish then return self:preferred() and "Mantener despierto: sí" or "Mantener despierto: no" end
    return self:preferred() and "Keep awake: on" or "Keep awake: off"
end

function Awake:enable()
    if not self:preferred() or self.owned or PluginShare.keepalive then return end
    if Device:isKindle() then
        local result = os.execute("lipc-set-prop com.lab126.powerd preventScreenSaver 1")
        if result ~= 0 and result ~= true then return end
    elseif Device:isKobo() or Device:isCervantes() then
        if PluginShare.pause_auto_suspend then return end
        PluginShare.pause_auto_suspend = true
    else
        return
    end
    PluginShare.keepalive = true
    self.owned = true
end

function Awake:disable()
    if not self.owned then return end
    if Device:isKindle() then
        os.execute("lipc-set-prop com.lab126.powerd preventScreenSaver 0")
    elseif Device:isKobo() or Device:isCervantes() then
        PluginShare.pause_auto_suspend = false
    end
    PluginShare.keepalive = false
    self.owned = false
end

return Awake
