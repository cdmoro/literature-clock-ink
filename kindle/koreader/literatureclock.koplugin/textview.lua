local InputContainer = require("ui/widget/container/inputcontainer")
local CenterContainer = require("ui/widget/container/centercontainer")
local FrameContainer = require("ui/widget/container/framecontainer")
local Blitbuffer = require("ffi/blitbuffer")
local VerticalGroup = require("ui/widget/verticalgroup")
local VerticalSpan = require("ui/widget/verticalspan")
local HorizontalGroup = require("ui/widget/horizontalgroup")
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
local Catalogue = dofile(directory .. "textcatalogue.lua")
local QuoteFormat = dofile(directory .. "quoteformat.lua")
local Awake = dofile(directory .. "awake.lua")
local Decorate = dofile(directory .. "decoration.lua")

local pausedLabels = {
    ar = "متوقف مؤقتًا", de = "PAUSIERT", el = "ΣΕ ΠΑΥΣΗ", en = "PAUSED",
    eo = "PAŬZITA", es = "PAUSADO", fr = "EN PAUSE", he = "מושהה",
    it = "IN PAUSA", ja = "一時停止中", ko = "일시 정지", pl = "WSTRZYMANO",
    pt = "EM PAUSA", ru = "ПАУЗА", zh = "已暂停",
}

