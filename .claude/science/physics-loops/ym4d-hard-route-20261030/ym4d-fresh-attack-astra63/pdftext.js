// Local PDFKit text extraction only, no application calls.
ObjC.import("Foundation");
ObjC.import("PDFKit");
function run(argv) {
    const path=$.NSString.stringWithString(argv[0]).stringByStandardizingPath;
    const url=$.NSURL.fileURLWithPath(path);
    const document=$.PDFDocument.alloc.initWithURL(url);
    const count=Number(document.pageCount);
    if(!(count>0)) throw Error("Unable to read PDF");
    const lines=[];
    for (let i=0;i<count;i++) {
        let data=ObjC.unwrap(document.pageAtIndex(i).string);
        if(typeof data!=="string") throw Error("Unable to extract page "+(i+1));
        lines.push("--- Page "+(i+1)+" ---",data);
    }
    return lines.join("\n");
}
