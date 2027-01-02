ObjC.import('PDFKit'); ObjC.import('Foundation');
function run(argv){
  const d=$.PDFDocument.alloc.initWithURL($.NSURL.fileURLWithPath(argv[0]));
  if(d.isNil()) return 'cannot open';
  let s='';
  for(let i=0;i<d.pageCount;i++){ s+='\n[[page '+(i+1)+']]\n'+ObjC.unwrap(d.pageAtIndex(i).string); }
  $(s).writeToFileAtomicallyEncodingError(argv[1],true,$.NSUTF8StringEncoding,null);
  return argv[1].split('/').pop()+' '+d.pageCount+' pages '+s.length+' chars';
}
