import Foundation
import XCTest
@testable import GarlicCore

final class SeasonalAppIconTests: XCTestCase {
    func testSeasonBoundariesUseLocalDate() throws {
        let parser = ISO8601DateFormatter()
        let zone = try XCTUnwrap(TimeZone(secondsFromGMT: -5 * 3600))
        let cases: [(String, String?)] = [
            ("2026-12-01T04:59:59Z", nil),
            ("2026-12-01T05:00:00Z", SeasonalAppIcon.christmas),
            ("2026-12-26T04:59:59Z", SeasonalAppIcon.christmas),
            ("2026-12-26T05:00:00Z", nil),
            ("2027-01-01T05:00:00Z", nil)
        ]
        for (timestamp, expected) in cases {
            XCTAssertEqual(SeasonalAppIcon.defaultName(on: try XCTUnwrap(parser.date(from: timestamp)), timeZone: zone), expected)
        }
    }

    func testExistingEnhancedAndRemovedIconMigration() {
        let christmas = SeasonalAppIcon.christmas
        let enhanced = SeasonalAppIcon.enhanced
        XCTAssertEqual(SeasonalAppIcon.preferredName(preference: nil, installed: enhanced, seasonal: christmas), enhanced)
        XCTAssertEqual(SeasonalAppIcon.preferredName(preference: nil, installed: "RetiredIcon", seasonal: christmas), christmas)
        XCTAssertNil(SeasonalAppIcon.preferredName(preference: nil, installed: "RetiredIcon", seasonal: nil))
        XCTAssertFalse(SeasonalAppIcon.isAvailable("RetiredIcon"))
    }

    func testSeasonalAndManualChoices() {
        let christmas = SeasonalAppIcon.christmas
        XCTAssertEqual(SeasonalAppIcon.preference(for: christmas, seasonal: christmas), "seasonal")
        XCTAssertNil(SeasonalAppIcon.preferredName(preference: "seasonal", installed: christmas, seasonal: nil))
        XCTAssertEqual(SeasonalAppIcon.preference(for: christmas, seasonal: nil), christmas)
        XCTAssertEqual(SeasonalAppIcon.preferredName(preference: christmas, installed: christmas, seasonal: nil), christmas)
        XCTAssertEqual(SeasonalAppIcon.preference(for: nil, seasonal: christmas), "primary")
        XCTAssertNil(SeasonalAppIcon.preferredName(preference: "primary", installed: nil, seasonal: christmas))
    }
}
