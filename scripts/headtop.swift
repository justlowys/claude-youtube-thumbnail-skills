// Prints the top edge of the people in an image as a fraction of its height (0 = touches the top), "none" (no face)
// or "nomask" (a face, but no person outline).
// Uses Apple Vision person segmentation (accurate). Run: swift headtop.swift image.png
import Foundation
import Vision
import CoreImage
let url = URL(fileURLWithPath: CommandLine.arguments[1])
guard let img = CIImage(contentsOf: url) else { print("error"); exit(1) }
let faceReq = VNDetectFaceRectanglesRequest()
let req = VNGeneratePersonSegmentationRequest()
req.qualityLevel = .accurate
let h = VNImageRequestHandler(ciImage: img)
try h.perform([req, faceReq])
if (faceReq.results ?? []).isEmpty { print("none"); exit(0) }
guard let obs = req.results?.first else { print("nomask"); exit(0) }
let pb = obs.pixelBuffer
CVPixelBufferLockBaseAddress(pb, .readOnly)
let w = CVPixelBufferGetWidth(pb), ht = CVPixelBufferGetHeight(pb), rb = CVPixelBufferGetBytesPerRow(pb)
let base = CVPixelBufferGetBaseAddress(pb)!.assumingMemoryBound(to: UInt8.self)
var top = -1, count = 0, leftTouch = 0, rightTouch = 0
for y in 0..<ht {
  var n = 0
  for x in 0..<w { if base[y * rb + x] > 127 { n += 1 } }
  count += n
  if top < 0 && n > max(2, w / 200) { top = y }
}
if count < w * ht / 200 || top < 0 { print("nomask"); exit(0) }
print(String(format: "%.4f", Double(top) / Double(ht)))
