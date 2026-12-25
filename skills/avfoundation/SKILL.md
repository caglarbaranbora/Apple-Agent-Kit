---
name: avfoundation
description: AVFoundation, AVFAudio and AVKit rules. Use when building a camera with AVCaptureSession, taking photos, recording video or audio, setting AVAudioSession, playing media with AVPlayer, or exporting video.
id: skill.avfoundation.foundations
title: AVFoundation — Foundations
version: 1.0.0
status: Approved
artifact_type: skill
domain: AVFoundation
routes: [knowledge.avfoundation.capture-authorization-and-session, knowledge.avfoundation.photo-and-video-capture, knowledge.avfoundation.audio-session, knowledge.avfoundation.playback, knowledge.avfoundation.asset-reading-and-export]
related: [skill.photos.foundations, skill.app-store-review-guidelines.submission]
last_updated: 2026-12-24
---

# AVFoundation — Foundations Skill

## Purpose

Route audio and video implementation tasks to the minimum required AVFoundation
Knowledge Contracts. v1 scope is camera capture, photo and movie recording, the
audio session, playback with Picture in Picture, and reading or exporting media
files. It covers the AVFoundation, AVFAudio, and AVKit frameworks.

## Routing

Load only the contracts relevant to the task. All paths relative to
`../../knowledge/avfoundation/`, from this file's directory.

-   Asking for camera access, configuring or starting an AVCaptureSession, showing a preview, a sideways preview, RotationCoordinator, session interruptions, camera direction on devices with more than one display -> capture-authorization-and-session.md
-   Taking a photo with AVCapturePhotoOutput, resolution or quality, deferred photo delivery, recording a movie file -> photo-and-video-capture.md
-   Setting an AVAudioSession category, handling interruptions or unplugged headphones, asking for microphone access, Bluetooth recording -> audio-session.md
-   Playing media with AVPlayer or VideoPlayer, observing playback, looping, background audio, Picture in Picture -> playback.md
-   Reading duration or tracks with AVURLAsset, exporting with AVAssetExportSession, making thumbnails with AVAssetImageGenerator -> asset-reading-and-export.md

Never load more than the contracts relevant to the specific question.

## Stop Conditions

Stop and report if the requested topic has no matching Knowledge Contract in
knowledge/avfoundation/ — do not guess or fall back to general knowledge.

-   Saving to the photo library, and picking photos or videos from it — owned by `photos`
-   Wording of camera and microphone usage strings — owned by `app-store-review-guidelines`
-   Wrapping a preview layer in `UIViewRepresentable` — owned by `uikit`
-   Background task scheduling — owned by `backgroundtasks`
-   LockedCameraCapture, Camera Control, and hardware capture buttons — Deferred
-   RAW, ProRAW, depth, Cinematic, and multi-camera capture — Deferred
-   HTTP Live Streaming downloads, FairPlay, and interstitials — Deferred
-   `AVAudioEngine`, `AVAudioRecorder`, and speech synthesis — Deferred
-   `AVAssetReader`, `AVAssetWriter`, compositions, and captions — Deferred
