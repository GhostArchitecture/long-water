// Draws the widget on a Mac, for a look before any phone has it:  swiftc ../ios/App/StriddentWidget/Sextant.swift draw.swift -parse-as-library -o draw && ./draw
import AppKit
import SwiftUI

@main
struct Draw {
    @MainActor static func main() throws {
        let week = [3.2, 8.1, 4.4, 1.7, 2.0, 6.5, 0]
        for (name, miles) in [("start", 0.0), ("going", 2.1), ("enough", 3.4)] {
            let w = Array(week.dropLast()) + [miles], look = Look()
            let view = HStack(spacing: 16) {
                SmallFace(miles: miles, look: look).padding(16).frame(width: 162, height: 162).background(look.ground, in: RoundedRectangle(cornerRadius: 26))
                MediumFace(miles: miles, week: w, rank: "Rank 11, Lampbearer", look: look).padding(16).frame(width: 342, height: 162).background(look.ground, in: RoundedRectangle(cornerRadius: 26))
                Sextant(miles: miles, look: Look(ground: .clear, ink: .white, flame: .white, line: .white, full: false), ticks: false).padding(4).frame(width: 58, height: 58).background(Color(hex: "#24365C"), in: Circle())
            }.padding(20).background(Color(hex: "#B4B8C0"))
            let r = ImageRenderer(content: view); r.scale = 2
            guard let image = r.cgImage, let png = NSBitmapImageRep(cgImage: image).representation(using: .png, properties: [:]) else { fatalError("no picture") }
            try png.write(to: URL(fileURLWithPath: "../widget-\(name).png"))
        }
    }
}
