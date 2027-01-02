// Dump the text layer of a PDF page by page and render chosen pages to PNG.
// Usage: swift pdf_dump.swift <pdf> <outdir> [first last scale]
import Foundation
import PDFKit
import AppKit
let args = CommandLine.arguments
guard args.count >= 3, let doc = PDFDocument(url: URL(fileURLWithPath: args[1])) else { print("cannot open"); exit(1) }
let out = URL(fileURLWithPath: args[2])
let first = args.count > 3 ? Int(args[3])! : 1
let last = args.count > 4 ? Int(args[4])! : doc.pageCount
let scale = args.count > 5 ? CGFloat(Double(args[5])!) : 2.0
print("pages", doc.pageCount)
var all = ""
for i in 0..<doc.pageCount {
    guard let page = doc.page(at: i) else { continue }
    let s = page.string ?? ""
    all += "\n=====PAGE \(i+1)=====\n" + s
    if i+1 >= first && i+1 <= last {
        let b = page.bounds(for: .mediaBox)
        let size = NSSize(width: b.width*scale, height: b.height*scale)
        let img = page.thumbnail(of: size, for: .mediaBox)
        if let tiff = img.tiffRepresentation, let rep = NSBitmapImageRep(data: tiff), let png = rep.representation(using: .png, properties: [:]) {
            try? png.write(to: out.appendingPathComponent(String(format: "page-%02d.png", i+1)))
        }
    }
}
try? all.write(to: out.appendingPathComponent("text.txt"), atomically: true, encoding: .utf8)
