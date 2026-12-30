local WidgetContainer = require("ui/widget/container/widgetcontainer")
local InputContainer = require("ui/widget/container/inputcontainer")
local ImageWidget = require("ui/widget/imagewidget")
local ButtonDialog = require("ui/widget/buttondialog")
local InfoMessage = require("ui/widget/infomessage")
local UIManager = require("ui/uimanager")
local Screen = require("device").screen
local lfs = require("lfs")
local _ = require("gettext")

-- Keep generated images separate from the plugin so they can be replaced.
local ROOT = "/mnt/us/LiteratureClock"

local labels = {
    ["es-ES"] = {"Iniciar reloj", "Pausar", "Reanudar", "Salir", "Cerrar menú", "No se encontraron las imágenes del reloj."},
    ["en-US"] = {"Start clock", "Pause", "Resume", "Exit", "Close menu", "Clock images not found."},
    ["en-GB"] = {"Start clock", "Pause", "Resume", "Exit", "Close menu", "Clock images not found."},
    ["de-DE"] = {"Uhr starten", "Pausieren", "Fortsetzen", "Beenden", "Menü schließen", "Uhrbilder fehlen."},
    ["fr-FR"] = {"Démarrer l’horloge", "Pause", "Reprendre", "Quitter", "Fermer le menu", "Images de l’horloge introuvables."},
    ["it-IT"] = {"Avvia orologio", "Pausa", "Riprendi", "Esci", "Chiudi menu", "Immagini dell’orologio mancanti."},
    ["pt-BR"] = {"Iniciar relógio", "Pausar", "Retomar", "Sair", "Fechar menu", "Imagens do relógio não encontradas."},
    ["pt-PT"] = {"Iniciar relógio", "Pausar", "Retomar", "Sair", "Fechar menu", "Imagens do relógio não encontradas."},
    ["pl-PL"] = {"Uruchom zegar", "Pauza", "Wznów", "Wyjdź", "Zamknij menu", "Brak obrazów zegara."},
    ["ru-RU"] = {"Запустить часы", "Пауза", "Продолжить", "Выход", "Закрыть меню", "Изображения часов не найдены."},
    ["ar-AE"] = {"تشغيل الساعة", "إيقاف مؤقت", "استئناف", "خروج", "إغلاق القائمة", "صور الساعة غير موجودة."},
    ["he-IL"] = {"הפעלת השעון", "השהיה", "המשך", "יציאה", "סגירת תפריט", "תמונות השעון לא נמצאו."},
    ["ja-JP"] = {"時計を開始", "一時停止", "再開", "終了", "メニューを閉じる", "時計の画像が見つかりません。"},
    ["ko-KR"] = {"시계 시작", "일시 정지", "재개", "종료", "메뉴 닫기", "시계 이미지를 찾을 수 없습니다."},
    ["zh-CN"] = {"启动时钟", "暂停", "继续", "退出", "关闭菜单", "找不到时钟图片。"},
    ["el-GR"] = {"Έναρξη ρολογιού", "Παύση", "Συνέχιση", "Έξοδος", "Κλείσιμο μενού", "Δεν βρέθηκαν εικόνες ρολογιού."},
    ["eo"] = {"Lanĉi horloĝon", "Paŭzi", "Daŭrigi", "Eliri", "Fermi menuon", "Bildoj de la horloĝo mankas."},
}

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

local function imagePath(config, date)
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
    local variant = seed % count + 1
    local suffix = "-" .. variant
    return string.format("%s/%s/%02d%02d%s.png", config.root, locale, date.hour, date.min, suffix)
end

local ClockView = InputContainer:extend{
    covers_fullscreen = true,
}

