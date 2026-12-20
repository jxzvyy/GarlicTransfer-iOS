import SwiftUI
import UIKit
import GarlicCore

/// Serialize automatic and user-initiated native icon changes across scenes.
@MainActor
final class SeasonalAppIconController: ObservableObject {
    static let shared = SeasonalAppIconController()
    @Published private(set) var changing = false
    private let defaults = UserDefaults.standard
    private let preferenceKey = "appIconSeasonalPreference"
    private let pendingKey = "pendingAcceptedAppIcon"
    private var attemptedTarget: String?

    private init() {}

    func applySeasonalDefault() {
        let app = UIApplication.shared
        guard app.applicationState == .active, app.supportsAlternateIcons, !changing else { return }
        var pending = defaults.string(forKey: pendingKey) ?? ""
        if !pending.isEmpty, pending != "default", !SeasonalAppIcon.isAvailable(pending) {
            defaults.removeObject(forKey: pendingKey)
            pending = ""
        }
        if !pending.isEmpty, app.alternateIconName == (pending == "default" ? nil : pending) {
            defaults.removeObject(forKey: pendingKey)
            pending = ""
        }
        let effective = pending.isEmpty ? app.alternateIconName : (pending == "default" ? nil : pending)
        let preference = defaults.string(forKey: preferenceKey)
        let target = SeasonalAppIcon.preferredName(preference: preference, installed: effective,
                                                   seasonal: SeasonalAppIcon.defaultName())
        // Persist an existing Enhanced choice even if iOS temporarily reports a stale icon.
        if preference == nil, effective == SeasonalAppIcon.enhanced {
            defaults.set(SeasonalAppIcon.enhanced, forKey: preferenceKey)
        }
        guard effective != target else {
            attemptedTarget = nil
            return
        }
        let request = target ?? "default"
        guard attemptedTarget != request else { return }
        attemptedTarget = request
        change(to: target, manual: false) { _ in }
    }

    func select(_ name: String?, completion: @escaping (Error?) -> Void) {
        attemptedTarget = nil
        let app = UIApplication.shared
        let pending = defaults.string(forKey: pendingKey) ?? ""
        let current = pending.isEmpty ? app.alternateIconName : (pending == "default" ? nil : pending)
        if current == name, pending.isEmpty {
            defaults.set(SeasonalAppIcon.preference(for: name, seasonal: SeasonalAppIcon.defaultName()), forKey: preferenceKey)
            completion(nil)
            return
        }
        change(to: name, manual: true, completion: completion)
    }

    private func change(to name: String?, manual: Bool, completion: @escaping (Error?) -> Void) {
        guard !changing else { return }
        changing = true
        UIApplication.shared.setAlternateIconName(name) { error in
            DispatchQueue.main.async {
                if error == nil {
                    self.defaults.set(name ?? "default", forKey: self.pendingKey)
                    if manual {
                        self.defaults.set(SeasonalAppIcon.preference(for: name, seasonal: SeasonalAppIcon.defaultName()), forKey: self.preferenceKey)
                    }
                }
                self.changing = false
                completion(error)
            }
        }
    }
}

@MainActor
struct SeasonalAppIconModifier: ViewModifier {
    @Environment(\.scenePhase) private var phase

    func body(content: Content) -> some View {
        content
            .onChange(of: phase, initial: true) { _, newPhase in
                if newPhase == .active {
                    SeasonalAppIconController.shared.applySeasonalDefault()
                }
            }
            .onReceive(NotificationCenter.default.publisher(for: UIApplication.didBecomeActiveNotification)) { _ in
                SeasonalAppIconController.shared.applySeasonalDefault()
            }
            .onReceive(NotificationCenter.default.publisher(for: UIApplication.significantTimeChangeNotification)) { _ in
                if phase == .active {
                    SeasonalAppIconController.shared.applySeasonalDefault()
                }
            }
    }
}
