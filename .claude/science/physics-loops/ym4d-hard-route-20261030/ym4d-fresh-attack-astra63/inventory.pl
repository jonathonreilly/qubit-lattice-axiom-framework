use strict; use warnings; use Digest::SHA qw(sha256_hex);
use File::Find;
my $lane="../../.claude/science/physics-loops/ym4d-hard-route-20261030";
my $com="$ENV{HOME}/ym4d-lead/committee";
open my $rows,'>',"queue.tsv" or die $!;
open my $inv,'>',"survey.tsv" or die $!;
open my $head,'>',"committee-headings.tsv" or die $!;
my %seen;
for my $file (qw(QUEUE_DONE.md FINISH.md)) {
  open my $r,'<',"$lane/$file" or die $!;
  while(<$r>){ if(/^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|/){print $rows "$1\t$file\t$.\t$2\n"; $seen{$1}++} }
  close($r) or die $!;
}
my @names;
find({wanted=>sub{
 return unless -f $_ && !-l $_ && /\.md$/;
 if (/^\Q$com\E\//){my $k=substr($_,1+length($com));return if $k=~m/^(run-|.*\/run-)|\/.*\// || $k=~m/^land/;}
 push @names,$_;
},no_chdir=>1},$com,"$lane/library","$lane/gates","$lane/parts");
for my $path (sort @names){
 my $label=$path; $label =~ s/^\Q$com\E\//committee\//; $label =~ s/^\Q$lane\E\///;
 open my $f,'<',$path or die $!;
 my ($title,$i)=('',0); my $sha=Digest::SHA->new(256);
 while(<$f>){
    $i++; $sha->add($_); chomp;
    next unless /^(#{1,3})\s+(.+)/;
    $title=substr($2,0,130) unless length($title);
    if($label =~ m/^committee/){print $head join("\t",$label,$i,substr($_,0,225)),"\n";}
 }
 close $f or die $!;
 print $inv join("\t",$label,$i,$sha->hexdigest,$title),"\n";
}
for ($rows,$inv,$head){close $_ or die $!}
print scalar(keys %seen)," distinct row numbers. Absent up to 2452: ",join(',',grep{!$seen{$_}}1..2452),"\n";
print scalar(@names)," Markdown files catalogued\n";
