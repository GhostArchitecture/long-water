// swift-tools-version: 5.9
import PackageDescription

// Built against the same copy of Capacitor as the app, which `cap sync` links
let package = Package(
    name: "StriddentNative",
    platforms: [.iOS(.v16)],
    products: [.library(name: "StriddentNative", targets: ["StriddentNative"])],
    dependencies: [.package(name: "capacitor-ios", path: "../ios/App/CapApp-SPM/symlinks/capacitor-ios")],
    targets: [
        .target(
            name: "StriddentNative",
            dependencies: [.product(name: "Capacitor", package: "capacitor-ios")],
            path: "ios/Sources/StriddentNative")
    ]
)
