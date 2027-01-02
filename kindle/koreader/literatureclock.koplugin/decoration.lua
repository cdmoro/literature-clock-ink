-- Compose a static frame with the live page. Only rebuilt when the page changes.
local BB = require("ffi/blitbuffer")
local ImageWidget = require("ui/widget/imagewidget")
local Widget = require("ui/widget/widget")

local Composite = Widget:extend{}

function Composite:getSize()
    return self.dimen
end

function Composite:paintTo(target, x, y)
    target:blitFrom(self.buffer, x, y, 0, 0, self.dimen.w, self.dimen.h)
end

function Composite:free()
    if self.buffer then self.buffer:free(); self.buffer = nil end
end

local function compose(page, path, size, dark)
    local base = BB.new(size.w, size.h, BB.TYPE_BBRGB32)
    base:fill(dark and BB.COLOR_BLACK or BB.COLOR_WHITE)
    local image = ImageWidget:new{ file = path, width = size.w, height = size.h }
    local ok = pcall(function() image:paintTo(base, 0, 0) end)
    image:free()
    if not ok then base:free(); return page end
    local layer = BB.new(size.w, size.h, BB.TYPE_BBRGB32)
    layer:fill(dark and BB.COLOR_BLACK or BB.COLOR_WHITE)
    page:paintTo(layer, 0, 0)
    -- Recover coverage from the page's solid background. Keep the artwork
    -- visible through the spaces between glyphs and through antialiased edges.
    local function channel(src, bg, remaining)
        local value = dark and (src + bg * remaining / 255)
            or (src - (255 - bg) * remaining / 255)
        return math.max(0, math.min(255, math.floor(value + 0.5)))
    end
    for y = 0, size.h - 1 do
        -- Both buffers are newly allocated, unrotated RGB32 buffers.
        local source = layer:getPixelP(0, y)
        local destination = base:getPixelP(0, y)
        for x = 0, size.w - 1 do
            local s = source[x]
            local remaining
            if dark then
                remaining = 255 - math.max(s.r, s.g, s.b)
            else
                remaining = math.min(s.r, s.g, s.b)
            end
            if remaining < 255 then
                local b = destination[x]
                b.r, b.g, b.b = channel(s.r, b.r, remaining),
                    channel(s.g, b.g, remaining), channel(s.b, b.b, remaining)
            end
        end
    end
    layer:free()
    page:free()
    return Composite:new{ dimen = size, buffer = base }
end

return compose
