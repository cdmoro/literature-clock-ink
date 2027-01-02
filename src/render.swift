import AppKit
import Foundation

struct Header: Decodable {
    let content: String
    let align: String
    let text: String
}
struct Attribution: Decodable {
    let style: String
    let align: String
}
struct Palette: Decodable {
    let text: String?
    let highlight: String?
    let background: String?
}
func hexColor(_ value: String?, fallback: NSColor) -> NSColor {
    guard let value = value, value.count == 7,
          let rgb = UInt32(value.dropFirst(), radix: 16) else { return fallback }
    return NSColor(srgbRed: CGFloat((rgb >> 16) & 255) / 255,
                   green: CGFloat((rgb >> 8) & 255) / 255,
                   blue: CGFloat(rgb & 255) / 255, alpha: 1)
}
struct Design: Decodable {
    let layout: String
    let font: String
    let body_align: String?
    let font_weight: String?
    let theme: String
    let display: String
    let colors: Palette
    let width: Int
    let height: Int
    let header: Header
    let attribution: Attribution
    let ink: Double
    let highlight: Double
    let max_font_size: Int
}
func alignment(_ value: String) -> NSTextAlignment {
    switch value {
    case "left": return .left
    case "right": return .right
    default: return .center
    }
}
struct Job: Decodable {
    let locale: String
    let localeName: String?
    let time: String
    let quote: String
    let highlight: String
    let title: String
    let author: String
    let path: String
    let fallback: Bool
    let footerStyle: String?
    let design: Design?
}
var width = 758
var height = 1024
let gray = NSColor(calibratedWhite: 0.28, alpha: 1)
var currentFamily = "serif"
func fontFor(_ locale: String, _ size: CGFloat, bold: Bool = false) -> NSFont {
    let name: String
    if locale.hasPrefix("ar") {
        // Preserve Arabic shaping even when a Latin monospace family is selected.
        name = "GeezaPro"
    } else if locale.hasPrefix("he") {
        name = "ArialHebrew"
    } else if currentFamily == "sans" {
        if locale.hasPrefix("ja") { name = "HiraginoSans-W3" }
        else if locale.hasPrefix("zh") { name = "PingFangSC-Regular" }
        else if locale.hasPrefix("ko") { name = "AppleSDGothicNeo-Regular" }
        else { name = "HelveticaNeue" }
    } else if currentFamily == "monospace" {
        name = "Menlo-Regular"
    } else {
        if locale.hasPrefix("ja") { name = "HiraginoMinchoProN-W3" }
        else if locale.hasPrefix("zh") { name = "SongtiSC-Regular" }
        else if locale.hasPrefix("ko") { name = "AppleMyungjo" }
        else if locale.hasPrefix("ar") { name = "GeezaPro" }
        else if locale.hasPrefix("he") { name = "ArialHebrew" }
        else { name = bold ? "Georgia-Bold" : "Georgia" }
    }
    let base = NSFont(name: name, size: size) ?? (currentFamily == "monospace"
        ? NSFont.monospacedSystemFont(ofSize: size, weight: .regular)
        : NSFont.systemFont(ofSize: size))
    if bold { return NSFontManager.shared.convert(base, toHaveTrait: .boldFontMask) }
    return base
}
func layout(_ string: NSAttributedString, width: CGFloat) -> (NSLayoutManager, NSTextContainer, CGFloat, NSTextStorage) {
    let storage = NSTextStorage(attributedString: string)
    let manager = NSLayoutManager()
    let container = NSTextContainer(containerSize: NSSize(width: width, height: 100000))
    container.lineFragmentPadding = 0
    storage.addLayoutManager(manager)
    manager.addTextContainer(container)
    manager.ensureLayout(for: container)
    return (manager, container, ceil(manager.usedRect(for: container).height), storage)
}
func drawText(_ string: NSAttributedString, in rect: NSRect) {
    let (manager, container, _, storage) = layout(string, width: rect.width)
    manager.drawBackground(forGlyphRange: manager.glyphRange(for: container), at: rect.origin)
    manager.drawGlyphs(forGlyphRange: manager.glyphRange(for: container), at: rect.origin)
    withExtendedLifetime(storage) {}
}
func small(_ text: String, size: CGFloat, color: NSColor = gray, align: NSTextAlignment = .center) -> NSAttributedString {
    let p = NSMutableParagraphStyle()
    p.alignment = align
    p.lineBreakMode = .byWordWrapping
    return NSAttributedString(string: text, attributes: [.font: NSFont.systemFont(ofSize: size), .foregroundColor: color, .paragraphStyle: p])
}
func render(_ job: Job) throws {
    let design = job.design
    currentFamily = design?.font ?? "serif"
    let dark = design?.theme == "dark"
    let foreground = hexColor(design?.colors.text, fallback: dark ? .white : .black)
    let background = hexColor(design?.colors.background, fallback: dark ? .black : .white)
    let reference = job.footerStyle == "reference" || job.footerStyle == "reference-landscape"
    let landscape = design?.layout == "horizontal" || job.footerStyle == "reference-landscape"
    width = design?.width ?? (landscape ? 1024 : 758)
    height = design?.height ?? (landscape ? 758 : 1024)
    guard let bitmap = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: width, pixelsHigh: height, bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0),
          let context = NSGraphicsContext(bitmapImageRep: bitmap) else { throw NSError(domain: "bitmap", code: 1) }
    NSGraphicsContext.saveGraphicsState()
    NSGraphicsContext.current = context
    let cg = context.cgContext
    cg.setFillColor(background.cgColor)
    cg.fill(CGRect(x: 0, y: 0, width: width, height: height))
    cg.translateBy(x: 0, y: CGFloat(height))
    cg.scaleBy(x: 1, y: -1)
    NSGraphicsContext.current = NSGraphicsContext(cgContext: cg, flipped: true)
    // Give the passage most of the page, as in the original Kindle clock.
    let left: CGFloat = design != nil ? CGFloat(width) * 0.055 : (landscape ? 78 : 42)
    let textWidth = CGFloat(width) - 2 * left
    let top: CGFloat = design != nil ? CGFloat(height) * (design!.header.content == "none" ? 0.09 : 0.15) : (reference ? (landscape ? 205 : 155) : 40)
    let bodyLimit: CGFloat = design != nil ? CGFloat(height) * (design!.attribution.style == "none" ? 0.95 : 0.80) - top : (reference ? (landscape ? 345 : 590) : 820)
    if let design = design, design.header.content != "none" {
        let label: String
        switch design.header.content {
        case "time": label = job.time
        case "locale": label = job.locale
        case "language": label = job.localeName ?? job.locale
        case "time_locale": label = job.time + " · " + job.locale
        case "time_language": label = job.time + " · " + (job.localeName ?? job.locale)
        default:
            label = design.header.text
                .replacingOccurrences(of: "{{time}}", with: job.time)
                .replacingOccurrences(of: "{{locale}}", with: job.locale)
                .replacingOccurrences(of: "{{language}}", with: job.localeName ?? job.locale)
        }
        let fontSize = max(14, CGFloat(min(width, height)) * 0.045)
        func drawHeader(_ value: String, _ align: String, _ x: CGFloat, _ w: CGFloat, y: CGFloat) {
            let p = NSMutableParagraphStyle()
            p.alignment = alignment(align)
            p.lineBreakMode = .byTruncatingTail
            let text = NSAttributedString(string: value, attributes: [
                .font: fontFor(job.locale, fontSize), .foregroundColor: foreground, .paragraphStyle: p
            ])
            drawText(text, in: NSRect(x: x, y: y, width: w, height: CGFloat(height) * 0.10))
        }
        let sides = design.header.content == "text" ? label.components(separatedBy: "||") : [label]
        let headerY = CGFloat(height) * (design.border == "none" ? 0.035 : 0.055)
        if sides.count == 2 {
            let half = (textWidth - 12) / 2
            drawHeader(sides[0].trimmingCharacters(in: .whitespaces), "left", left, half, y: headerY)
            drawHeader(sides[1].trimmingCharacters(in: .whitespaces), "right", left + half + 12, half, y: headerY)
        } else {
            drawHeader(label, design.header.align, left, textWidth, y: headerY)
        }
    } else if design == nil && reference {
        let p = NSMutableParagraphStyle()
        p.alignment = .center
        let clock = NSAttributedString(string: job.time, attributes: [
            .font: fontFor(job.locale, landscape ? 32 : 30), .foregroundColor: NSColor.black, .paragraphStyle: p
        ])
        drawText(clock, in: NSRect(x: left, y: 36, width: textWidth, height: 50))
    }
    let isRTL = job.locale.hasPrefix("ar") || job.locale.hasPrefix("he")
    let inkLevel = CGFloat(design?.ink ?? 0.36)
    let highlightLevel = CGFloat(design?.highlight ?? 0)
    let defaultInk = NSColor(calibratedWhite: dark ? 1 - inkLevel : inkLevel, alpha: 1)
    let ink = hexColor(design?.colors.text, fallback: defaultInk)
    let highlightInk = hexColor(design?.colors.highlight,
        fallback: NSColor(calibratedWhite: dark ? 1 - highlightLevel : highlightLevel, alpha: 1))
    func passage(_ quote: String, size: CGFloat) -> NSAttributedString {
        let paragraph = NSMutableParagraphStyle()
        if let align = design?.body_align, align != "auto" {
            paragraph.alignment = alignment(align)
        } else {
            paragraph.alignment = isRTL ? .right : .left
        }
        paragraph.lineBreakMode = .byWordWrapping
        paragraph.lineSpacing = size * 0.12
        paragraph.baseWritingDirection = isRTL ? .rightToLeft : .leftToRight
        let displayQuote = NSMutableString(string: quote)
        let highlightWords = job.highlight.split(whereSeparator: { $0.isWhitespace })
        let keepHighlightTogether = !highlightWords.isEmpty && highlightWords.count <= 3
            && job.highlight.trimmingCharacters(in: .whitespacesAndNewlines).count <= 20
        if keepHighlightTogether {
            let range = displayQuote.range(of: job.highlight, options: [.caseInsensitive, .diacriticInsensitive])
            if range.location != NSNotFound {
                let protected = displayQuote.substring(with: range).replacingOccurrences(of: " ", with: "\u{00a0}")
                displayQuote.replaceCharacters(in: range, with: protected)
            }
        }
        let text = NSMutableAttributedString(string: displayQuote as String, attributes: [
            .font: fontFor(job.locale, size, bold: design?.font_weight == "bold"), .foregroundColor: ink, .paragraphStyle: paragraph
        ])
        if !job.highlight.isEmpty {
            let range = (quote as NSString).range(of: job.highlight, options: [.caseInsensitive, .diacriticInsensitive])
            if range.location != NSNotFound {
                text.addAttribute(.foregroundColor, value: highlightInk, range: range)
            }
        }
        return text
    }
    var body = NSAttributedString()
    var bodyHeight: CGFloat = 0
    var chosenSize: CGFloat = 16
    // Search in two-pixel increments for the largest size that fits.
    var low = 8
    var high = (design?.max_font_size ?? 160) / 2
    while low <= high {
        let middle = (low + high) / 2
        let size = CGFloat(middle * 2)
        let candidate = passage(job.quote, size: size)
        let candidateHeight = layout(candidate, width: textWidth).2
        if candidateHeight <= bodyLimit {
            chosenSize = size
            body = candidate
            bodyHeight = candidateHeight
            low = middle + 1
        } else {
            high = middle - 1
        }
    }
    if body.length == 0 {
        body = passage(job.quote, size: chosenSize)
        bodyHeight = layout(body, width: textWidth).2
    }
    if bodyHeight > bodyLimit {
        let original = job.quote as NSString
        var end = original.length
        while end > 0 && bodyHeight > bodyLimit {
            // Trim in chunks, always at a composed-character boundary.
            end = original.rangeOfComposedCharacterSequence(at: max(0, end - 24)).location
            body = passage(original.substring(to: end) + "…", size: chosenSize)
            bodyHeight = layout(body, width: textWidth).2
        }
    }
    cg.saveGState()
    cg.clip(to: CGRect(x: left, y: top, width: textWidth, height: bodyLimit + 2))
    drawText(body, in: NSRect(x: left, y: top, width: textWidth, height: bodyLimit))
    cg.restoreGState()
    let creditStyle = NSMutableParagraphStyle()
    creditStyle.alignment = .right
    creditStyle.lineBreakMode = .byWordWrapping
    func creditLine(_ value: String, size: CGFloat, italic: Bool, color: NSColor? = nil,
                    alignment: NSTextAlignment = .right) -> NSAttributedString {
        let p = NSMutableParagraphStyle()
        p.alignment = alignment
        p.lineBreakMode = .byWordWrapping
        let base = fontFor(job.locale, size)
        let font = italic ? NSFontManager.shared.convert(base, toHaveTrait: .italicFontMask) : base
        return NSAttributedString(string: value, attributes: [
            .font: font, .foregroundColor: color ?? foreground, .paragraphStyle: p
        ])
    }
    func divider(_ y: CGFloat) {
        cg.setStrokeColor(ink.cgColor)
        cg.setLineWidth(1)
        cg.move(to: CGPoint(x: left, y: y))
        cg.addLine(to: CGPoint(x: left + textWidth, y: y))
        cg.strokePath()
    }
    let title = job.title
    let author = job.author
    let creditText = [title, author].filter { !$0.isEmpty }.joined(separator: ", ")
    let style = job.footerStyle ?? "inline"
    if let design = design {
        let align = alignment(design.attribution.align)
        let creditTop = CGFloat(height) * 0.82
        let creditHeight = CGFloat(height) * 0.055
        func fitted(_ value: String, y: CGFloat) {
            guard !value.isEmpty else { return }
            var line = creditLine(value, size: 14, italic: false, alignment: align)
            let initial = max(14, Int(CGFloat(min(width, height)) * 0.05))
            for size in stride(from: initial, through: 12, by: -1) {
                line = creditLine(value, size: CGFloat(size), italic: false, alignment: align)
                if layout(line, width: textWidth).2 <= creditHeight { break }
            }
            drawText(line, in: NSRect(x: left, y: y, width: textWidth, height: creditHeight))
        }
        switch design.attribution.style {
        case "author_title":
            fitted(author, y: creditTop)
            fitted(title, y: creditTop + creditHeight)
        case "title_author":
            fitted(title, y: creditTop)
            fitted(author, y: creditTop + creditHeight)
        case "inline":
            fitted(creditText, y: creditTop)
        case "author":
            fitted(author, y: creditTop)
        case "title":
            fitted(title, y: creditTop)
        default: break
        }
    } else {
    switch style {
    case "reference", "reference-landscape":
        let creditTop: CGFloat = landscape ? 602 : 825
        func fittedCredit(_ value: String, y: CGFloat, initialSize: Int) {
            guard !value.isEmpty else { return }
            var credit = creditLine(value, size: CGFloat(initialSize), italic: false)
            for size in stride(from: initialSize, through: 12, by: -1) {
                credit = creditLine(value, size: CGFloat(size), italic: false)
                if layout(credit, width: textWidth).2 <= 46 { break }
            }
            drawText(credit, in: NSRect(x: left, y: y, width: textWidth, height: 48))
        }
        fittedCredit(author, y: creditTop, initialSize: landscape ? 31 : 30)
        fittedCredit(title, y: creditTop + 48, initialSize: landscape ? 29 : 28)
    case "stacked":
        if !title.isEmpty {
            drawText(creditLine(title, size: 27, italic: true, alignment: .left),
                     in: NSRect(x: left, y: 867, width: textWidth, height: 40))
        }
        if !author.isEmpty {
            drawText(creditLine(author, size: 22, italic: false, color: ink, alignment: .left),
                     in: NSRect(x: left, y: 908, width: textWidth, height: 45))
        }
        // The stacked variant leaves the bottom margin empty.
    case "centered":
        divider(861)
        if !creditText.isEmpty {
            let credit = creditLine(creditText, size: 24, italic: true, alignment: .center)
            drawText(credit, in: NSRect(x: left, y: 880, width: textWidth, height: 75))
        }
        drawText(small(job.locale + "   ·   " + job.time, size: 18, color: ink),
                 in: NSRect(x: left, y: 978, width: textWidth, height: 30))
    case "split":
        divider(861)
        drawText(small(job.time, size: 28, color: .black, align: .left),
                 in: NSRect(x: left, y: 882, width: 150, height: 45))
        drawText(small(job.locale, size: 17, color: ink, align: .left),
                 in: NSRect(x: left, y: 928, width: 150, height: 30))
        if !title.isEmpty {
            drawText(creditLine(title, size: 24, italic: true),
                     in: NSRect(x: 210, y: 881, width: 506, height: 45))
        }
        if !author.isEmpty {
            drawText(creditLine(author, size: 20, italic: false, color: ink),
                     in: NSRect(x: 210, y: 927, width: 506, height: 45))
        }
    default:
        if !creditText.isEmpty {
            var credit = creditLine("—" + creditText, size: 25, italic: true)
            for size in stride(from: 25, through: 16, by: -1) {
                credit = creditLine("—" + creditText, size: CGFloat(size), italic: true)
                if layout(credit, width: textWidth).2 <= 75 { break }
            }
            drawText(credit, in: NSRect(x: left, y: 875, width: textWidth, height: 80))
        }
        drawText(small(job.time + " · " + job.locale, size: 18, color: ink),
                 in: NSRect(x: left, y: 978, width: textWidth, height: 30))
    }
    }
    NSGraphicsContext.restoreGraphicsState()
    guard let data = bitmap.representation(using: .png, properties: [:]) else { throw NSError(domain: "png", code: 1) }
    try data.write(to: URL(fileURLWithPath: job.path))
}
let input = FileHandle.standardInput.readDataToEndOfFile()
let jobs = try JSONDecoder().decode([Job].self, from: input)
for job in jobs { try autoreleasepool { try render(job) } }
