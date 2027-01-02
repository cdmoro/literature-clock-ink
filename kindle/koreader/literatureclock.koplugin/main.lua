local WidgetContainer = require("ui/widget/container/widgetcontainer")
local InputContainer = require("ui/widget/container/inputcontainer")
local ImageWidget = require("ui/widget/imagewidget")
local ButtonDialog = require("ui/widget/buttondialog")
local InfoMessage = require("ui/widget/infomessage")
local UIManager = require("ui/uimanager")
local Screen = require("device").screen
local Device = require("device")
local JSON = require("json")
local directory = debug.getinfo(1, "S").source:match("^@(.*/)") or ""
local Awake = dofile(directory .. "awake.lua")
local TextView = dofile(directory .. "textview.lua")
local TextCatalogue = dofile(directory .. "textcatalogue.lua")
local activeClockView

-- Keep generated images separate from the plugin so they can be replaced.
local ROOT = (G_reader_settings and G_reader_settings:readSetting("literatureclock_root"))
    or (Device:isKindle() and "/mnt/us/LiteratureClock"
        or require("datastorage"):getDataDir() .. "/LiteratureClock")

local labels = {
    ["es-ES"] = {"Iniciar reloj", "Pausar", "Reanudar", "Salir del reloj", "Cerrar menú", "No se encontraron las imágenes del reloj.", "Cambiar reloj", "Anterior", "Siguiente", "Cerrar", "Elegir un reloj", "Literature Clock", "No hay relojes instalados."},
    ["en-US"] = {"Start clock", "Pause", "Resume", "Exit clock", "Close menu", "Clock images not found.", "Change clock", "Previous", "Next", "Close", "Choose a clock", "Literature Clock", "No clocks installed."},
    ["en-GB"] = {"Start clock", "Pause", "Resume", "Exit clock", "Close menu", "Clock images not found.", "Change clock", "Previous", "Next", "Close", "Choose a clock", "Literature Clock", "No clocks installed."},
    ["de-DE"] = {"Uhr starten", "Pausieren", "Fortsetzen", "Beenden", "Menü schließen", "Uhrbilder fehlen.", "Uhr wechseln", "Zurück", "Weiter", "Schließen", "Uhr auswählen", "Literature Clock", "Keine Uhren installiert."},
    ["fr-FR"] = {"Démarrer l’horloge", "Pause", "Reprendre", "Quitter", "Fermer le menu", "Images de l’horloge introuvables.", "Changer d’horloge", "Précédent", "Suivant", "Fermer", "Choisir une horloge", "Literature Clock", "Aucune horloge installée."},
    ["it-IT"] = {"Avvia orologio", "Pausa", "Riprendi", "Esci", "Chiudi menu", "Immagini dell’orologio mancanti.", "Cambia orologio", "Precedente", "Successivo", "Chiudi", "Scegli un orologio", "Literature Clock", "Nessun orologio installato."},
    ["pt-BR"] = {"Iniciar relógio", "Pausar", "Retomar", "Sair", "Fechar menu", "Imagens do relógio não encontradas.", "Trocar relógio", "Anterior", "Próximo", "Fechar", "Escolher relógio", "Literature Clock", "Nenhum relógio instalado."},
    ["pt-PT"] = {"Iniciar relógio", "Pausar", "Retomar", "Sair", "Fechar menu", "Imagens do relógio não encontradas.", "Mudar de relógio", "Anterior", "Seguinte", "Fechar", "Escolher relógio", "Literature Clock", "Nenhum relógio instalado."},
    ["pl-PL"] = {"Uruchom zegar", "Pauza", "Wznów", "Wyjdź", "Zamknij menu", "Brak obrazów zegara.", "Zmień zegar", "Wstecz", "Dalej", "Zamknij", "Wybierz zegar", "Literature Clock", "Brak zainstalowanych zegarów."},
    ["ru-RU"] = {"Запустить часы", "Пауза", "Продолжить", "Выход", "Закрыть меню", "Изображения часов не найдены.", "Сменить часы", "Назад", "Далее", "Закрыть", "Выберите часы", "Literature Clock", "Нет установленных часов."},
    ["ar-AE"] = {"تشغيل الساعة", "إيقاف مؤقت", "استئناف", "خروج", "إغلاق القائمة", "صور الساعة غير موجودة.", "تغيير الساعة", "السابق", "التالي", "إغلاق", "اختيار ساعة", "Literature Clock", "لا توجد ساعات مثبتة."},
    ["he-IL"] = {"הפעלת השעון", "השהיה", "המשך", "יציאה", "סגירת תפריט", "תמונות השעון לא נמצאו.", "החלפת שעון", "הקודם", "הבא", "סגירה", "בחירת שעון", "Literature Clock", "לא הותקנו שעונים."},
    ["ja-JP"] = {"時計を開始", "一時停止", "再開", "終了", "メニューを閉じる", "時計の画像が見つかりません。", "時計を変更", "前へ", "次へ", "閉じる", "時計を選択", "Literature Clock", "時計がインストールされていません。"},
    ["ko-KR"] = {"시계 시작", "일시 정지", "재개", "종료", "메뉴 닫기", "시계 이미지를 찾을 수 없습니다.", "시계 변경", "이전", "다음", "닫기", "시계 선택", "Literature Clock", "설치된 시계가 없습니다."},
    ["zh-CN"] = {"启动时钟", "暂停", "继续", "退出", "关闭菜单", "找不到时钟图片。", "切换时钟", "上一页", "下一页", "关闭", "选择时钟", "Literature Clock", "未安装时钟。"},
    ["el-GR"] = {"Έναρξη ρολογιού", "Παύση", "Συνέχιση", "Έξοδος", "Κλείσιμο μενού", "Δεν βρέθηκαν εικόνες ρολογιού.", "Αλλαγή ρολογιού", "Προηγούμενο", "Επόμενο", "Κλείσιμο", "Επιλογή ρολογιού", "Literature Clock", "Δεν υπάρχουν εγκατεστημένα ρολόγια."},
    ["eo"] = {"Lanĉi horloĝon", "Paŭzi", "Daŭrigi", "Eliri", "Fermi menuon", "Bildoj de la horloĝo mankas.", "Ŝanĝi horloĝon", "Antaŭa", "Sekva", "Fermi", "Elekti horloĝon", "Literature Clock", "Neniu horloĝo instalita."},
}

