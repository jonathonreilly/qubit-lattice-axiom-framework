# Document inventory only. No mathematical assertion is tested by this script.
p=File.expand_path("../solution.md",__dir__)
s=File.read(p)
all_lines=s.lines
issues=[]
math=Hash.new(0)
pieces=[]
opened=nil
skip=false
s.each_line.with_index(1) do |line,num|
  if line.start_with?('~~~') || line.start_with?('```')
    skip=!skip
    next
  end
  next if skip
  line.scan(/(?<!\\)\\[\[\]\(\)]/) do |delim|
    hit=Regexp.last_match
    if delim=='\[' || delim=='\('
      issues << [num,'nested opening',opened,delim] if opened
      opened=[delim,num,hit.end(0)]
    else
      if opened.nil?
        issues << [num,'unexpected',delim]
        next
      end
      d,f,off=opened
      issues<<[num,'mismatched delimiters',d,delim] unless (d=='\[' && delim=='\]') || (d=='\(' && delim=='\)')
      if f==num
        a=line[off...hit.begin(0)]
      else
        a=all_lines[(f-1)..(num-1)].join[off..-1]
        a=a[0...a.rindex(delim)] if a.rindex(delim)
      end
      math[d]+=1
      pieces<<[f,a]
      opened=nil
    end
  end
end
issues << ['unclosed',opened] if opened
issues << ['unclosed code block'] if skip
pieces.each do |f,a|
  a=a.gsub(/\\[{}]/,' ')
  stack=0
  a.scan(/[{}]/) do |del|
    stack+=del=='{' ? 1 : -1
    issues<<[f,'extra closing brace'] if stack<0
  end
  issues<<[f,'unbalanced braces',stack] if stack!=0
  l=a.scan(/\\left(?![a-zA-Z])/).size
  r=a.scan(/\\right(?![a-zA-Z])/).size
  issues<<[f,'left/right',l,r] if l!=r
  env=a.scan(/\\begin\{([^\}]+)\}/).flatten.sort
  ends=a.scan(/\\end\{([^\}]+)\}/).flatten.sort
  issues<<[f,'begin/end',env,ends] unless env==ends
end
tags=s.scan(/\\tag\{(\d+\w*)\}/).flatten
missing=(1..tags.map(&:to_i).max).map(&:to_s)-tags
dupes=tags.group_by(&:to_s).transform_values(&:length).reject{|_,n| n==1}
issues<<['missing tags',missing] unless missing.empty?
issues<<['repeated tags',dupes] unless dupes.empty?
links=s.scan(/\]\(([^()\s]+)\)/).flatten
ids=s.scan(/<a id="([^"]+)"/).flatten
links.each do |l|
  if l.start_with?('#')
    issues<<['missing anchor',l] unless ids.include?(l[1..-1])
  elsif !l.start_with?('https://')
    dest=File.expand_path(l.split('#',2)[0],File.dirname(p))
    issues<<['missing file',l] unless File.exist?(dest)
  end
end
issues<<['replay mismatch'] unless s.include?(File.read(File.expand_path('Row2459.log',__dir__)))
issues<<['thin replay mismatch'] unless s.include?(File.read(File.expand_path('Thin2459-436.log',__dir__)).lines.select{|l|l.start_with?("'Thin2459.")}.join)
puts "lines=#{all_lines.size} tags=#{tags.size} anchors=#{ids.size} links=#{links.size} math=#{math.inspect}"
puts "issues=#{issues.size}"
issues.take(40).each{|i|p i}
puts "last status present=#{all_lines.last.to_s.start_with?('RESULT:')}"
exit(issues.empty? ? 0 : 1)
