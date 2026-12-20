import Foundation

/// The seasonal default follows the device's local Gregorian calendar.
public enum SeasonalAppIcon {
    public static let christmas = "ChristmasIcon"
    public static let enhanced = "EnhancedIcon"

    public static func defaultName(on date: Date = Date(), timeZone: TimeZone = .current) -> String? {
        var calendar = Calendar(identifier: .gregorian)
        calendar.timeZone = timeZone
        let parts = calendar.dateComponents([.month, .day], from: date)
        return parts.month == 12 && (1...25).contains(parts.day ?? 0) ? christmas : nil
    }

    public static func isAvailable(_ name: String?) -> Bool {
        name == nil || name == christmas || name == enhanced
    }

    /// An existing Enhanced selection predates the preference; retain it.
    /// An unknown/removed icon falls back to the seasonal default.
    public static func preferredName(preference: String?, installed: String?, seasonal: String?) -> String? {
        switch preference {
        case "seasonal": return seasonal
        case "primary": return nil
        case christmas: return christmas
        case enhanced: return enhanced
        default: return installed == enhanced ? enhanced : seasonal
        }
    }

    public static func preference(for selection: String?, seasonal: String?) -> String {
        selection == seasonal ? "seasonal" : (selection ?? "primary")
    }
}