local function controlsText()
    local language = G_reader_settings and G_reader_settings:readSetting("language") or "en"
    language = tostring(language):lower():gsub("_", "-"):match("^[a-z]+") or "en"
    local paused = pausedLabels[language] or pausedLabels.en
    if tostring(language):lower():match("^es") then
        return {
            title = "Reloj literario",
            pause = "Pausar", resume = "Reanudar", language = "Idioma",
        settings = "Ajustes", bold = "Negrita", enabled = "Activada", disabled = "Desactivada",
        sleep_clock = "Reloj en pantalla de reposo",
            exit = "Salir del reloj", close = "Cerrar menú", random = "Aleatorio", change = "Cambiar reloj",
            paused = paused,
            text = "Texto", header = "Cabecera", attribution = "Atribución",
            visible = "Visible", hidden = "Oculta", left = "Izquierda", center = "Centro", right = "Derecha",
            font = "Fuente", previous = "Anterior", next = "Siguiente",
            serif = "Serif", sans = "Sans", monospace = "Monoespaciada",
            previous = "Anterior", next = "Siguiente", back = "Volver",
        }
    end
    return {
        title = "Literature Clock",
        pause = "Pause", resume = "Resume", language = "Language",
        settings = "Settings", bold = "Bold", enabled = "On", disabled = "Off",
        sleep_clock = "Clock on sleep screen",
        exit = "Exit clock", close = "Close menu", random = "Random", change = "Change clock",
        paused = paused,
        text = "Text", header = "Header", attribution = "Attribution",
        visible = "Visible", hidden = "Hidden", left = "Left", center = "Center", right = "Right",
        font = "Font", previous = "Previous", next = "Next",
        serif = "Serif", sans = "Sans", monospace = "Monospace",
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

local ClockView = InputContainer:extend{ covers_fullscreen = true }

function ClockView:init()
    self.dimen = Screen:getSize()
    self.running = true
    if not self.screensaver_mode then
        self.awake = Awake:new()
        self.awake:enable()
    end
    self.cache = {}
    self.cache_order = {}
    self.tick = function()
        if not self.running then return end
        if not self.menu_open then self:refresh() end
        UIManager:scheduleIn(1, self.tick)
    end
    self:refresh()
    if self.screensaver_mode then return end
    self:registerTouchZones({{
        id = "literature_clock_text_controls", ges = "tap",
        screen_zone = { ratio_x = 0, ratio_y = 0, ratio_w = 1, ratio_h = 1 },
        handler = function() self:showControls(); return true end,
    }})
    UIManager:scheduleIn(1, self.tick)
end

function ClockView:getCatalogue(locale)
    if self.cache[locale] then return self.cache[locale] end
    local data = readJSON(self.data_dir .. "/" .. locale .. ".json")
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
    local width = math.floor(size.w * 0.96)
    local vertical_margin = math.max(6, math.floor(size.h * 0.025))
    local rtl = locale == "ar-AE" or locale == "he-IL"
    local design = self.manifest.design or {}
    local style = self.manifest.presentation or {}
    local function alignment(value, default)
        if value == "left" or value == "center" or value == "right" then return value end
        return default
    end
    local options = self.presentation_overrides or {}
    local selected_font_path = options.font_path
    local selected_font_index = options.font_index or 0
    local selected_font_name = options.font_name or (not options.font_family and design.font_name or nil)
    local body_align = alignment(options.body_align or design.body_align or style.body_align, rtl and "right" or "left")
    local credit = design.attribution or {}
    local credit_align = alignment(options.attribution_align or credit.align or style.attribution_align, "right")
    local dark = design.theme == "dark"
    local artwork = self.manifest.background_image == "background.png"
    local colors = design.colors or {}
    local function hex(value, fallback)
        if type(value) == "string" and value:match("^#%x%x%x%x%x%x$") then return value end
        return fallback
    end
    local function gray(value)
        local n = math.floor(math.max(0, math.min(1, value)) * 255 + 0.5)
        return string.format("#%02x%02x%02x", n, n, n)
    end
    local background = hex(colors.background, dark and "#000000" or "#ffffff")
    local page_background = artwork and (dark and "#000000" or "#ffffff") or background
    local foreground = hex(colors.text, dark and "#ffffff" or "#000000")
    local ink = design.ink or 0.36
    local highlight = design.highlight or 0
    local ink_color = hex(colors.text, gray(dark and 1 - ink or ink))
    local highlight_color = hex(colors.highlight, gray(dark and 1 - highlight or highlight))
    local function box(text, points, align, box_width)
        local face = Font:getFace("cfont", points)
        if type(selected_font_path) == "string" then
            local ok, custom_face = pcall(function()
                return Font:getFace(selected_font_path, points, selected_font_index)
            end)
            if ok and custom_face then face = custom_face end
        end
        return TextBoxWidget:new{
            text = text, face = face, width = box_width or width,
            fgcolor = Blitbuffer.colorFromString(foreground),
            bgcolor = Blitbuffer.colorFromString(page_background),
            alignment = align, alignment_strict = true, para_direction_rtl = rtl,
            auto_para_direction = true, lang = locale:sub(1, 2),
        }
    end
    local short_side = math.min(size.w, size.h)
    local header_spec = design.header or { content = "time" }
    local hour = date.hour
    local time = string.format("%02d:%02d", hour, date.min)
    if header_spec.time_format == "12" then
        time = string.format("%d:%02d %s", hour % 12 == 0 and 12 or hour % 12,
            date.min, hour < 12 and "AM" or "PM")
    end
    local language = self.manifest.names and self.manifest.names[locale] or locale
    local content = options.header_visible == false and "none" or (header_spec.content or "time")
    local header_align = alignment(options.header_align or header_spec.align, "center")
    local label = ({ time = time, locale = locale, language = language,
        time_locale = time .. " · " .. locale, time_language = time .. " · " .. language,
        text = header_spec.text or "" })[content] or ""
    if content == "text" then
        for key, value in pairs({ time = time, locale = locale, language = language }) do
            label = label:gsub("{{" .. key .. "}}", function() return value end)
        end
    end
    local header, credits = nil, {}
    local header_size = math.max(14, math.floor(short_side * 0.03))
    if content ~= "none" and label ~= "" then
        local left, right = label:match("^(.-)%s*||%s*(.-)$")
        if content == "text" and left then
            header = HorizontalGroup:new{
                box(left, header_size, "left", math.floor(width / 2)),
                box(right, header_size, "right", math.ceil(width / 2)),
            }
        else
            header = box(label, header_size, header_align)
        end
    end
    local credit_size = math.max(14, math.floor(short_side * 0.028))
    local title, author = row.title or "", row.author or ""
    local credit_style = options.attribution_visible == false and "none" or (credit.style or "title_author")
    local values = credit_style == "title_author" and {title, author}
        or credit_style == "author_title" and {author, title}
        or credit_style == "inline" and {table.concat({title, author}, ", ")}
        or credit_style == "title" and {title}
        or credit_style == "author" and {author} or {}
    for _, value in ipairs(values) do
        if value ~= "" then credits[#credits + 1] = box(value, credit_size, credit_align) end
    end
    local gap = math.max(6, math.floor(size.h * 0.018))
    local fixed_height = header and header:getSize().h + gap or 0
    if #credits > 0 then fixed_height = fixed_height + gap end
    for _, item in ipairs(credits) do fixed_height = fixed_height + item:getSize().h end
    local body_height = math.max(1, size.h - vertical_margin * 2 - fixed_height)
    local prepared = QuoteFormat.prepare(row)
    -- Use a larger starting size on the text clock; the previous 7.5% made
    -- short quotes look undersized on the Kindle Paperwhite.
    -- Give the quote more of the screen and keep a visibly large minimum.
    -- Long passages are shortened while preserving their highlighted time.
    local scale = math.max(40, math.min(design.max_font_size or 160, math.floor(short_side * 0.20)))
    local minimum = math.min(scale, 56)
    local function htmlBody(count, points)
        local widget = HtmlBoxWidget:new{ dimen = Geom:new{ w = width, h = body_height } }
        local family = ({ serif = "serif", sans = "sans-serif", monospace = "monospace" })[options.font_family or design.font] or "serif"
        local font_css = ""
        if type(selected_font_path) == "string" then
            local safe_path = selected_font_path:gsub("\\", "/"):gsub("['\"\r\n]", "")
            family = "'LiteratureClockCustom', " .. family
            font_css = "@font-face { font-family: 'LiteratureClockCustom'; src: url('" .. safe_path .. "'); } "
        elseif type(selected_font_name) == "string" then
            local safe_name = selected_font_name:gsub("['\"\\]", ""):gsub("[%c;{}]", "")
            if safe_name ~= "" then family = "'" .. safe_name .. "', " .. family end
        end
        local body_bold = options.body_bold
        if body_bold == nil then body_bold = design.font_weight == "bold" end
        local weight = body_bold and "bold" or "normal"
        local css = string.format(
            font_css .. "html, body { margin:0; padding:0; background-color:%s; } body { font-family:%s; font-size:%dpt;"
            .. " font-weight:%s; color:%s; text-align:%s; }",
            page_background, family, points, weight, ink_color, body_align)
        local direction = rtl and "rtl" or "ltr"
        widget:setContent('<div dir="' .. direction .. '">'
            .. QuoteFormat.formatHTML(prepared, count, highlight_color) .. '</div>', css, points)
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
    local page = VerticalGroup:new{ align = "center", VerticalSpan:new{ width = vertical_margin } }
    if header then
        table.insert(page, header)
        table.insert(page, VerticalSpan:new{ width = gap })
    end
    table.insert(page, body_area)
    if #credits > 0 then table.insert(page, VerticalSpan:new{ width = gap }) end
    for _, item in ipairs(credits) do table.insert(page, item) end
    if not self.running then
        table.insert(page, VerticalSpan:new{ width = gap })
        table.insert(page, box(controlsText().paused, 12, "center"))
    end
    table.insert(page, VerticalSpan:new{ width = vertical_margin })
    self[1] = FrameContainer:new{
        background = Blitbuffer.colorFromString(page_background), bordersize = 0, padding = 0,
        width = size.w, height = size.h,
        CenterContainer:new{ dimen = size, page },
    }
    if artwork then
        self[1] = Decorate(self[1], self.data_dir .. "/background.png", size, dark)
    end
end

function ClockView:refresh()
    local date = os.date("*t")
    local size = Screen:getSize()
    local options = self.presentation_overrides or {}
    local option_key = table.concat({ options.body_align or "", options.header_visible == false and "0" or "1",
        options.header_align or "", options.attribution_visible == false and "0" or "1", options.attribution_align or "",
        options.font_name or "", options.font_family or "", options.font_path or "",
        options.body_bold == nil and "default" or (options.body_bold and "bold" or "regular") }, ":")
    local key = string.format("%04d%03d%02d%02d:%s:%s:%d:%d:%d", date.year, date.yday,
        date.hour, date.min, self.override or "", option_key, size.w, size.h, self.running and 1 or 0)
    if key == self.current_key then return end
    self.current_key = key
    local locale = Catalogue.locale(self.manifest, date, self.override)
    local data = self:getCatalogue(locale)
    local row = Catalogue.select(self.manifest, { [locale] = data }, date, locale)
    if not row or type(row.quote) ~= "string" then
        row = { quote = "Catalogue unavailable: " .. locale, title = "", author = "" }
    end
    self:render(row, date, locale)
    -- The whole page changes once a minute. Flashing also clears residual
    -- strokes on e-ink screens when the new quote is shorter.
    if not self.screensaver_mode then UIManager:setDirty(self, "flashui") end
end

function ClockView:showLanguages(page, onBack)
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
    option(labels.random, nil)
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
        if onBack then
            onBack()
        else
            self.menu_open = false
            self:showControls()
        end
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
    local showSettings
    local function installedFonts()
        local ok, list = pcall(require, "fontlist")
        if not ok or type(list.getFontList) ~= "function" then return {} end
        local ok_list = pcall(list.getFontList, list)
        if not ok_list then return {} end
        local names, seen = {}, {}
        for name, faces in pairs(list.fontnames or {}) do
            if type(name) == "string" and name ~= "" and type(faces) == "table" and not seen[name] then
                local face = faces[1]
                if type(face) == "table" and type(face.path) == "string" then
                    seen[name] = true
                    names[#names + 1] = { name = name, path = face.path, index = face.index or 0 }
                end
            end
        end
        table.sort(names, function(a, b) return a.name:lower() < b.name:lower() end)
        return names
    end
    local function showFonts(page)
        local names = installedFonts()
        local design = self.manifest.design or {}
        local per_page, buttons, dialog = 6, {}, nil
        local choices = {
            { label = labels.serif, family = "serif" },
            { label = labels.sans, family = "sans" },
            { label = labels.monospace, family = "monospace" },
        }
        for _, font in ipairs(names) do
            choices[#choices + 1] = { label = font.name, name = font.name, path = font.path, index = font.index }
        end
        local current = self.presentation_overrides.font_name or self.presentation_overrides.font_family
        if type(current) ~= "string" then current = design.font_name end
        if type(current) ~= "string" then current = design.font end
        if type(current) ~= "string" then current = "serif" end
        local function select(choice)
            self.presentation_overrides.font_name = choice.name
            self.presentation_overrides.font_family = choice.family
            self.presentation_overrides.font_path = choice.path
            self.presentation_overrides.font_index = choice.index
            self.current_key = nil
            UIManager:close(dialog); self.menu_open = false; self:refresh()
        end
        for i = (page - 1) * per_page + 1, math.min(page * per_page, #choices) do
            local choice = choices[i]
            local value = choice.name or choice.family
            buttons[#buttons + 1] = {{ text = (current == value and "• " or "") .. choice.label,
                callback = function() select(choice) end }}
        end
        local navigation = {}
        if page > 1 then navigation[#navigation + 1] = { text = labels.previous, callback = function()
            UIManager:close(dialog); showFonts(page - 1)
        end } end
        if page * per_page < #choices then navigation[#navigation + 1] = { text = labels.next, callback = function()
            UIManager:close(dialog); showFonts(page + 1)
        end } end
        if #navigation > 0 then buttons[#buttons + 1] = navigation end
        buttons[#buttons + 1] = {{ text = labels.back, callback = function()
            UIManager:close(dialog); showSettings()
        end }}
        dialog = ButtonDialog:new{ title = labels.font, buttons = buttons, dismissable = false }
        UIManager:show(dialog)
    end
    self.presentation_overrides = self.presentation_overrides or {}
    local options = self.presentation_overrides
    local design, presentation = self.manifest.design or {}, self.manifest.presentation or {}
    local credit_spec = design.attribution or {}
    local body_default = design.body_align or presentation.body_align or "left"
    local header_default = (design.header or {}).align or "center"
    local credit_default = credit_spec.align or presentation.attribution_align or "right"
    local function currentFontLabel()
        local value = options.font_name
        if type(value) ~= "string" then value = options.font_family end
        if type(value) ~= "string" then value = design.font_name end
        if type(value) ~= "string" then value = design.font end
        if type(value) ~= "string" then value = "serif" end
        return value
    end
    local buttons = {
            {{ text = self.running and labels.pause or labels.resume, callback = function()
                close()
                self.running = not self.running
                self.current_key = nil
                self:refresh()
                if self.running then
                    self.awake:enable()
                    self.current_key = nil
                    self:refresh()
                    UIManager:scheduleIn(1, self.tick)
                else
                    self.awake:disable()
                    UIManager:unschedule(self.tick)
                end
            end }},
    }
    buttons[#buttons + 1] = {{ text = labels.settings, callback = function() showSettings() end }}
    if self.changeClock then
        buttons[#buttons + 1] = {{ text = labels.change, callback = function()
            close()
            UIManager:close(self)
            self.changeClock()
        end }}
    end
    buttons[#buttons + 1] = {{ text = labels.close, callback = close }}
    buttons[#buttons + 1] = {{ text = labels.exit, callback = function() close(); UIManager:close(self) end }}
    dialog = ButtonDialog:new{
        title = labels.title,
        buttons = buttons,
        dismissable = false,
    }
    UIManager:show(dialog)

    showSettings = function()
        if dialog then UIManager:close(dialog); dialog = nil end
        local settings_dialog
        local settings_buttons = {}
        local function refreshSettings()
            self.current_key = nil
            self:refresh()
            if settings_dialog then UIManager:close(settings_dialog); settings_dialog = nil end
            showSettings()
        end
        local function cycleSetting(key, choices, default)
            local current = options[key] or default
            local index = 1
            for i, value in ipairs(choices) do if value == current then index = i end end
            options[key] = choices[index % #choices + 1]
            refreshSettings()
        end
        settings_buttons[#settings_buttons + 1] = {{ text = labels.text .. ": " .. (options.body_align or body_default), callback = function()
            cycleSetting("body_align", { "left", "center", "right" }, body_default)
        end }}
        if #self.manifest.locales > 1 then
            local language = self.override and self.manifest.names and self.manifest.names[self.override]
                or self.override or labels.random
            settings_buttons[#settings_buttons + 1] = {{ text = labels.language .. ": " .. language, callback = function()
                UIManager:close(settings_dialog); settings_dialog = nil
                self:showLanguages(1, function()
                    self.menu_open = true
                    showSettings()
                end)
            end }}
        end
        local header_state = options.header_visible == false and "hidden" or (options.header_align or header_default)
        settings_buttons[#settings_buttons + 1] = {{ text = labels.header .. ": " .. (header_state == "hidden" and labels.hidden or labels[header_state]), callback = function()
            local choices = { "center", "right", "left", "hidden" }
            local index = 1
            for i, value in ipairs(choices) do if value == header_state then index = i end end
            local next_value = choices[index % #choices + 1]
            options.header_visible = next_value ~= "hidden"
            if next_value ~= "hidden" then options.header_align = next_value end
            refreshSettings()
        end }}
        local attribution_state = options.attribution_visible == false and "hidden" or (options.attribution_align or credit_default)
        settings_buttons[#settings_buttons + 1] = {{ text = labels.attribution .. ": " .. (attribution_state == "hidden" and labels.hidden or labels[attribution_state]), callback = function()
            local choices = { "center", "right", "left", "hidden" }
            local index = 1
            for i, value in ipairs(choices) do if value == attribution_state then index = i end end
            local next_value = choices[index % #choices + 1]
            options.attribution_visible = next_value ~= "hidden"
            if next_value ~= "hidden" then options.attribution_align = next_value end
            refreshSettings()
        end }}
        local sleep_enabled = G_reader_settings and G_reader_settings:readSetting("literatureclock_sleep_screen") == true
        settings_buttons[#settings_buttons + 1] = {{ text = labels.sleep_clock .. ": " .. (sleep_enabled and labels.enabled or labels.disabled), callback = function()
            sleep_enabled = not sleep_enabled
            if G_reader_settings then G_reader_settings:saveSetting("literatureclock_sleep_screen", sleep_enabled) end
            refreshSettings()
        end }}
        local bold = options.body_bold
        if bold == nil then bold = design.font_weight == "bold" end
        settings_buttons[#settings_buttons + 1] = {{ text = labels.bold .. ": " .. (bold and labels.enabled or labels.disabled), callback = function()
            options.body_bold = not bold
            refreshSettings()
        end }}
        settings_buttons[#settings_buttons + 1] = {{ text = labels.font .. ": " .. currentFontLabel(), callback = function()
            UIManager:close(settings_dialog); settings_dialog = nil
            showFonts(1)
        end }}
        settings_buttons[#settings_buttons + 1] = {{ text = self.awake:label(), callback = function()
            local enabled = self.awake:toggle()
            if enabled and self.running then self.awake:enable() end
            UIManager:close(settings_dialog); settings_dialog = nil
            showSettings()
        end }}
        settings_buttons[#settings_buttons + 1] = {{ text = labels.back, callback = function()
            UIManager:close(settings_dialog); settings_dialog = nil
            self.menu_open = false
            self:showControls()
        end }}
        settings_dialog = ButtonDialog:new{ title = labels.settings, buttons = settings_buttons, dismissable = false }
        UIManager:show(settings_dialog)
    end
end

function ClockView:onCloseWidget()
    if self.awake then self.awake:disable() end
    self.running = false
    UIManager:unschedule(self.tick)
    if self[1] then self[1]:free(); self[1] = nil end
    UIManager:setDirty(nil, "full")
end


return ClockView
