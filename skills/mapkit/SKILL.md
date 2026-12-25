---
name: mapkit
description: MapKit rules. Use when showing a SwiftUI Map or MKMapView, searching places (MKLocalSearch, Place ID), geocoding an address or replacing CLGeocoder, or getting directions and travel times (MKDirections).
id: skill.mapkit.foundations
title: MapKit — Foundations
version: 1.0.0
status: Approved
artifact_type: skill
domain: MapKit
routes: [knowledge.mapkit.map-display-and-camera, knowledge.mapkit.place-search-and-identifiers, knowledge.mapkit.geocoding-and-addresses, knowledge.mapkit.directions-and-eta]
related: [skill.core-location.foundations, skill.uikit.interaction]
last_updated: 2026-12-24
---

# MapKit — Foundations Skill

## Purpose

Route MapKit implementation tasks to the minimum required MapKit Knowledge
Contracts. v1 scope is showing a map, finding and storing places, geocoding,
and directions.

## Routing

Load only the contracts relevant to the task. All paths relative to
`../../knowledge/mapkit/`, from this file's directory.

-   Showing a `Map` or `MKMapView`, markers and overlays, `MapCameraPosition`, marker selection, map controls, the user's location on the map, annotation clustering, map style, `coordinateRegion` deprecation -> map-display-and-camera.md
-   Searching with `MKLocalSearch`, suggestions with `MKLocalSearchCompleter`, filters, saving a place, Place ID (`MKMapItem.Identifier`), `PlaceDescriptor`, place cards -> place-search-and-identifiers.md
-   Turning an address into a coordinate or back, `MKGeocodingRequest`, `MKReverseGeocodingRequest`, `CLGeocoder`, `CLPlacemark`, or `MKPlacemark` deprecation, formatting an address with `MKAddress` or `MKAddressRepresentations` -> geocoding-and-addresses.md
-   Routes and travel times with `MKDirections`, transit or cycling, alternate routes, `loadingThrottled`, opening the Maps app, Maps URLs -> directions-and-eta.md

Never load more than the contracts relevant to the specific question.

## Stop Conditions

Stop and report if the requested topic has no matching Knowledge Contract in
knowledge/mapkit/ — do not guess or fall back to general knowledge.

-   Location permission, accuracy, and receiving location updates — owned by `core-location`
-   Wrapping a UIKit view for SwiftUI — owned by `uikit`
-   Look Around, `MKMapSnapshotter`, tile overlays, and indoor maps (IMDF) — Deferred
-   Becoming the default navigation app, and providing directions to Maps — Deferred
-   MapKit JS and the Apple Maps Server API — Excluded; they are web and server APIs
-   Deciding whether an app complies with the Apple Maps license terms — Excluded
