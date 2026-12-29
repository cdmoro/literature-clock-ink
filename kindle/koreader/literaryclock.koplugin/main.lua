local WidgetContainer = require("ui/widget/container/widgetcontainer")
local InputContainer = require("ui/widget/container/inputcontainer")
local ImageWidget = require("ui/widget/imagewidget")
local ButtonDialog = require("ui/widget/buttondialog")
local InfoMessage = require("ui/widget/infomessage")
local UIManager = require("ui/uimanager")
local Screen = require("device").screen

-- Keep generated images separate from the plugin so they can be replaced.
local ROOT = "/mnt/us/LiteraryClock"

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

local function readConfig()
    local file = io.open(ROOT .. "/player.conf", "r")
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
    return { mode = mode, locales = locales }
end

local function imagePath(config, date)
    local index = 1
    if config.mode == "rotate" then
        index = (date.hour * 60 + date.min) % #config.locales + 1
    end
    return string.format("%s/%s/%02d%02d.png", ROOT, config.locales[index], date.hour, date.min)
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

local LiteraryClock = WidgetContainer:extend{ name = "literaryclock" }

function LiteraryClock:init()
    self.ui.menu:registerToMainMenu(self)
end

function LiteraryClock:addToMainMenu(items)
    items.literaryclock = {
        text = "Literature Clock",
        callback = function()
            local config = readConfig()
            if not config then
                UIManager:show(InfoMessage:new{
                    text = "Literature Clock: " .. ROOT .. "/player.conf",
                })
                return
            end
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
        end,
    }
end

return LiteraryClock
