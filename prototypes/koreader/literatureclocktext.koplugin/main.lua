local WidgetContainer = require("ui/widget/container/widgetcontainer")
local InputContainer = require("ui/widget/container/inputcontainer")
local CenterContainer = require("ui/widget/container/centercontainer")
local FrameContainer = require("ui/widget/container/framecontainer")
local Blitbuffer = require("ffi/blitbuffer")
local VerticalGroup = require("ui/widget/verticalgroup")
local VerticalSpan = require("ui/widget/verticalspan")
local TextBoxWidget = require("ui/widget/textboxwidget")
local HtmlBoxWidget = require("ui/widget/htmlboxwidget")
local Geom = require("ui/geometry")
local ButtonDialog = require("ui/widget/buttondialog")
local InfoMessage = require("ui/widget/infomessage")
local UIManager = require("ui/uimanager")
local Font = require("ui/font")
local Screen = require("device").screen
local JSON = require("json")

local directory = debug.getinfo(1, "S").source:match("^@(.*/)") or ""
local Catalogue = dofile(directory .. "catalogue.lua")
local QuoteFormat = dofile(directory .. "quoteformat.lua")
local data_dir = directory .. "data/"

local function controlsText()
    local language = G_reader_settings and G_reader_settings:readSetting("language") or "en"
    if tostring(language):lower():match("^es") then
        return {
            title = "Reloj literario",
            pause = "Pausar", resume = "Reanudar", language = "Idioma",
            exit = "Salir", close = "Cerrar", auto = "Automático",
            previous = "Anterior", next = "Siguiente", back = "Volver",
        }
    end
    return {
        title = "Literature Clock",
        pause = "Pause", resume = "Resume", language = "Language",
        exit = "Exit", close = "Close", auto = "Automatic",
        previous = "Previous", next = "Next", back = "Back",
    }
end

local function readJSON(path)
    local file = io.open(path, "rb")
    if not file then return nil end
    local raw = file:read("*all")
    file:close()
    local ok, value = pcall(JSON.decode, raw)
    if ok and type(value) == "table" then return value end
end

local function readManifest()
    local manifest = readJSON(data_dir .. "manifest.json")
    if not manifest or manifest.version ~= 1 or type(manifest.locales) ~= "table"
        or #manifest.locales == 0 or (manifest.mode ~= "single" and manifest.mode ~= "rotate") then
        return nil
    end
    for _, locale in ipairs(manifest.locales) do
        if type(locale) ~= "string" or not locale:match("^[%w%-]+$") then return nil end
    end
    return manifest
end

local ClockView = InputContainer:extend{ covers_fullscreen = true }

function ClockView:init()
    self.dimen = Screen:getSize()
    self.running = true
    self.cache = {}
    self.cache_order = {}
    self.tick = function()
        if not self.running then return end
        if not self.menu_open then self:refresh() end
        UIManager:scheduleIn(1, self.tick)
    end
    self:refresh()
    self:registerTouchZones({{
        id = "literature_clock_text_controls", ges = "tap",
        screen_zone = { ratio_x = 0, ratio_y = 0, ratio_w = 1, ratio_h = 1 },
        handler = function() self:showControls(); return true end,
    }})
    UIManager:scheduleIn(1, self.tick)
end

function ClockView:getCatalogue(locale)
    if self.cache[locale] then return self.cache[locale] end
    local data = readJSON(data_dir .. locale .. ".json")
    if not data then return nil end
    self.cache[locale] = data
    table.insert(self.cache_order, locale)
    if #self.cache_order > 2 then
        self.cache[table.remove(self.cache_order, 1)] = nil
    end
    return data
end