local function deviceTexts()
    local language = G_reader_settings and G_reader_settings:readSetting("language") or "en"
    language = tostring(language):lower():gsub("_", "-")
    for locale, texts in pairs(labels) do
        if locale:lower() == language or locale:sub(1, 2):lower() == language:sub(1, 2) then return texts end
    end
    return labels["en-US"]
end

local function readConfig(root)
    local file = io.open(root .. "/player.conf", "r")
    if not file then return nil end
    local mode = file:read("*l")
    local line = file:read("*l") or ""
    file:close()
    if mode ~= "single" and mode ~= "rotate" then return nil end
    local locales = {}
    for locale in line:gmatch("%S+") do
        if not labels[locale] then return nil end
        locales[#locales + 1] = locale
    end
    if #locales == 0 then return nil end
    return { mode = mode, locales = locales, root = root }
end

local function imagePaths(config, date)
    local index = 1
    if config.mode == "rotate" then
        index = (date.hour * 60 + date.min) % #config.locales + 1
    end
    local locale = config.locales[index]
    -- Counts are optional so older image packs remain usable.
    config.counts = config.counts or {}
    if not config.counts[locale] then
        local counts = {}
        local file = io.open(config.root .. "/" .. locale .. "/counts.txt", "r")
        if file then
            for line in file:lines() do
                counts[#counts + 1] = math.max(1, tonumber(line) or 1)
            end
            file:close()
        end
        config.counts[locale] = counts
    end
    local minute = date.hour * 60 + date.min
    local count = config.counts[locale][minute + 1] or 1
    -- Stable for the entire minute and varied across days.
    local seed = ((date.year * 366 + (date.yday or 1)) * 1440 + minute) % 2147483647
    seed = (seed * 48271) % 2147483647
    seed = (seed * 48271) % 2147483647
    local base = string.format("%s/%s/%02d%02d", config.root, locale, date.hour, date.min)
    local paths = {}
    local first = seed % count + 1
    for offset = 0, count - 1 do
        local variant = (first - 1 + offset) % count + 1
        paths[#paths + 1] = base .. "-" .. variant .. ".png"
    end
    -- Older collections used an unnumbered image for the first quote.
    if count == 1 then paths[#paths + 1] = base .. ".png" end
    return paths
end

local function findImage(config, date)
    local paths = imagePaths(config, date)
    for _, path in ipairs(paths) do
        local file = io.open(path, "rb")
        if file then
            file:close()
            return path, paths[1]
        end
    end
    return nil, paths[1]
end

local installedClocks, chooseClock, buildSleepScreenChild

local ClockView = InputContainer:extend{
    covers_fullscreen = true,
}

function ClockView:init()
    self.dimen = Screen:getSize()
    self.running = true
    self.awake = Awake:new()
    self.awake:enable()
    self.tick = function()
        if not self.running then return end
        if not self.menu_open then self:refresh() end
        UIManager:scheduleIn(1, self.tick)
    end
    -- The caller checks the first image before showing the view.
    self:refresh(true)
    activeClockView = self
    self:registerTouchZones({{
        id = "literary_clock_controls",
        ges = "tap",
        screen_zone = { ratio_x = 0, ratio_y = 0, ratio_w = 1, ratio_h = 1 },
        handler = function()
            self:showControls()
            return true
        end,
    }})
    UIManager:scheduleIn(1, self.tick)
end

function ClockView:refresh(initial)
    local date = os.date("*t")
    local path, missing = findImage(self.config, date)
    local target = path or ("missing:" .. missing)
    if path and target == self.current_path then return end
    if not path then
        if target == self.current_path and self.missing_message then return end
        if self[1] then self[1]:free(); self[1] = nil end
        if not self.missing_message then
            self.missing_message = InfoMessage:new{ text = self.texts[6] .. "\n" .. missing }
            UIManager:show(self.missing_message)
        end
        self.current_path = target
        return
    end
    if self.missing_message then
        UIManager:close(self.missing_message)
        self.missing_message = nil
    end
    if self[1] then self[1]:free() end
    self[1] = ImageWidget:new{
        file = path,
        width = self.dimen.w,
        height = self.dimen.h,
        scale_factor = 0,
    }
    self.current_path = path
    -- Force a full first paint: older e-ink devices can otherwise show the
    -- previous screen until a later partial refresh happens.
    UIManager:setDirty(self, initial and "flashui" or "ui")
end

function ClockView:showControls()
    if self.menu_open then return end
    self.menu_open = true
    local dialog
    local function dismiss()
        UIManager:close(dialog)
        self.menu_open = false
    end
    dialog = ButtonDialog:new{
        title = self.texts[12],
        buttons = {
            {{ text = self.running and self.texts[2] or self.texts[3], callback = function()
                self.running = not self.running
                dismiss()
                if self.running then
                    self.awake:enable()
                    self.current_path = nil
                    self:refresh()
                    UIManager:scheduleIn(1, self.tick)
                else
                    self.awake:disable()
                    UIManager:unschedule(self.tick)
                end
            end }},
            {{ text = self.texts[4], callback = function()
                dismiss()
                UIManager:close(self)
            end }},
            {{ text = self.texts[7], callback = function()
                dismiss()
                UIManager:close(self)
                local clocks = installedClocks()
                if #clocks > 0 then chooseClock(clocks, 1) end
            end }},
            {{ text = self.awake:label(), callback = function()
                local enabled = self.awake:toggle()
                if enabled and self.running then self.awake:enable() end
                dismiss()
                self:showControls()
            end }},
            {{ text = ((deviceTexts()[1]:match("Iniciar") and "Reloj en pantalla de reposo: " or "Clock on sleep screen: ")
                .. ((G_reader_settings and G_reader_settings:readSetting("literatureclock_sleep_screen") == true)
                    and (deviceTexts()[1]:match("Iniciar") and "Activado" or "On")
                    or (deviceTexts()[1]:match("Iniciar") and "Desactivado" or "Off"))), callback = function()
                local enabled = not (G_reader_settings and G_reader_settings:readSetting("literatureclock_sleep_screen") == true)
                if G_reader_settings then G_reader_settings:saveSetting("literatureclock_sleep_screen", enabled) end
                dismiss()
                self:showControls()
            end }},
            {{ text = self.texts[5], callback = dismiss }},
        },
        dismissable = false,
    }
    UIManager:show(dialog)
end

function ClockView:onCloseWidget()
    if activeClockView == self then activeClockView = nil end
    if self.awake then self.awake:disable() end
    self.running = false
    UIManager:unschedule(self.tick)
    if self[1] then
        self[1]:free()
        self[1] = nil
    end
    if self.missing_message then
        UIManager:close(self.missing_message)
        self.missing_message = nil
    end
    -- The clock covers the full screen; repaint the interface underneath it
    -- with a full e-ink refresh when the clock is closed or switched.
    UIManager:setDirty(nil, "full")
end

local LiteratureClock = WidgetContainer:extend{ name = "literatureclock" }

function LiteratureClock:init()
    self.ui.menu:registerToMainMenu(self)
    local ok, Screensaver = pcall(require, "ui/screensaver")
    if ok and Screensaver then
        self.orig_screensaver_show = Screensaver.show
        local plugin = self
        Screensaver.show = function(ss)
            local enabled = G_reader_settings and G_reader_settings:readSetting("literatureclock_sleep_screen") == true
            local child = enabled and buildSleepScreenChild() or nil
            if enabled and child then
                local ScreenSaverWidget = require("ui/widget/screensaverwidget")
                local Blitbuffer = require("ffi/blitbuffer")
                ss.screensaver_widget = ScreenSaverWidget:new{
                    widget = child, background = Blitbuffer.COLOR_WHITE, covers_fullscreen = true,
                }
                ss.screensaver_widget.modal = true
                ss.screensaver_widget.dithered = true
                UIManager:show(ss.screensaver_widget, "full")
                return
            end
            return plugin.orig_screensaver_show(ss)
        end
    end
end

function LiteratureClock:onResume()
    if not activeClockView then return end
    -- KOReader may close the sleep-screen wrapper (and its child) on wake.
    -- Rebuild the current minute so the open clock is ready to keep running.
    if activeClockView.current_key ~= nil then activeClockView.current_key = nil end
    if activeClockView.current_path ~= nil then activeClockView.current_path = nil end
    if type(activeClockView.refresh) == "function" then activeClockView:refresh() end
end

-- Collections can live directly in LiteratureClock or in their own folders.
installedClocks = function()
    local clocks = {}
    local function add(root, fallback)
        local config = readConfig(root)
        if not config then
            local file = io.open(root .. "/manifest.json", "rb")
            if not file then return end
            local raw = file:read("*all")
            file:close()
            local ok, manifest = pcall(JSON.decode, raw)
            if not ok or type(manifest) ~= "table" or manifest.format ~= "text"
                or manifest.version ~= 1 or type(manifest.locales) ~= "table"
                or #manifest.locales == 0 then return end
            for _, locale in ipairs(manifest.locales) do
                if type(locale) ~= "string" or not locale:match("^[%w%-]+$") then return end
            end
            TextCatalogue.discover(manifest, root)
            config = { kind = "text", manifest = manifest, root = root }
        end
        local name = fallback
        clocks[#clocks + 1] = { name = name, config = config }
    end
    add(ROOT, "Default clock")
    local directory = ROOT
    -- Discover collections without LuaFileSystem, which is not bundled by
    -- every KOReader build. A directory listing is enough; readConfig filters
    -- out entries that are not clock collections.
    local pipe = io.popen('ls -1 "' .. directory .. '" 2>/dev/null')
    if pipe then
        local names = {}
        for name in pipe:lines() do
            if name ~= "." and name ~= ".." then names[#names + 1] = name end
        end
        pipe:close()
        table.sort(names)
        for _, name in ipairs(names) do
            local readable = name:gsub("[-_]+", " "):match("^%s*(.-)%s*$")
            add(directory .. "/" .. name, readable ~= "" and readable or name)
        end
    end
    return clocks
end

local function openClock(config)
    if G_reader_settings and config.root then
        G_reader_settings:saveSetting("literatureclock_selected_root", config.root)
    end
    if config.kind == "text" then
        activeClockView = TextView:new{
            manifest = config.manifest, data_dir = config.root,
            changeClock = function()
                local clocks = installedClocks()
                if #clocks > 0 then chooseClock(clocks, 1) end
            end,
        }
        local view = activeClockView
        local on_close = view.onCloseWidget
        view.onCloseWidget = function(widget, ...)
            if activeClockView == view then activeClockView = nil end
            if on_close then return on_close(widget, ...) end
        end
        UIManager:show(activeClockView)
        return
    end
    activeClockView = ClockView:new{
        config = config,
        texts = deviceTexts(),
    }
    UIManager:show(activeClockView)
end

buildSleepScreenChild = function()
    local clocks = installedClocks()
    local wanted = G_reader_settings and G_reader_settings:readSetting("literatureclock_selected_root")
    local config
    for _, clock in ipairs(clocks) do
        if clock.config.root == wanted then config = clock.config; break end
    end
    config = config or (clocks[1] and clocks[1].config)
    if not config then return nil end
    if config.kind == "text" then
        local view = TextView:new{
            manifest = config.manifest, data_dir = config.root, screensaver_mode = true,
        }
        return view[1]
    end
    local path = findImage(config, os.date("*t"))
    if not path then return nil end
    return ImageWidget:new{ file = path, width = Screen:getWidth(), height = Screen:getHeight(), scale_factor = 0 }
end

chooseClock = function(clocks, page)
    -- Page the list so it also fits small e-ink screens.
    local per_page = 6
    local dialog
    local buttons = {}
    for index = (page - 1) * per_page + 1, math.min(page * per_page, #clocks) do
        local clock = clocks[index]
        buttons[#buttons + 1] = {{ text = clock.name, callback = function()
            UIManager:close(dialog)
            openClock(clock.config)
        end }}
    end
    local navigation = {}
    if page > 1 then
        navigation[#navigation + 1] = { text = deviceTexts()[8], callback = function()
            UIManager:close(dialog)
            chooseClock(clocks, page - 1)
        end }
    end
    if page * per_page < #clocks then
        navigation[#navigation + 1] = { text = deviceTexts()[9], callback = function()
            UIManager:close(dialog)
            chooseClock(clocks, page + 1)
        end }
    end
    if #navigation > 0 then buttons[#buttons + 1] = navigation end
    buttons[#buttons + 1] = {{ text = deviceTexts()[10], callback = function() UIManager:close(dialog) end }}
    dialog = ButtonDialog:new{ title = deviceTexts()[11], buttons = buttons }
    UIManager:show(dialog)
end

function LiteratureClock:addToMainMenu(items)
    items.literatureclock = {
        text = deviceTexts()[12],
        callback = function()
            local clocks = installedClocks()
            if #clocks == 0 then
                UIManager:show(InfoMessage:new{
                    text = deviceTexts()[13] .. "\n" .. ROOT .. "/",
                })
            elseif #clocks == 1 then
                openClock(clocks[1].config)
            else
                chooseClock(clocks, 1)
            end
        end,
    }
    local sleep_enabled = G_reader_settings and G_reader_settings:readSetting("literatureclock_sleep_screen") == true
    items.literatureclock_sleep_screen = {
        text = (deviceTexts()[1]:match("Iniciar") and "Reloj en pantalla de reposo: " or "Clock on sleep screen: ")
            .. (sleep_enabled and "On" or "Off"),
        callback = function()
            if G_reader_settings then G_reader_settings:saveSetting("literatureclock_sleep_screen", not sleep_enabled) end
            UIManager:setDirty("all", "ui")
        end,
    }
end

return LiteratureClock
