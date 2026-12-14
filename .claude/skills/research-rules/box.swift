// Gọi qua images.py. Args: box|blur in out x,y,w,h... (tỉ lệ 0–1, gốc trên-trái)
// box: vẽ khung đỏ. blur: làm mờ mạnh vùng đó (che dữ liệu cá nhân).
import CoreImage
import Foundation
import ImageIO
import UniformTypeIdentifiers

let a = CommandLine.arguments
let mode = a[1]
guard let src = CGImageSourceCreateWithURL(URL(fileURLWithPath: a[2]) as CFURL, nil),
      let img = CGImageSourceCreateImageAtIndex(src, 0, nil),
      let ctx = CGContext(data: nil, width: img.width, height: img.height, bitsPerComponent: 8, bytesPerRow: 0,
                          space: CGColorSpaceCreateDeviceRGB(), bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)
else { fatalError("Không đọc được ảnh \(a[2])") }

let W = CGFloat(img.width), H = CGFloat(img.height)
let rects = a[4...].map { r -> CGRect in
    let v = r.split(separator: ",").map { CGFloat(Double($0)!) }
    return CGRect(x: v[0] * W, y: (1 - v[1] - v[3]) * H, width: v[2] * W, height: v[3] * H)  // CG gốc dưới-trái
}

var base = img
if mode == "blur" {
    let ci = CIImage(cgImage: img)
    // Pixel hóa rồi làm mờ: chữ và mặt không đọc lại được.
    let mosaic = ci.clampedToExtent().applyingFilter("CIPixellate", parameters: ["inputScale": max(8, W / 25)])
        .applyingGaussianBlur(sigma: max(6, W / 40)).cropped(to: ci.extent)
    var out = ci
    for r in rects { out = mosaic.cropped(to: r).composited(over: out) }
    base = CIContext().createCGImage(out, from: ci.extent)!
}
ctx.draw(base, in: CGRect(x: 0, y: 0, width: W, height: H))
if mode == "box" {
    ctx.setStrokeColor(CGColor(red: 1, green: 0.1, blue: 0.1, alpha: 1))
    ctx.setLineWidth(max(3, W / 150))
    rects.forEach { ctx.stroke($0) }
}
let dst = CGImageDestinationCreateWithURL(URL(fileURLWithPath: a[3]) as CFURL, UTType.png.identifier as CFString, 1, nil)!
CGImageDestinationAddImage(dst, ctx.makeImage()!, nil)
guard CGImageDestinationFinalize(dst) else { fatalError("Không ghi được \(a[3])") }