function ClockView:render(row, date, locale)
    local size = Screen:getSize()
    self.dimen = size
    local width = math.floor(size.w * 0.89)
    local vertical_margin = math.max(8, math.floor(size.h * 0.055))
    local rtl = locale == "ar-AE" or locale == "he-IL"
    local function box(text, points, alignment)
        return TextBoxWidget:new{
            text = text, face = Font:getFace("cfont", points), width = width,
            alignment = alignment, alignment_strict = true, para_direction_rtl = rtl,
            auto_para_direction = true, lang = locale:sub(1, 2),
        }
    end
    local style = self.manifest.presentation or {}
    local function alignment(value, default)
        if value == "left" or value == "center" or value == "right" then return value end
        return default
    end
    local body_align = alignment(style.body_align, rtl and "right" or "left")
    local credit_align = alignment(style.attribution_align, "right")
    local short_side = math.min(size.w, size.h)
    local header = box(string.format("%02d:%02d", date.hour, date.min),
        math.max(14, math.floor(short_side * 0.03)), "center")
    local credit_size = math.max(14, math.floor(short_side * 0.028))
    local title = box(row.title or "", credit_size, credit_align)
    local author = box(row.author or "", credit_size, credit_align)
    local gap = math.max(8, math.floor(size.h * 0.025))
    local body_height = math.max(1, size.h - vertical_margin * 2 - header:getSize().h
        - title:getSize().h - author:getSize().h - gap * 2)
    local prepared = QuoteFormat.prepare(row)
    local scale = math.max(16, math.floor(short_side * 0.052))
    local minimum = math.min(scale, 20)
    local function htmlBody(count, points)
        local widget = HtmlBoxWidget:new{ dimen = Geom:new{ w = width, h = body_height } }
        local css = string.format(
            "html, body { margin:0; padding:0; } body { font-family:serif; font-size:%dpt;"
            .. " font-weight:normal; color:#5c5c5c; text-align:%s; }",
            points, body_align)
        local direction = rtl and "rtl" or "ltr"
        widget:setContent('<div dir="' .. direction .. '">'
            .. QuoteFormat.formatHTML(prepared, count) .. '</div>', css, points)
        return widget
    end
    local body
    for points = scale, minimum, -2 do
        body = htmlBody(nil, points)
        if body.page_count <= 1 then break end
        if points <= minimum + 1 then
            local low = prepared.first and (prepared.last - prepared.first + 1) or 1
            local high, best = #prepared.chars - 1, nil
            body:free()
            while low <= high do
                local count = math.floor((low + high) / 2)
                local candidate = htmlBody(count, points)
                local fits = candidate.page_count <= 1
                candidate:free()
                if fits then best = count; low = count + 1 else high = count - 1 end
            end
            body = htmlBody(best or 1, points)
            break
        end
        body:free()
    end
    -- Center the rendered quote within the space between the fixed header
    -- and attribution. The surrounding container keeps the full body height.
    if body.getSinglePageHeight then
        local used = body:getSinglePageHeight()
        if used and used > 0 then body.dimen.h = math.min(body_height, used + 4) end
    end
    if self[1] then self[1]:free() end
    -- Paint the entire screen before the text, including the margins. A
    -- fullscreen InputContainer alone does not erase the interface below it.
    local body_area = CenterContainer:new{
        dimen = Geom:new{ w = width, h = body_height },
        body,
    }
    local page = VerticalGroup:new{
        align = "center",
        VerticalSpan:new{ width = vertical_margin },
        header, VerticalSpan:new{ width = gap }, body_area,
        VerticalSpan:new{ width = gap }, title, author,
        VerticalSpan:new{ width = vertical_margin },
    }
    self[1] = FrameContainer:new{
        background = Blitbuffer.COLOR_WHITE, bordersize = 0, padding = 0,
        width = size.w, height = size.h,
        CenterContainer:new{ dimen = size, page },
    }
end

