import SwiftUI

// Adaptive layout shared by the iOS 17+ application.
// MARK: - AdaptiveStack

/// A stack that is vertical in accessibility sizes and horizontal otherwise,
/// replacing the iOS 16 `AnyLayout(VStackLayout/HStackLayout)` pattern.
struct AdaptiveStack<Content: View>: View {
    private let isVertical: Bool
    private let verticalAlignment: HorizontalAlignment
    private let verticalSpacing: CGFloat?
    private let horizontalSpacing: CGFloat?
    private let content: () -> Content

    init(
        isVertical: Bool,
        verticalAlignment: HorizontalAlignment = .center,
        verticalSpacing: CGFloat? = nil,
        horizontalSpacing: CGFloat? = nil,
        @ViewBuilder content: @escaping () -> Content
    ) {
        self.isVertical = isVertical
        self.verticalAlignment = verticalAlignment
        self.verticalSpacing = verticalSpacing
        self.horizontalSpacing = horizontalSpacing
        self.content = content
    }

    var body: some View {
        if isVertical {
            VStack(alignment: verticalAlignment, spacing: verticalSpacing) {
                content()
            }
        } else {
            HStack(spacing: horizontalSpacing) {
                content()
            }
        }
    }
}
