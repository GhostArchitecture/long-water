import Capacitor
import CoreLocation
import CoreMotion
import HealthKit
import MapKit
import UIKit
import WidgetKit

/// What the game cannot do from a web view: keep a save that outlives the app, read the day's
/// walking distance with the phone locked, follow the walker, and ask Apple for a way on foot.
@objc(StriddentPlugin)
public class StriddentPlugin: CAPPlugin, CAPBridgedPlugin, CLLocationManagerDelegate {
    public let identifier = "StriddentPlugin"
    public let jsName = "Striddent"
    public let pluginMethods: [CAPPluginMethod] = [
        CAPPluginMethod(name: "readSave", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "writeSave", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "eraseSave", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "askHealth", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "walked", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "watch", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "snap", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "route", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "buzz", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "glance", returnType: CAPPluginReturnPromise)
    ]

    private let cloudKey = "save.v1"
    private let group = "group.com.ghostarchitecture.striddent"
    private let dayStartsAt = 5                       // the game day turns at 5 am, as in the game file
    private let health = HKHealthStore()
    private let distance = HKQuantityType(.distanceWalkingRunning)
    private let pedometer = CMPedometer()
    private var locator: CLLocationManager?
    private var waiting: CAPPluginCall?

    // MARK: - The save

    private func saveFile() throws -> URL {
        let dir = try FileManager.default.url(for: .applicationSupportDirectory, in: .userDomainMask,
                                              appropriateFor: nil, create: true)
        return dir.appendingPathComponent("save.json")
    }

    @objc func readSave(_ call: CAPPluginCall) {
        let cloud = NSUbiquitousKeyValueStore.default
        cloud.synchronize()
        let local = (try? saveFile()).flatMap { try? String(contentsOf: $0, encoding: .utf8) } ?? ""
        call.resolve(["local": local, "cloud": cloud.string(forKey: cloudKey) ?? "",
                      "cloudOn": FileManager.default.ubiquityIdentityToken != nil])
    }

    /// `local` is the whole save. `cloud` is the game without daily miles: health information must not go to iCloud.
    @objc func writeSave(_ call: CAPPluginCall) {
        do {
            if let local = call.getString("local") {
                var file = try saveFile()
                try Data(local.utf8).write(to: file, options: [.atomic, .completeFileProtectionUntilFirstUserAuthentication])
                // The whole save holds daily miles, so it stays out of the phone's iCloud backup too
                var keep = URLResourceValues()
                keep.isExcludedFromBackup = true
                try? file.setResourceValues(keep)
            }
            if let copy = call.getString("cloud") {
                let cloud = NSUbiquitousKeyValueStore.default
                cloud.set(copy, forKey: cloudKey)
                cloud.synchronize()
            }
            call.resolve()
        } catch {
            call.reject("The save could not be written", nil, error)
        }
    }

    @objc func eraseSave(_ call: CAPPluginCall) {
        if let file = try? saveFile() { try? FileManager.default.removeItem(at: file) }
        let cloud = NSUbiquitousKeyValueStore.default
        cloud.removeObject(forKey: cloudKey)
        cloud.synchronize()
        UserDefaults(suiteName: group)?.removePersistentDomain(forName: group)
        WidgetCenter.shared.reloadTimelines(ofKind: "Sextant")
        call.resolve()
    }

    // MARK: - Miles

    /// Apple never says whether reading was allowed, so this always resolves. No data then means no miles.
    @objc func askHealth(_ call: CAPPluginCall) {
        guard HKHealthStore.isHealthDataAvailable() else { return call.resolve() }
        health.requestAuthorization(toShare: [], read: [distance]) { _, _ in call.resolve() }
    }

    private func dayStart(_ date: Date) -> Date {
        let calendar = Calendar.current
        let shifted = calendar.date(byAdding: .hour, value: -dayStartsAt, to: date) ?? date
        return calendar.date(bySettingHour: dayStartsAt, minute: 0, second: 0, of: calendar.startOfDay(for: shifted)) ?? shifted
    }

