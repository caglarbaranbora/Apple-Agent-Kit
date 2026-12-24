# Directions and ETA

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.mapkit.directions-and-eta
artifact_type: knowledge
title: Directions and ETA
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines MKDirections requests -- transit for travel time only, cycling and its listed availability, ETA versus route time, alternate routes, throttling and request reuse -- and opening the Maps app with launch options or unified Maps URLs.
domain: MapKit
tags:
  - mapkit
  - directions
  - eta
references:
  - https://developer.apple.com/documentation/mapkit/mkdirections
  - https://developer.apple.com/documentation/mapkit/mkdirectionstransporttype/transit
  - https://developer.apple.com/documentation/mapkit/mkdirectionstransporttype/cycling
  - https://developer.apple.com/documentation/updates/mapkit
  - https://developer.apple.com/documentation/mapkit/mkdirections/calculateeta(completionhandler:)
  - https://developer.apple.com/documentation/mapkit/mkdirections/etaresponse/expectedtraveltime
  - https://developer.apple.com/documentation/mapkit/mkdirections/etaresponse/expectedarrivaldate
  - https://developer.apple.com/documentation/mapkit/mkroute/expectedtraveltime
  - https://developer.apple.com/documentation/mapkit/mkdirections/request/requestsalternateroutes
  - https://developer.apple.com/documentation/mapkit/mkmapitem/forcurrentlocation()
  - https://developer.apple.com/documentation/mapkit/mkmapitem/openinmaps(launchoptions:)
  - https://developer.apple.com/documentation/mapkit/mkmapitem/openinmaps(launchoptions:from:completionhandler:)
  - https://developer.apple.com/documentation/mapkit/mkmapitem/openmaps(with:launchoptions:)
  - https://developer.apple.com/documentation/mapkit/unified-map-urls
depends_on: []
related:
  - knowledge.mapkit.map-display-and-camera
  - knowledge.mapkit.geocoding-and-addresses
last_updated: 2026-12-24
```

## Intent

This contract defines how an agent gets a route or travel time, and hands navigation to Maps.

## Scope

### Included

-   `MKDirections` routes and travel times, `openInMaps`, and Maps URLs

### Excluded

-   Showing a map — see `map-display-and-camera`; geocoding — see `geocoding-and-addresses`

## Rules

### Rule 1

Agents MUST NOT request a transit route. The `transit` type "is only supported for estimating time
of arrival": call `calculateETA()`, and open Maps for the route itself.

### Rule 2

Agents MUST use `.cycling` for bike routes, and MUST NOT put it behind an iOS 26 check only to
compile. The reference lists it from iOS 14 and watchOS 7, while MapKit updates announces cycling
directions in June 2025. Apple does not say what an earlier system returns, so handle an error
there.

### Rule 3

Agents MUST call `calculateETA()` when only the time is needed: estimates "take much less time to
generate than directions". For an arrival time show `ETAResponse.expectedArrivalDate`; for a
duration, `ETAResponse.expectedTravelTime`, in seconds, calculated "taking expected traffic into
account". `MKRoute.expectedTravelTime` applies "under ideal conditions".

### Rule 4

Agents MUST set `requestsAlternateRoutes` to `true` to offer a choice; the default is `false`. More
than one route is still not certain: "The server returns additional routes only if they’re available
and represent a reasonable path that the user might take."

### Rule 5

Agents MUST use one `MKDirections` per request, and cancel the one that a new request replaces. Calling
`calculate()` while a request is in process ends with an error. Agents MUST "make requests only when
you plan to present the corresponding route information to the user", and handle
`MKError.loadingThrottled`. Those pages give no number, so agents MUST NOT state one.

### Rule 6

Agents MUST use `MKMapItem.forCurrentLocation()` as the source for the person's location. It
"doesn’t contain any coordinate data"; Core Location provides the position.

### Rule 7

To start navigation, agents MUST call `openInMaps` with `MKLaunchOptionsDirectionsModeKey`, which
routes from the current location. `openInMaps(launchOptions:)` "is a blocking call"; the
asynchronous `openInMaps(launchOptions:from:)` takes the scene (iOS, visionOS; on macOS 14.4 use
`await openInMaps(launchOptions:)`; watchOS has only the blocking call). With `openMaps(with:launchOptions:)`
and that key, "the `mapItems` array may have no more than two items in it."

### Rule 8

For links and routes with several stops, agents MUST use the unified URLs (iOS 18.4, macOS 15.4,
watchOS 11.4): `https://maps.apple.com/directions` with `destination`, optional `source`, repeated
`waypoint`, and `mode`. A `destination-place-id` "also requires the `destination` parameter".

## Compliant Example

```swift
func transitTime(to destination: MKMapItem) async throws -> TimeInterval {
    let request = MKDirections.Request()
    request.source = .forCurrentLocation()
    request.destination = destination
    request.transportType = .transit
    return try await MKDirections(request: request).calculateETA().expectedTravelTime
}

let mode = [MKLaunchOptionsDirectionsModeKey: MKLaunchOptionsDirectionsModeTransit]
await destination.openInMaps(launchOptions: mode, from: scene)
```
Shows the travel time, and leaves the transit route to Maps. (Rules 1, 3, 6, 7)

## Non-Compliant Example

```swift
request.transportType = .transit
let route = try await MKDirections(request: request).calculate().routes[0]
arrivalLabel = Date.now + route.expectedTravelTime
```
Asks for a transit route (Rule 1), and shows an ideal time as the arrival (Rule 3).

## Dependencies

None.

## References

-   [Apple Developer — MKDirections](https://developer.apple.com/documentation/mapkit/mkdirections)
-   [Apple Developer — MKDirectionsTransportType.transit](https://developer.apple.com/documentation/mapkit/mkdirectionstransporttype/transit)
-   [Apple Developer — MKDirectionsTransportType.cycling](https://developer.apple.com/documentation/mapkit/mkdirectionstransporttype/cycling)
-   [Apple Developer — MapKit updates](https://developer.apple.com/documentation/updates/mapkit)
-   [Apple Developer — MKDirections.calculateETA(completionHandler:)](https://developer.apple.com/documentation/mapkit/mkdirections/calculateeta(completionhandler:))
-   [Apple Developer — MKDirections.ETAResponse.expectedTravelTime](https://developer.apple.com/documentation/mapkit/mkdirections/etaresponse/expectedtraveltime)
-   [Apple Developer — MKMapItem.openInMaps(launchOptions:)](https://developer.apple.com/documentation/mapkit/mkmapitem/openinmaps(launchoptions:))
-   [Apple Developer — MKMapItem.openInMaps(launchOptions:from:completionHandler:)](https://developer.apple.com/documentation/mapkit/mkmapitem/openinmaps(launchoptions:from:completionhandler:))
-   [Apple Developer — Adopting unified Maps URLs](https://developer.apple.com/documentation/mapkit/unified-map-urls)
