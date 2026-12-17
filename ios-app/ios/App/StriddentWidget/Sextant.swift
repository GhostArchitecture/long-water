import SwiftUI

/// The sextant as the game draws it: 60 degrees of arc for the 3 miles that are enough, so a degree is about a minute's walk.
/// Plain SwiftUI with no iPhone parts, so a Mac can draw it for a check.
struct Look {
    var ground = Color(hex: "#16151C"), ink = Color(hex: "#ECE3D0"), flame = Color(hex: "#BD95FF"), line = Color(hex: "#3A3840")
    var full = true   // false on a tinted or Lock Screen widget, where iOS allows one color
}

extension Color {
    init(hex: String) {
        let v = UInt64(hex.drop { $0 == "#" }, radix: 16) ?? 0
        self.init(.sRGB, red: Double(v >> 16 & 255) / 255, green: Double(v >> 8 & 255) / 255, blue: Double(v & 255) / 255)
    }
}

struct Sextant: View {
    var miles: Double
    var look = Look()
    var ticks = true

    var body: some View {
        Canvas { c, size in
            let s = min(size.width, size.height), r = s * (ticks ? 0.80 : 0.92), pivot = CGPoint(x: size.width / 2, y: (size.height + s) / 2 - s * 0.05)
            func at(_ radius: Double, _ degrees: Double) -> CGPoint {
                CGPoint(x: pivot.x + radius * sin(degrees * .pi / 180), y: pivot.y - radius * cos(degrees * .pi / 180))
            }
            func wedge(_ a: Double, _ b: Double) -> Path {
                Path { p in
                    p.move(to: pivot)
                    p.addArc(center: pivot, radius: r, startAngle: .degrees(a - 90), endAngle: .degrees(b - 90), clockwise: false)
                    p.closeSubpath()
                }
            }
            let arm = -30 + 60 * min(1, max(0, miles / 3)), w = max(1.5, s / 60)
            c.fill(wedge(-30, 30), with: .color(look.full ? look.line : look.ink.opacity(0.18)))
            if arm > -30 { c.fill(wedge(-30, arm), with: .color(look.flame.opacity(look.full ? 0.9 : 0.55))) }
            if ticks {
                for i in 0...12 {
                    let a = -30 + Double(i) * 5
                    c.stroke(Path { $0.move(to: at(r * 1.04, a)); $0.addLine(to: at(r * (i % 2 == 0 ? 1.13 : 1.08), a)) },
                             with: .color(look.ink.opacity(0.75)), style: StrokeStyle(lineWidth: w, lineCap: .round))
                }
            }
            c.stroke(Path { $0.move(to: at(r, -30)); $0.addLine(to: pivot); $0.addLine(to: at(r, 30)) },
                     with: .color(look.ink), style: StrokeStyle(lineWidth: w * 1.6, lineCap: .round, lineJoin: .round))
            // The razor
            c.fill(Path { $0.move(to: pivot); $0.addLine(to: at(r * 0.84, arm - 2.6)); $0.addLine(to: at(r * 1.1, arm)); $0.addLine(to: at(r * 0.84, arm + 1.4)); $0.closeSubpath() },
                   with: .color(look.ink))
        }
        .accessibilityLabel("\(miles.formatted(.number.precision(.fractionLength(1)))) of 3 miles")
    }
}

struct SmallFace: View {
    var miles: Double
    var look: Look
    var body: some View {
        VStack(alignment: .leading, spacing: 4) {
            Sextant(miles: miles, look: look).frame(maxWidth: .infinity, maxHeight: .infinity)
            HStack(alignment: .firstTextBaseline, spacing: 4) {
                Text(miles, format: .number.precision(.fractionLength(1))).font(.system(size: 28, weight: .bold)).foregroundStyle(look.ink)
                Text(miles >= 3 ? "mi. Enough" : "of 3 mi").font(.system(size: 13)).foregroundStyle(look.ink.opacity(0.7))
            }
            .lineLimit(1).minimumScaleFactor(0.8)
        }
    }
}

struct MediumFace: View {
    var miles: Double
    var week: [Double]          // the last 7 days, today last
    var rank: String
    var look: Look
    var body: some View {
        HStack(spacing: 20) {
            SmallFace(miles: miles, look: look).frame(width: 122)
            VStack(alignment: .leading, spacing: 8) {
                Text(rank.isEmpty ? "Last 7 days" : rank).font(.system(size: 15, weight: .semibold)).foregroundStyle(look.ink).lineLimit(1).minimumScaleFactor(0.8)
                GeometryReader { g in
                    let top = max(4, week.max() ?? 0), slot = g.size.width / 7
                    ZStack(alignment: .bottomLeading) {
                        HStack(alignment: .bottom, spacing: 0) {
                            ForEach(Array(week.enumerated()), id: \.offset) { i, v in
                                // Height is miles and nothing else: a day with none is a thin line on the floor
                                RoundedRectangle(cornerRadius: 3).fill(i == week.count - 1 ? look.flame : look.flame.opacity(0.5))
                                    .frame(width: 14, height: max(2, g.size.height * v / top)).frame(width: slot)
                            }
                        }
                        Path { $0.move(to: CGPoint(x: 0, y: g.size.height * (1 - 3 / top))); $0.addLine(to: CGPoint(x: g.size.width, y: g.size.height * (1 - 3 / top))) }
                            .stroke(look.ink.opacity(0.6), style: StrokeStyle(lineWidth: 1, dash: [3, 3]))
                    }
                }
                Text("\(week.reduce(0, +).formatted(.number.precision(.fractionLength(1)))) mi in 7 days").font(.system(size: 13)).foregroundStyle(look.ink.opacity(0.7))
            }
        }
    }
}