    @objc func walked(_ call: CAPPluginCall) {
        let key = DateFormatter()
        key.locale = Locale(identifier: "en_US_POSIX")
        key.dateFormat = "yyyy-MM-dd"
        let now = Date(), today = dayStart(now), mile = HKUnit.mile()
        let first = call.getString("from").flatMap { key.date(from: $0) }
            .flatMap { Calendar.current.date(bySettingHour: dayStartsAt, minute: 0, second: 0, of: $0) } ?? today
        let start = min(first, today)
        let asOf = max(today, Date(timeIntervalSince1970: (call.getDouble("asOf") ?? 0) / 1000))

        let lock = NSLock(), group = DispatchGroup()
        var days: [String: Double] = [:], fresh = 0.0, stepsToday = 0.0, stepsFresh = 0.0

        if HKHealthStore.isHealthDataAvailable() {
            group.enter()
            let daily = HKStatisticsCollectionQuery(
                quantityType: distance,
                quantitySamplePredicate: HKQuery.predicateForSamples(withStart: start, end: now, options: .strictStartDate),
                options: .cumulativeSum, anchorDate: start, intervalComponents: DateComponents(day: 1))
            daily.initialResultsHandler = { _, found, _ in
                found?.enumerateStatistics(from: start, to: now) { day, _ in
                    guard let miles = day.sumQuantity()?.doubleValue(for: mile), miles > 0 else { return }
                    lock.lock(); days[key.string(from: day.startDate)] = miles; lock.unlock()
                }
                group.leave()
            }
            health.execute(daily)

            group.enter()
            health.execute(HKStatisticsQuery(
                quantityType: distance,
                quantitySamplePredicate: HKQuery.predicateForSamples(withStart: asOf, end: now, options: .strictStartDate),
                options: .cumulativeSum) { _, sum, _ in
                    lock.lock(); fresh = sum?.sumQuantity()?.doubleValue(for: mile) ?? 0; lock.unlock()
                    group.leave()
                })
        }
        // Apple Health can lag by minutes. The phone's own pedometer is current, so today takes the larger of the two
        if CMPedometer.isDistanceAvailable() {
            for (from, isToday) in [(today, true), (asOf, false)] {
                group.enter()
                pedometer.queryPedometerData(from: from, to: now) { data, _ in
                    let miles = (data?.distance?.doubleValue ?? 0) / 1609.344
                    lock.lock(); if isToday { stepsToday = miles } else { stepsFresh = miles }; lock.unlock()
                    group.leave()
                }
            }
        }
        group.notify(queue: .main) {
            let name = key.string(from: today)
            days[name] = max(days[name] ?? 0, stepsToday)
            if days[name] == 0 { days[name] = nil }
            call.resolve(["any": !days.isEmpty, "days": days, "fresh": max(fresh, stepsFresh),
                          "now": now.timeIntervalSince1970 * 1000])
        }
    }

    // MARK: - Where the walker is

    @objc func watch(_ call: CAPPluginCall) {
        DispatchQueue.main.async {
            let locator = self.locator ?? CLLocationManager()
            self.locator = locator
            locator.delegate = self
            locator.desiredAccuracy = kCLLocationAccuracyBest
            locator.activityType = .fitness
            switch locator.authorizationStatus {
            case .notDetermined:
                self.waiting = call
                locator.requestWhenInUseAuthorization()
            case .authorizedAlways, .authorizedWhenInUse:
                self.follow(); call.resolve()
            default:
                call.reject("denied")
            }
        }
    }

    private func follow() {
        UIApplication.shared.isIdleTimerDisabled = true      // the walker reads the map with the phone in hand
        locator?.startUpdatingLocation()
        if CLLocationManager.headingAvailable() { locator?.startUpdatingHeading() }
    }

    public func locationManagerDidChangeAuthorization(_ manager: CLLocationManager) {
        guard let call = waiting, manager.authorizationStatus != .notDetermined else { return }
        waiting = nil
        if [.authorizedAlways, .authorizedWhenInUse].contains(manager.authorizationStatus) {
            follow(); call.resolve()
        } else {
            call.reject("denied")
        }
    }

    public func locationManager(_ manager: CLLocationManager, didUpdateLocations locations: [CLLocation]) {
        guard let fix = locations.last, fix.horizontalAccuracy >= 0 else { return }
        notifyListeners("fix", data: ["lat": fix.coordinate.latitude, "lng": fix.coordinate.longitude,
                                      "acc": fix.horizontalAccuracy, "t": fix.timestamp.timeIntervalSince1970 * 1000,
                                      "alt": fix.altitude, "altAcc": fix.verticalAccuracy])
    }

    /// How far true north is from the compass here. The game used to assume Ohio.
    public func locationManager(_ manager: CLLocationManager, didUpdateHeading heading: CLHeading) {
        guard heading.trueHeading >= 0 else { return }
        var off = heading.trueHeading - heading.magneticHeading
        if off > 180 { off -= 360 } else if off < -180 { off += 360 }
        notifyListeners("north", data: ["off": off])
        manager.stopUpdatingHeading()
    }