function ClockView:refresh()
    local date = os.date("*t")
    local size = Screen:getSize()
    local key = string.format("%04d%03d%02d%02d:%s:%d:%d", date.year, date.yday,
        date.hour, date.min, self.override or "", size.w, size.h)
    if key == self.current_key then return end
    self.current_key = key
    local locales = self.manifest.locales
    local locale = self.override or locales[self.manifest.mode == "rotate"
        and (date.hour * 60 + date.min) % #locales + 1 or 1]
    local data = self:getCatalogue(locale)
    local row = Catalogue.select(self.manifest, { [locale] = data }, date, locale)
    if not row or type(row.quote) ~= "string" then
        row = { quote = "Catalogue unavailable: " .. locale, title = "", author = "" }
    end
    self:render(row, date, locale)
    -- The whole page changes once a minute. Flashing also clears residual
    -- strokes on e-ink screens when the new quote is shorter.
    UIManager:setDirty(self, "flashui")
end

function ClockView:showLanguages(page)
    local labels = controlsText()
    local locales = self.manifest.locales
    local dialog
    local buttons = {}
    local function selectLocale(locale)
        self.override = locale
        UIManager:close(dialog)
        self.menu_open = false
        self.current_key = nil
        self:refresh()
    end
    local function option(label, locale)
        local selected = self.override == locale
        buttons[#buttons + 1] = {{ text = (selected and "• " or "") .. label,
            callback = function() selectLocale(locale) end }}
    end
    option(labels.auto, nil)
    local per_page = 5
    for i = (page - 1) * per_page + 1, math.min(page * per_page, #locales) do
        local locale = locales[i]
        local name = self.manifest.names and self.manifest.names[locale] or locale
        option(name, locale)
    end
    local navigation = {}
    local function goTo(next_page)
        UIManager:close(dialog)
        self:showLanguages(next_page)
    end
    if page > 1 then
        navigation[#navigation + 1] = { text = labels.previous, callback = function() goTo(page - 1) end }
    end
    if page * per_page < #locales then
        navigation[#navigation + 1] = { text = labels.next, callback = function() goTo(page + 1) end }
    end
    if #navigation > 0 then buttons[#buttons + 1] = navigation end
    buttons[#buttons + 1] = {{ text = labels.back, callback = function()
        UIManager:close(dialog)
        self.menu_open = false
        self:showControls()
    end }}
    dialog = ButtonDialog:new{ title = labels.language, buttons = buttons, dismissable = false }
    UIManager:show(dialog)
end

function ClockView:showControls()
    if self.menu_open then return end
    self.menu_open = true
    local dialog
    local function close()
        UIManager:close(dialog)
        self.menu_open = false
        UIManager:setDirty(self, "flashui")
    end
    local labels = controlsText()
    dialog = ButtonDialog:new{
        title = labels.title,
        buttons = {
            {{ text = self.running and labels.pause or labels.resume, callback = function()
                close()
                self.running = not self.running
                if self.running then
                    self.current_key = nil
                    self:refresh()
                    UIManager:scheduleIn(1, self.tick)
                else
                    UIManager:unschedule(self.tick)
                end
            end }},
            {{ text = labels.language .. ": " .. (self.override or labels.auto), callback = function()
                UIManager:close(dialog)
                self:showLanguages(1)
            end }},
            {{ text = labels.exit, callback = function() close(); UIManager:close(self) end }},
            {{ text = labels.close, callback = close }},
        },
        dismissable = false,
    }
    UIManager:show(dialog)
end

function ClockView:onCloseWidget()
    self.running = false
    UIManager:unschedule(self.tick)
    if self[1] then self[1]:free(); self[1] = nil end
    UIManager:setDirty(nil, "full")
end

local Plugin = WidgetContainer:extend{ name = "literatureclocktext" }
function Plugin:init()
    self.ui.menu:registerToMainMenu(self)
end
function Plugin:addToMainMenu(items)
    items.literatureclocktext = {
        text = "Literature Clock Text (prototype)",
        callback = function()
            local manifest = readManifest()
            if not manifest then
                UIManager:show(InfoMessage:new{ text = "Missing or invalid data/manifest.json in literatureclocktext.koplugin." })
                return
            end
            UIManager:show(ClockView:new{ manifest = manifest })
        end,
    }
end
return Plugin
