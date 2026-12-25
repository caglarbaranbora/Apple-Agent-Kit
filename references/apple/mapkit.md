# MapKit

Status: Approved
Version: 1.0.0

## Metadata

``` yaml
id: reference.apple.mapkit
artifact_type: reference
title: MapKit
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Reference index for Apple's MapKit documentation, with the Core Location geocoding pages it replaces, GeoToolbox PlaceDescriptor, and the Apple Maps license terms, scoped to this domain's v1.
domain: MapKit
last_updated: 2026-12-24
```

## Source

https://developer.apple.com/documentation/corelocation/clgeocoder
https://developer.apple.com/documentation/corelocation/clplacemark
https://developer.apple.com/documentation/geotoolbox/placedescriptor
https://developer.apple.com/documentation/mapkit/annotating-a-map-with-custom-data
https://developer.apple.com/documentation/mapkit/deprecated-symbols
https://developer.apple.com/documentation/mapkit/identifying-unique-locations-with-place-ids
https://developer.apple.com/documentation/mapkit/interacting-with-nearby-points-of-interest
https://developer.apple.com/documentation/mapkit/map/init(coordinateregion:interactionmodes:showsuserlocation:usertrackingmode:annotationitems:annotationcontent:)
https://developer.apple.com/documentation/mapkit/mapcameraposition
https://developer.apple.com/documentation/mapkit/mapcontent/tag(_:)
https://developer.apple.com/documentation/mapkit/mapkit-for-swiftui
https://developer.apple.com/documentation/mapkit/mapselection
https://developer.apple.com/documentation/mapkit/mkaddress/init(fulladdress:shortaddress:)
https://developer.apple.com/documentation/mapkit/mkaddressfilter
https://developer.apple.com/documentation/mapkit/mkaddressrepresentations
https://developer.apple.com/documentation/mapkit/mkannotationview/clusteringidentifier
https://developer.apple.com/documentation/mapkit/mkdirections
https://developer.apple.com/documentation/mapkit/mkdirections/calculateeta(completionhandler:)
https://developer.apple.com/documentation/mapkit/mkdirections/etaresponse/expectedarrivaldate
https://developer.apple.com/documentation/mapkit/mkdirections/etaresponse/expectedtraveltime
https://developer.apple.com/documentation/mapkit/mkdirections/request/requestsalternateroutes
https://developer.apple.com/documentation/mapkit/mkdirectionstransporttype/cycling
https://developer.apple.com/documentation/mapkit/mkdirectionstransporttype/transit
https://developer.apple.com/documentation/mapkit/mkerror/loadingthrottled
https://developer.apple.com/documentation/mapkit/mkgeocodingrequest
https://developer.apple.com/documentation/mapkit/mkgeocodingrequest/init(addressstring:)
https://developer.apple.com/documentation/mapkit/mklocalsearch/request/region
https://developer.apple.com/documentation/mapkit/mklocalsearchcompleter
https://developer.apple.com/documentation/mapkit/mklocalsearchregionpriority/required
https://developer.apple.com/documentation/mapkit/mkmapitem/forcurrentlocation()
https://developer.apple.com/documentation/mapkit/mkmapitem/init(placemark:)
https://developer.apple.com/documentation/mapkit/mkmapitem/openinmaps(launchoptions:)
https://developer.apple.com/documentation/mapkit/mkmapitem/openinmaps(launchoptions:from:completionhandler:)
https://developer.apple.com/documentation/mapkit/mkmapitem/openmaps(with:launchoptions:)
https://developer.apple.com/documentation/mapkit/mkmapitem/placemark
https://developer.apple.com/documentation/mapkit/mkmapview/maptype
https://developer.apple.com/documentation/mapkit/mkmapview/showstraffic
https://developer.apple.com/documentation/mapkit/mkplacemark
https://developer.apple.com/documentation/mapkit/mkpointofinterestcategory/restarea
https://developer.apple.com/documentation/mapkit/mkreversegeocodingrequest
https://developer.apple.com/documentation/mapkit/mkroute/expectedtraveltime
https://developer.apple.com/documentation/mapkit/unified-map-urls
https://developer.apple.com/documentation/swiftui/view/mapcontrols(_:)
https://developer.apple.com/documentation/swiftui/view/mapfeatureselectionaccessory(_:)
https://developer.apple.com/documentation/swiftui/view/mapitemdetailsheet(item:displaysmap:)
https://developer.apple.com/documentation/updates/mapkit
https://developer.apple.com/support/terms/apple-developer-program-license-agreement/
https://developer.apple.com/videos/play/wwdc2023/10043/
https://developer.apple.com/videos/play/wwdc2024/10097/
https://developer.apple.com/videos/play/wwdc2025/204/

## Purpose

Reference index for Apple's MapKit sources, scoped to this domain's v1: map
display, place search, geocoding, and directions. Core Location is cited only
for the deprecated `CLGeocoder` and `CLPlacemark`; permission and location
updates are owned by `core-location`. Attachment 6 of the license agreement is
cited for what an app may store and display. Look Around, map snapshots, tile
overlays, indoor maps, default navigation apps, MapKit JS, and the Apple Maps
Server API are out of scope.

## Primary Topics

- SwiftUI `Map` and `MKMapView`
- Local search, Place IDs, and place cards
- Geocoding requests, addresses, and the deprecated APIs
- Directions, travel times, and Maps URLs

## Used By

- knowledge/mapkit/directions-and-eta.md ([[knowledge/mapkit/directions-and-eta]])
- knowledge/mapkit/geocoding-and-addresses.md ([[knowledge/mapkit/geocoding-and-addresses]])
- knowledge/mapkit/map-display-and-camera.md ([[knowledge/mapkit/map-display-and-camera]])
- knowledge/mapkit/place-search-and-identifiers.md ([[knowledge/mapkit/place-search-and-identifiers]])
