# Geocoding and Addresses

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.mapkit.geocoding-and-addresses
artifact_type: knowledge
title: Geocoding and Addresses
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines MKGeocodingRequest and MKReverseGeocodingRequest (iOS 26) in place of CLGeocoder, the deprecation status of CLGeocoder, MKPlacemark and CLPlacemark, address formatting with MKAddressRepresentations, request limits, and showing an address with its map.
domain: MapKit
tags:
  - mapkit
  - geocoding
  - address
references:
  - https://developer.apple.com/documentation/corelocation/clgeocoder
  - https://developer.apple.com/documentation/corelocation/clplacemark
  - https://developer.apple.com/documentation/mapkit/mkplacemark
  - https://developer.apple.com/documentation/mapkit/mkgeocodingrequest
  - https://developer.apple.com/documentation/mapkit/mkgeocodingrequest/init(addressstring:)
  - https://developer.apple.com/documentation/mapkit/mkreversegeocodingrequest
  - https://developer.apple.com/documentation/mapkit/mkmapitem/placemark
  - https://developer.apple.com/documentation/mapkit/mkmapitem/init(placemark:)
  - https://developer.apple.com/documentation/mapkit/mkaddress/init(fulladdress:shortaddress:)
  - https://developer.apple.com/documentation/mapkit/mkaddressrepresentations
  - https://developer.apple.com/documentation/mapkit/mkerror/loadingthrottled
  - https://developer.apple.com/support/terms/apple-developer-program-license-agreement/
  - https://developer.apple.com/videos/play/wwdc2025/204/
depends_on: []
related:
  - knowledge.mapkit.place-search-and-identifiers
  - knowledge.core-location.location-updates-and-delivery
last_updated: 2026-12-24
```

## Intent

This contract defines how an agent turns an address into a coordinate, a coordinate into an address,
and formats the result.

## Scope

### Included

-   Forward and reverse geocoding, address text, and the APIs they replace

### Excluded

-   Obtaining the person's location — `knowledge.core-location.location-updates-and-delivery`
-   Finding a business or landmark — see `place-search-and-identifiers`

## Rules

### Rule 1

Agents MUST use `MKGeocodingRequest` for an address and `MKReverseGeocodingRequest` for a coordinate
on iOS 26, macOS 26, watchOS 26, tvOS 26, visionOS 26, and later. For earlier versions, keep
`CLGeocoder` in the `else` branch of an availability check.

### Rule 2

Agents MUST give the deprecation versions as Apple lists them:

| API | Deprecated | Use |
|---|---|---|
| `CLGeocoder` | 26.0 on every platform | "Use MapKit" |
| `MKPlacemark`, `MKMapItem.placemark`, `MKMapItem(placemark:)` | 26.0 on every platform | `location`, `address`, `addressRepresentations`, `MKMapItem(location:address:)` |
| `CLPlacemark` | Soft-deprecated: the page lists 27.3 (27.0 on Mac Catalyst, tvOS), the SDK `API_TO_BE_DEPRECATED`; no compiler warning | "Use either GeoToolbox.PlaceDescriptor or MapKit" |

### Rule 3

Agents MUST unwrap the request: `init(addressString:)` returns "`nil` if the provided
`addressString` is empty", and `init(location:)` is failable for invalid coordinates. Results come
from `try await request.mapItems`, an array that "should contain only one entry" for most requests.
Agents MUST NOT expect business details in it: "it will not contain rich information for a place of
interest."

### Rule 4

Agents MUST format an address with `addressRepresentations`: `cityWithContext`, `cityName`,
`regionName`, or `fullAddress(includingRegion:singleLine:)`. It is optional and "only available on
map items returned from MapKit APIs", so fall back to `address`. Agents MUST NOT split `fullAddress`
to recover a street or postal code. `MKAddress` "has two string properties, fullAddress and
shortAddress", and neither class lists a street or postal code property. If the app needs those
fields, tell the developer. An `MKAddress` made by the app for a place card needs a multi-line
`fullAddress`.

### Rule 5

Agents MUST limit requests. The advice on the `CLGeocoder` page: "Send at most one geocoding request
for any one user action", reuse results for the same location, and while the person moves, "you
should not send more than one geocoding request per minute." The MapKit request pages give no
number, so agents MUST NOT state one for them. Too many requests fail with
`MKError.loadingThrottled`, or with `CLError.Code.network` from `CLGeocoder`.

### Rule 6

When a result appears without a map, agents MUST tell the developer about Attachment 6, section 2.4
of the license: "You may not surface Map Data within Your Application, website, or web application
without displaying the corresponding Apple map provided through the Apple Maps Service". Apple's
example is an address result.

## Compliant Example

```swift
func cityLabel(for location: CLLocation) async throws -> String? {
    if #available(iOS 26, *) {
        guard let request = MKReverseGeocodingRequest(location: location) else { return nil }
        let item = try await request.mapItems.first
        return item?.addressRepresentations?.cityWithContext ?? item?.address?.shortAddress
    }
    return try await CLGeocoder().reverseGeocodeLocation(location).first?.locality
}
```
Current API first, the older one only below iOS 26. For a label without a map, see Rule 6. (Rules 1, 3, 4)

## Non-Compliant Example

```swift
let placemark = try await CLGeocoder().geocodeAddressString(address).first
let item = MKMapItem(placemark: MKPlacemark(placemark: placemark!))
let zip = item.address?.fullAddress.split(separator: " ").last
```
Deprecated since iOS 26 (Rules 1, 2), and guesses a field from text (Rule 4).

## Dependencies

None.

## References

-   [Apple Developer — CLGeocoder](https://developer.apple.com/documentation/corelocation/clgeocoder)
-   [Apple Developer — CLPlacemark](https://developer.apple.com/documentation/corelocation/clplacemark)
-   [Apple Developer — MKPlacemark](https://developer.apple.com/documentation/mapkit/mkplacemark)
-   [Apple Developer — MKGeocodingRequest](https://developer.apple.com/documentation/mapkit/mkgeocodingrequest)
-   [Apple Developer — MKReverseGeocodingRequest](https://developer.apple.com/documentation/mapkit/mkreversegeocodingrequest)
-   [Apple Developer — MKMapItem.placemark](https://developer.apple.com/documentation/mapkit/mkmapitem/placemark)
-   [Apple Developer — MKAddressRepresentations](https://developer.apple.com/documentation/mapkit/mkaddressrepresentations)
-   [Apple Developer — MKError.loadingThrottled](https://developer.apple.com/documentation/mapkit/mkerror/loadingthrottled)
-   [Apple Developer — Apple Developer Program License Agreement, Attachment 6](https://developer.apple.com/support/terms/apple-developer-program-license-agreement/)
-   [Apple Developer — WWDC25: Go further with MapKit](https://developer.apple.com/videos/play/wwdc2025/204/)