    public func locationManager(_ manager: CLLocationManager, didFailWithError error: Error) {
        if (error as? CLError)?.code == .denied { notifyListeners("lost", data: [:]) }
    }

    // MARK: - Ways on foot, from Apple Maps

    private func point(_ value: Any?) -> CLLocationCoordinate2D? {
        guard let p = value as? [String: Any], let lat = (p["lat"] as? NSNumber)?.doubleValue,
              let lng = (p["lng"] as? NSNumber)?.doubleValue else { return nil }
        return CLLocationCoordinate2D(latitude: lat, longitude: lng)
    }

    private func way(_ from: CLLocationCoordinate2D, _ to: CLLocationCoordinate2D, _ done: @escaping (MKRoute?) -> Void) {
        let ask = MKDirections.Request()
        ask.source = MKMapItem(placemark: MKPlacemark(coordinate: from))
        ask.destination = MKMapItem(placemark: MKPlacemark(coordinate: to))
        ask.transportType = .walking
        MKDirections(request: ask).calculate { answer, _ in done(answer?.routes.first) }
    }

    private func line(_ polyline: MKPolyline) -> [CLLocationCoordinate2D] {
        var points = [CLLocationCoordinate2D](repeating: CLLocationCoordinate2D(), count: polyline.pointCount)
        polyline.getCoordinates(&points, range: NSRange(location: 0, length: polyline.pointCount))
        return points
    }

    /// The nearest spot to `to` that a walker starting at `from` can reach
    @objc func snap(_ call: CAPPluginCall) {
        guard let from = point(call.getObject("from")), let to = point(call.getObject("to")) else { return call.reject("No points") }
        DispatchQueue.main.async {
            self.way(from, to) { route in
                guard let route, let end = self.line(route.polyline).last else { return call.reject("No way there") }
                let gap = CLLocation(latitude: end.latitude, longitude: end.longitude)
                    .distance(from: CLLocation(latitude: to.latitude, longitude: to.longitude))
                call.resolve(["lat": end.latitude, "lng": end.longitude, "distance": gap])
            }
        }
    }

    /// Answers in the shape the game already reads
    @objc func route(_ call: CAPPluginCall) {
        let stops = (call.getArray("points") ?? []).compactMap { point($0) }
        guard stops.count > 1 else { return call.reject("No points") }
        var total = 0.0, path: [[Double]] = [], legs: [[String: Any]] = []

        func next(_ i: Int) {
            guard i < stops.count - 1 else {
                return call.resolve(["routes": [["distance": total, "geometry": ["coordinates": path], "legs": legs] as [String: Any]]])
            }
            way(stops[i], stops[i + 1]) { route in
                guard let route else { return call.reject("No way there") }
                total += route.distance
                path += self.line(route.polyline).map { [$0.longitude, $0.latitude] }
                let steps: [[String: Any]] = route.steps.enumerated().map { n, step in
                    let text = step.instructions, low = text.lowercased()
                    let name = text.range(of: " onto ").map { String(text[$0.upperBound...]) } ?? ""
                    let type = n == route.steps.count - 1 ? "arrive" : n == 0 ? "depart" : "turn"
                    let side = low.contains("left") ? "left" : low.contains("right") ? "right" : "straight"
                    return ["distance": step.distance, "name": name, "maneuver": ["type": type, "modifier": side]]
                }
                legs.append(["steps": steps])
                next(i + 1)
            }
        }
        DispatchQueue.main.async { next(0) }
    }

    // MARK: - The Home Screen widget

    /// What the widget shows besides miles from Apple Health: the player's colors, rank, and the game's own count for today
    @objc func glance(_ call: CAPPluginCall) {
        guard let shared = UserDefaults(suiteName: group) else { return call.resolve() }
        for key in ["flame", "ground", "ink", "line", "rank"] { if let value = call.getString(key) { shared.set(value, forKey: key) } }
        shared.set(call.getDouble("miles") ?? 0, forKey: "miles")
        shared.set(Date(), forKey: "at")
        WidgetCenter.shared.reloadTimelines(ofKind: "Sextant")
        call.resolve()
    }

    // MARK: - Touch

    @objc func buzz(_ call: CAPPluginCall) {
        let big = call.getBool("big") ?? false
        DispatchQueue.main.async {
            if big { UINotificationFeedbackGenerator().notificationOccurred(.success) } else { UIImpactFeedbackGenerator(style: .medium).impactOccurred() }
            call.resolve()
        }
    }
}
