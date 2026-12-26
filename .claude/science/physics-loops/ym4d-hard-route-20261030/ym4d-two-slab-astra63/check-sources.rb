require 'digest/sha1'
require 'json'
dir = File.expand_path('../dl', __dir__)
tree = JSON.parse(File.binread(File.join(dir, 'upstream-tree/tree.json')))
rev = 'c1bb5a5566b2bad9d593980d470439f815895317'
raise 'revision' if tree['sha'] != rev || tree.fetch('truncated')
blobs = tree['tree'].select {|item| item['type']=='blob'}.to_h {|item| [item['path'],item['sha']]}
entries = (Dir[File.join(dir,'*/*.lean')]+[File.join(dir,'upstream-readme/README.md')]).sort.map do |path|
  name = File.basename(path)
  prefix = File.basename(File.dirname(path)).split('-').first
  prefix = 'RG' if prefix=='public'
  remote = name=='README.md' ? name : "lean/YM/#{prefix}/#{name}"
  bytes = File.binread(path)
  sha = Digest::SHA1.hexdigest("blob #{bytes.bytesize}\0"+bytes)
  raise "bad blob: #{remote}" unless sha == blobs.fetch(remote)
  [remote,sha,bytes.lines.count,path.delete_prefix(dir+'/')]
end
File.open(File.join(__dir__,'source-index.tsv'),'w') do |f|
  f.puts "commit\t#{rev}"
  f.puts %w[remote blob lines local_under_dl].join("\t")
  entries.sort.each{|entry| f.puts entry.join("\t")}
end
puts "#{entries.count} of #{entries.count} blob IDs match #{rev}"
