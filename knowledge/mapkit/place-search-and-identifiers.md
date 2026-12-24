# Place Search and Identifiers

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.mapkit.place-search-and-identifiers
artifact_type: knowledge
title: Place Search and Identifiers
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines MKLocalSearch and MKLocalSearchCompleter with region priority and address filters, storing a Place ID instead of map data, removing duplicate places, PlaceDescriptor for places without an ID, and place cards.
domain: MapKit
tags:
  - mapkit
  - search
  - place-id
references:
  - https://developer.apple.com/documentation/mapkit/mklocalsearch/request/region
  - https://developer.apple.com/documentation/mapkit/mklocalsearchregionpriority/required
  - https://developer.apple.com/documentation/mapkit/mklocalsearchcompleter
  - https://developer.apple.com/documentation/mapkit/mkaddressfilter
  - https://developer.apple.com/documentation/mapkit/mkpointofinterestcategory/restarea
  - https://developer.apple.com/documentation/mapkit/interacting-with-nearby-points-of-interest
  - https://developer.apple.com/documentation/mapkit/identifying-unique-locations-with-place-ids
  - https://developer.apple.com/support/terms/apple-developer-program-license-agreement/
  - https://developer.apple.com/documentation/geotoolbox/placedescriptor
  - https://developer.apple.com/documentation/swiftui/view/mapitemdetailsheet(item:displaysmap:)
  - https://developer.apple.com/documentation/swiftui/view/mapfeatureselectionaccessory(_:)
  - https://developer.apple.com/videos/play/wwdc2025/204/
depends_on: []
related:
  - knowledge.mapkit.map-display-and-camera
  - knowledge.mapkit.geocoding-and-addresses
last_updated: 2026-12-24
```

## Intent

This contract defines how an agent finds places, keeps a reference to one, and shows its details.

## Scope

### Included

-   Search, completion, filters, Place IDs, `PlaceDescriptor`, and place cards

### Excluded

-   Geocoding — see `geocoding-and-addresses`; marker selection — see `map-display-and-camera`

## Rules

### Rule 1

Agents MUST NOT treat a search `region` as a limit: "It’s merely a hint to the search engine." When
results have to stay inside it, set `regionPriority` to `.required` (iOS 18), documented as "no
results can originate from outside the specified region."

### Rule 2

For suggestions, agents MUST keep one `MKLocalSearchCompleter` with a delegate and update its
`queryFragment` as the person types. No extra debounce is needed: "the completer object waits a
short amount of time for the query string to stabilize." Search the chosen suggestion with
`MKLocalSearch.Request(completion:)`.

### Rule 3

Agents MUST set `resultTypes` to the wanted kind, then narrow it with `pointOfInterestFilter`, or
with `addressFilter` (iOS 18) to match only, for example, `.locality`. New point-of-interest
categories need an availability check: `restArea` is one of those introduced in iOS 27.

### Rule 4

To remember a place, agents MUST store `identifier?.rawValue` (iOS 18) and fetch the place again
with `MKMapItemRequest(mapItemIdentifier:)`, which takes the result of the failable
`MKMapItem.Identifier(rawValue:)`. The identifier is optional, and a stored one "might fail to
resolve from a lookup", so handle both.

### Rule 5

Agents MUST NOT save the name, address, or coordinate from a result permanently without telling the
developer about Attachment 6, section 2.5 of the license: "Unless otherwise expressly permitted in
writing by Apple, Map Data may not be cached, pre-fetched, or stored by You or Your Application,
website, or web application other than on a temporary and limited basis", and must be deleted
afterwards. For results shown without a map, name section 2.4. Map Data includes "latitude and longitude coordinates" and "points of interest".
Place IDs "are exempt from the storage restrictions in Section 2.5 of Attachment 6".

### Rule 6

Agents MUST NOT detect duplicates by comparing Place IDs alone: "Multiple different Place IDs might
refer to the same place." Before adding one, check the set for the item's `alternateIdentifiers`.
That list is "nonexhaustive", so Apple also advises a periodic cleanup.

### Rule 7

When the developer has a name with an address or coordinate but no ID, agents MUST use a GeoToolbox
`PlaceDescriptor` with `MKMapItemRequest(placeDescriptor:)` (iOS 26), and MUST validate the input:
from iOS 27, an empty `representations` array, an empty address, or an invalid coordinate "results
in a crash." `commonName` "is not intended for private data like Mom’s House".

### Rule 8

Agents MUST use the system place card for opening hours, which `MKMapItem` does not expose (iOS 18,
macOS 15, visionOS 2). On a map with a selection binding, put `mapItemDetailSelectionAccessory(_:)` on the content, or
`mapFeatureSelectionAccessory(_:)` on the map for Apple's own places (not listed for macOS).
Elsewhere, use `mapItemDetailSheet(item:displaysMap:)`; `displaysMap` must be `true` "if the
application UI is not already showing the place in a map view."

## Compliant Example

```swift
request.resultTypes = .pointOfInterest
request.regionPriority = .required   // iOS 18
let items = try await MKLocalSearch(request: request).start().mapItems

func save(_ item: MKMapItem, in saved: inout Set<String>) {
    guard let identifier = item.identifier else { return }
    let known = item.alternateIdentifiers.map(\.rawValue) + [identifier.rawValue]
    if saved.isDisjoint(with: known) { saved.insert(identifier.rawValue) }
}
```
Results stay in the region, and only Place IDs are stored. (Rules 1–6)

## Non-Compliant Example

```swift
favorites.append(Favorite(name: item.name, coordinate: item.location.coordinate))
```
Saves map data that goes stale and that the license restricts. (Rules 4, 5)

## Dependencies

None.

## References

-   [Apple Developer — MKLocalSearch.Request.region](https://developer.apple.com/documentation/mapkit/mklocalsearch/request/region)
-   [Apple Developer — MKLocalSearchCompleter](https://developer.apple.com/documentation/mapkit/mklocalsearchcompleter)
-   [Apple Developer — MKAddressFilter](https://developer.apple.com/documentation/mapkit/mkaddressfilter)
-   [Apple Developer — Interacting with nearby points of interest](https://developer.apple.com/documentation/mapkit/interacting-with-nearby-points-of-interest)
-   [Apple Developer — Identifying unique locations with Place IDs](https://developer.apple.com/documentation/mapkit/identifying-unique-locations-with-place-ids)
-   [Apple Developer — Apple Developer Program License Agreement, Attachment 6](https://developer.apple.com/support/terms/apple-developer-program-license-agreement/)
-   [Apple Developer — PlaceDescriptor](https://developer.apple.com/documentation/geotoolbox/placedescriptor)
-   [Apple Developer — mapItemDetailSheet(item:displaysMap:)](https://developer.apple.com/documentation/swiftui/view/mapitemdetailsheet(item:displaysmap:))
-   [Apple Developer — mapFeatureSelectionAccessory(_:)](https://developer.apple.com/documentation/swiftui/view/mapfeatureselectionaccessory(_:))