function ClockView:init()
    self.dimen = Screen:getSize()
    self.running = true
    self.tick = function()
        if not self.running then return end
        if not self.menu_open then self:refresh() end
        UIManager:scheduleIn(1, self.tick)
    end
    -- The caller checks the first image before showing the view.
    self:refresh(true)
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
    local path = imagePath(self.config, date)
    if path == self.current_path then return end
    local file = io.open(path, "rb")
    if not file then
        self.running = false
        UIManager:close(self)
        UIManager:show(InfoMessage:new{ text = self.texts[6] .. "\n" .. path })
        return
    end
    file:close()
    if self[1] then self[1]:free() end
    self[1] = ImageWidget:new{
        file = path,
        width = self.dimen.w,
        height = self.dimen.h,
        scale_factor = 0,
    }
    self.current_path = path
    if not initial then UIManager:setDirty(self, "partial") end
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
        title = "Literature Clock",
        buttons = {
            {{ text = self.running and self.texts[2] or self.texts[3], callback = function()
                self.running = not self.running
                dismiss()
                if self.running then
                    self.current_path = nil
                    self:refresh()
                    UIManager:scheduleIn(1, self.tick)
                else
                    UIManager:unschedule(self.tick)
                end
            end }},
            {{ text = self.texts[4], callback = function()
                dismiss()
                UIManager:close(self)
            end }},
            {{ text = self.texts[5], callback = dismiss }},
        },
        dismissable = false,
    }
    UIManager:show(dialog)
end

function ClockView:onCloseWidget()
    self.running = false
    UIManager:unschedule(self.tick)
    if self[1] then
        self[1]:free()
        self[1] = nil
    end
end

local LiteratureClock = WidgetContainer:extend{ name = "literatureclock" }

function LiteratureClock:init()
    self.ui.menu:registerToMainMenu(self)
end

-- Each collection owns its player.conf and locale folders. The original
-- root-level collection remains usable for installations made before clocks/.
local function installedClocks()
    local clocks = {}
    local function add(root, fallback)
        local config = readConfig(root)
        if not config then return end
        local name = fallback
        clocks[#clocks + 1] = { name = name, config = config }
    end
    add(ROOT, _("Default clock"))
    local directory = ROOT .. "/clocks"
    if lfs.attributes(directory, "mode") == "directory" then
        local names = {}
        for name in lfs.dir(directory) do
            if name ~= "." and name ~= ".." and
                lfs.attributes(directory .. "/" .. name, "mode") == "directory" then
                names[#names + 1] = name
            end
        end
        table.sort(names)
        for _, name in ipairs(names) do
            local readable = name:gsub("[-_]+", " "):match("^%s*(.-)%s*$")
            add(directory .. "/" .. name, readable ~= "" and readable or name)
        end
    end
    return clocks
end

local function openClock(config)
    local path = imagePath(config, os.date("*t"))
    local file = io.open(path, "rb")
    if not file then
        UIManager:show(InfoMessage:new{ text = labels[config.locales[1]][6] .. "\n" .. path })
        return
    end
    file:close()
    UIManager:show(ClockView:new{
        config = config,
        texts = labels[config.locales[1]],
    })
end

local function chooseClock(clocks, page)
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
        navigation[#navigation + 1] = { text = _("Previous"), callback = function()
            UIManager:close(dialog)
            chooseClock(clocks, page - 1)
        end }
    end
    if page * per_page < #clocks then
        navigation[#navigation + 1] = { text = _("Next"), callback = function()
            UIManager:close(dialog)
            chooseClock(clocks, page + 1)
        end }
    end
    if #navigation > 0 then buttons[#buttons + 1] = navigation end
    buttons[#buttons + 1] = {{ text = _("Close"), callback = function() UIManager:close(dialog) end }}
    dialog = ButtonDialog:new{ title = _("Choose a clock"), buttons = buttons }
    UIManager:show(dialog)
end

function LiteratureClock:addToMainMenu(items)
    items.literatureclock = {
        text = "Literature Clock",
        callback = function()
            local clocks = installedClocks()
            if #clocks == 0 then
                UIManager:show(InfoMessage:new{
                    text = "Literature Clock: " .. ROOT .. "/clocks/",
                })
            elseif #clocks == 1 then
                openClock(clocks[1].config)
            else
                chooseClock(clocks, 1)
            end
        end,
    }
end

return LiteratureClock
