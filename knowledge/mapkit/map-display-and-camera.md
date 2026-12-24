# Map Display and Camera

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.mapkit.map-display-and-camera
artifact_type: knowledge
title: Map Display and Camera
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines the iOS 17 SwiftUI Map with its content builder, camera position, selection, controls and user location, the deprecated coordinateRegion form, and MKMapView annotation reuse, clustering and the soft-deprecated map properties.
domain: MapKit
tags:
  - mapkit
  - map
  - annotations
references:
  - https://developer.apple.com/documentation/mapkit/map/init(coordinateregion:interactionmodes:showsuserlocation:usertrackingmode:annotationitems:annotationcontent:)
  - https://developer.apple.com/documentation/mapkit/deprecated-symbols
  - https://developer.apple.com/documentation/mapkit/mapcameraposition
  - https://developer.apple.com/documentation/mapkit/mapcontent/tag(_:)
  - https://developer.apple.com/documentation/mapkit/mapselection
  - https://developer.apple.com/documentation/swiftui/view/mapcontrols(_:)
  - https://developer.apple.com/documentation/mapkit/mapkit-for-swiftui
  - https://developer.apple.com/documentation/mapkit/mkannotationview/clusteringidentifier
  - https://developer.apple.com/documentation/mapkit/annotating-a-map-with-custom-data
  - https://developer.apple.com/documentation/mapkit/mkmapview/maptype
  - https://developer.apple.com/documentation/mapkit/mkmapview/showstraffic
  - https://developer.apple.com/videos/play/wwdc2023/10043/
  - https://developer.apple.com/videos/play/wwdc2024/10097/
depends_on: []
related:
  - knowledge.mapkit.place-search-and-identifiers
  - knowledge.core-location.authorization-and-usage-strings
  - knowledge.uikit.swiftui-view-representable
last_updated: 2026-12-24
```

## Intent

This contract defines how an agent shows a map and controls its content and camera.

## Scope

### Included

-   SwiftUI `Map`, and annotation reuse, clustering, and configuration in `MKMapView`

### Excluded

-   Place cards — see `place-search-and-identifiers`; location permission — see `core-location`
-   Wrapping `MKMapView` for SwiftUI — `knowledge.uikit.swiftui-view-representable`

## Rules

### Rule 1

Agents MUST use the `Map` initializers with a content builder (iOS 17, macOS 14, watchOS 10). The
`coordinateRegion:` and `mapRect:` initializers are deprecated from those versions: "Use Map
initializers that take a MapContentBuilder instead." Their companion types are deprecated too: use
`Marker` for `MapMarker` and `MapPin`, `Annotation` for `MapAnnotation`, and
`MapCameraPosition.userLocation` for `MapUserTrackingMode`. Draw routes and areas with
`MapPolyline`, `MapPolygon`, and `MapCircle`.

### Rule 2

Agents MUST pass `position:` a binding when the app moves the camera later, and set it again when
new results arrive. Once a person moves the map, "the map resets the position to a value that
specifies positionedByUser" and no longer frames new content. Read the visible area in
`onMapCameraChange`, which runs when the interaction ends unless `frequency: .continuous` is passed.

### Rule 3

Agents MUST give the map a selection binding when markers have to respond to taps. `Marker(item:)`
works with an `MKMapItem` selection; other content needs a `.tag` with the selection's type, unless
a `ForEach` id already has that type. To
select the app's content and Apple's map features together, use `MapSelection` (iOS 18): "you can
support selection of both your own content and map features found on the map itself".

### Rule 4

Agents MUST show the person's location with `UserAnnotation()`, and pass
`MapCameraPosition.userLocation(fallback:)` a useful fallback. It is used "when the user’s location is not known".

### Rule 5

Agents MUST list `MapCompass()` and `MapScaleView()` (not on watchOS) in `mapControls` when they add another control
and want to keep these defaults. Inside it, "Custom frames and alignments set on controls are
ignored." To position a control freely, place it outside and connect it with `scope:` and
`mapScope(_:)`.

Agents MUST place their own UI with `safeAreaInset`, so that it does not cover "system-provided
controls that can appear on the map, such as the Apple Maps logo and Legal link."

### Rule 6

Agents MUST use `MKMapView` when nearby annotations have to cluster: set `clusteringIdentifier` to
the same value on each annotation view. The default is `nil`, "which prevents MapKit from clustering
the annotation view with other annotation views." The MapKit for SwiftUI reference lists no
clustering API, so agents MUST NOT invent a `Marker` modifier for it. Register the view classes,
dequeue them by identifier, and return `nil` for `MKUserLocation`.

### Rule 7

Agents MUST choose the style of an `MKMapView` with `preferredConfiguration`. Its `mapType`,
`showsTraffic`, `showsBuildings` and `pointOfInterestFilter` properties are soft-deprecated: the pages
list 27.3, but the SDK gives no version and the compiler no warning. Do not add a 27.3 check.

## Compliant Example

```swift
Map(position: $position, selection: $selection) {   // selection: MKMapItem?
    ForEach(results, id: \.self) { Marker(item: $0) }
    UserAnnotation()
}
.mapControls { MapUserLocationButton(); MapCompass(); MapScaleView() }
.onMapCameraChange { visibleRegion = $0.region }
.onChange(of: results) { position = .automatic }
```
New results are framed even after a person moved the map. (Rules 1–5)

## Non-Compliant Example

```swift
Map(coordinateRegion: $region, showsUserLocation: true, annotationItems: places) {
    MapPin(coordinate: $0.coordinate)
}
```
Uses the deprecated initializer and pin (Rule 1), and has no selection (Rule 3).

## Dependencies

None.

## References

-   [Apple Developer — Map initializer with coordinateRegion and annotationItems (deprecated)](https://developer.apple.com/documentation/mapkit/map/init(coordinateregion:interactionmodes:showsuserlocation:usertrackingmode:annotationitems:annotationcontent:))
-   [Apple Developer — MapKit for SwiftUI: Deprecated Symbols](https://developer.apple.com/documentation/mapkit/deprecated-symbols)
-   [Apple Developer — MapCameraPosition](https://developer.apple.com/documentation/mapkit/mapcameraposition)
-   [Apple Developer — MapContent.tag(_:)](https://developer.apple.com/documentation/mapkit/mapcontent/tag(_:))
-   [Apple Developer — MapSelection](https://developer.apple.com/documentation/mapkit/mapselection)
-   [Apple Developer — mapControls(_:)](https://developer.apple.com/documentation/swiftui/view/mapcontrols(_:))
-   [Apple Developer — MapKit for SwiftUI](https://developer.apple.com/documentation/mapkit/mapkit-for-swiftui)
-   [Apple Developer — MKAnnotationView.clusteringIdentifier](https://developer.apple.com/documentation/mapkit/mkannotationview/clusteringidentifier)
-   [Apple Developer — Annotating a Map with Custom Data](https://developer.apple.com/documentation/mapkit/annotating-a-map-with-custom-data)
-   [Apple Developer — MKMapView.mapType](https://developer.apple.com/documentation/mapkit/mkmapview/maptype)
