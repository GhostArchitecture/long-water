import CoreMotion
import HealthKit
import SwiftUI
import WidgetKit

struct Moment: TimelineEntry {
    var date: Date
    var miles: Double
    var week: [Double]
    var rank: String
    var look: Look
}

/// Today's miles come from Apple Health and the pedometer, read here, so the dial moves while the app is closed.
/// The app leaves its colors and rank in the shared folder, and its own count for the times when Health is locked.
struct Provider: TimelineProvider {
    static let shared = UserDefaults(suiteName: "group.com.ghostarchitecture.striddent")
    private let health = HKHealthStore(), distance = HKQuantityType(.distanceWalkingRunning), pedometer = CMPedometer()

    private func start(_ date: Date) -> Date {          // the game day turns at 5 am
        let c = Calendar.current, shifted = c.date(byAdding: .hour, value: -5, to: date) ?? date
        return c.date(bySettingHour: 5, minute: 0, second: 0, of: c.startOfDay(for: shifted)) ?? shifted
    }

    private func moment(_ now: Date, _ days: [Double]) -> Moment {
        let d = Self.shared, color = { (k: String, v: String) in Color(hex: d?.string(forKey: k) ?? v) }
        var week = days
        if let count = d?.double(forKey: "miles"), let day = d?.object(forKey: "at") as? Date, start(day) == start(now) { week[6] = max(week[6], count) }
        return Moment(date: now, miles: week[6], week: week, rank: d?.string(forKey: "rank") ?? "",
                      look: Look(ground: color("ground", "#16151C"), ink: color("ink", "#ECE3D0"), flame: color("flame", "#BD95FF"), line: color("line", "#3A3840")))
    }

    private func read(_ done: @escaping (Moment) -> Void) {
        let now = Date(), today = start(now), first = Calendar.current.date(byAdding: .day, value: -6, to: today) ?? today
        let lock = NSLock(), group = DispatchGroup()
        var days = [Double](repeating: 0, count: 7), steps = 0.0
        if HKHealthStore.isHealthDataAvailable() {
            group.enter()
            let q = HKStatisticsCollectionQuery(quantityType: distance, quantitySamplePredicate: HKQuery.predicateForSamples(withStart: first, end: now, options: .strictStartDate),
                                                options: .cumulativeSum, anchorDate: first, intervalComponents: DateComponents(day: 1))
            q.initialResultsHandler = { _, found, _ in
                found?.enumerateStatistics(from: first, to: now) { day, _ in
                    let i = Calendar.current.dateComponents([.day], from: first, to: day.startDate).day ?? -1
                    if (0...6).contains(i) { lock.lock(); days[i] = day.sumQuantity()?.doubleValue(for: .mile()) ?? 0; lock.unlock() }
                }
                group.leave()
            }
            health.execute(q)
        }
        if CMPedometer.isDistanceAvailable(), CMPedometer.authorizationStatus() == .authorized {
            group.enter()
            pedometer.queryPedometerData(from: today, to: now) { data, _ in
                lock.lock(); steps = (data?.distance?.doubleValue ?? 0) / 1609.344; lock.unlock(); group.leave()
            }
        }
        group.notify(queue: .main) { days[6] = max(days[6], steps); done(moment(now, days)) }
    }

    func placeholder(in context: Context) -> Moment { moment(Date(), [0, 0, 0, 0, 0, 0, 0]) }
    func getSnapshot(in context: Context, completion: @escaping (Moment) -> Void) { read(completion) }
    func getTimeline(in context: Context, completion: @escaping (Timeline<Moment>) -> Void) {
        read { m in
            let next = start(Calendar.current.date(byAdding: .day, value: 1, to: m.date) ?? m.date)   // the arm falls back at 5 am
            let dawn = Moment(date: next, miles: 0, week: Array(m.week.dropFirst()) + [0], rank: m.rank, look: m.look)
            completion(Timeline(entries: [m, dawn], policy: .after(m.date.addingTimeInterval(20 * 60))))
        }
    }
}

struct Face: View {
    @Environment(\.widgetFamily) private var family
    @Environment(\.widgetRenderingMode) private var mode
    var now: Moment

    private var look: Look {
        guard mode != .fullColor else { return now.look }
        return Look(ground: .clear, ink: .white, flame: .white, line: .white, full: false)
    }

    var body: some View {
        switch family {
        case .systemMedium: MediumFace(miles: now.miles, week: now.week, rank: now.rank, look: look)
        case .accessoryCircular: Sextant(miles: now.miles, look: look, ticks: false).padding(4)
        case .accessoryRectangular:
            HStack(spacing: 8) {
                Sextant(miles: now.miles, look: look, ticks: false).frame(width: 44)
                VStack(alignment: .leading, spacing: 0) {
                    Text("\(now.miles.formatted(.number.precision(.fractionLength(1)))) of 3 mi").font(.headline)
                    Text(now.miles >= 3 ? "That is enough" : "Striddent").font(.subheadline).foregroundStyle(.secondary)
                }
            }
        case .accessoryInline: Text("\(now.miles.formatted(.number.precision(.fractionLength(1)))) of 3 miles")
        default: SmallFace(miles: now.miles, look: look)
        }
    }
}

@main
struct StriddentWidget: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "Sextant", provider: Provider()) { m in
            if #available(iOS 17, *) { Face(now: m).containerBackground(m.look.ground, for: .widget) } else { Face(now: m).padding().background(m.look.ground) }
        }
        .configurationDisplayName("Sextant")
        .description("Today’s miles. The V opens to 60 degrees at 3 miles, and that is enough.")
        .supportedFamilies([.systemSmall, .systemMedium, .accessoryCircular, .accessoryRectangular, .accessoryInline])
    }
}
