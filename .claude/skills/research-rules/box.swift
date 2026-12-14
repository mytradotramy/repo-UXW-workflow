// Vẽ khung đỏ lên ảnh. Gọi qua images.py box. Args: in out x,y,w,h... (tỉ lệ 0–1, gốc trên-trái)
import CoreGraphics
import Foundation
import ImageIO
import UniformTypeIdentifiers

let a = CommandLine.arguments
guard let src = CGImageSourceCreateWithURL(URL(fileURLWithPath: a[1]) as CFURL, nil),
      let img = CGImageSourceCreateImageAtIndex(src, 0, nil),
      let ctx = CGContext(data: nil, width: img.width, height: img.height, bitsPerComponent: 8, bytesPerRow: 0,
                          space: CGColorSpaceCreateDeviceRGB(), bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)
else { fatalError("Không đọc được ảnh \(a[1])") }

let W = CGFloat(img.width), H = CGFloat(img.height)
ctx.draw(img, in: CGRect(x: 0, y: 0, width: W, height: H))
ctx.setStrokeColor(CGColor(red: 1, green: 0.1, blue: 0.1, alpha: 1))
ctx.setLineWidth(max(3, W / 150))
for r in a[3...] {
    let v = r.split(separator: ",").map { CGFloat(Double($0)!) }
    ctx.stroke(CGRect(x: v[0] * W, y: (1 - v[1] - v[3]) * H, width: v[2] * W, height: v[3] * H))  // CG gốc dưới-trái
}
let dst = CGImageDestinationCreateWithURL(URL(fileURLWithPath: a[2]) as CFURL, UTType.png.identifier as CFString, 1, nil)!
CGImageDestinationAddImage(dst, ctx.makeImage()!, nil)
guard CGImageDestinationFinalize(dst) else { fatalError("Không ghi được \(a[2])") }
